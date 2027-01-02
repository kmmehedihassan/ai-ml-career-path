"""Runs a learner's own program in the browser, and explains what went wrong."""

import ast
import asyncio
import base64
import builtins
import contextlib
import io
import json
import linecache
import os
import random
import re
import sqlite3
import sys
import time
import traceback
import types
import warnings

os.environ["MPLBACKEND"] = "AGG"
MAIN, EARLIER = "main.py", "earlier.py"
MAX_PRINTED, MAX_ROWS, MAX_STEPS = 50_000, 100, 400
real_sleep = time.sleep


class NeedInput(BaseException):
    """The program called input() and there is no answer yet."""


class TooMuch(BaseException):
    """The program printed more than a page can show."""


class Enough(BaseException):
    """The program took more steps than anyone wants to click through."""


class Screen(io.TextIOBase):
    """Collects what the program prints, and sends it to the page as it comes."""

    def __init__(self, send):
        self.send, self.waiting, self.length, self.last = send, [], 0, time.monotonic()

    def writable(self):
        return True

    def write(self, text):
        self.length += len(text)
        self.waiting.append(text)
        if self.length > MAX_PRINTED:
            self.flush()
            raise TooMuch
        if time.monotonic() - self.last > 0.1:
            self.flush()
        return len(text)

    def flush(self):
        if self.waiting:
            self.send("".join(self.waiting))
            self.waiting = []
        self.last = time.monotonic()


# ---- asyncio and FastAPI, without threads or sockets ----

class Waiter:
    def select(self, timeout=None):
        if timeout is None:
            raise RuntimeError("the program is waiting for something that will never happen")
        if timeout > 0:
            time.sleep(timeout)
        return []


class Loop(asyncio.BaseEventLoop):
    """The browser already runs an event loop, so a program gets this one of its own."""

    def __init__(self):
        super().__init__()
        self._selector = Waiter()

    def _process_events(self, events):
        pass

    def _write_to_self(self):
        pass

    def run_in_executor(self, executor, func, *args):
        future = self.create_future()
        try:
            future.set_result(func(*args))
        except Exception as error:
            future.set_exception(error)
        return future

    def finish(self, work):
        before = asyncio._get_running_loop()
        asyncio._set_running_loop(None)
        try:
            return self.run_until_complete(work)
        finally:
            asyncio._set_running_loop(before)


def run_async(main, *, debug=None, loop_factory=None):
    if not asyncio.iscoroutine(main):
        raise ValueError(f"a coroutine was expected, got {main!r}")
    loop = Loop()
    try:
        return loop.finish(main)
    finally:
        for task in asyncio.all_tasks(loop):
            task.cancel()
        loop.close()


class Portal:
    """Stands in for the thread that FastAPI's test client would start."""

    def __init__(self):
        self.loop = Loop()

    def call(self, func, *args):
        async def work():
            result = func(*args)
            return await result if hasattr(result, "__await__") else result
        return self.loop.finish(work())

    def start_task_soon(self, func, *args, name=None):
        return self.loop.create_task(func(*args))


def prepare_fastapi():
    import anyio.from_thread
    import anyio.to_thread

    @contextlib.contextmanager
    def portal(*args, **kwargs):
        yield Portal()

    async def run_sync(func, *args, **kwargs):
        return func(*args)

    anyio.from_thread.start_blocking_portal = portal
    anyio.to_thread.run_sync = run_sync


# ---- Python ----

class Friendly(ast.NodeTransformer):
    """A bare `except:` would also catch our own signals, so make it catch errors only."""

    def visit_ExceptHandler(self, node):
        self.generic_visit(node)
        if node.type is None:
            node.type = ast.copy_location(ast.Name("Exception", ast.Load()), node)
        return node


def prepare(code, filename, like_shell):
    """In a shell example (>>>), each line that is only a value shows it. In a program, nothing does.

    But if a program prints nothing at all, its last value is shown, which helps beginners.
    """
    linecache.cache[filename] = (len(code), None, code.splitlines(True), filename)
    tree = Friendly().visit(ast.parse(code, filename))
    for node in tree.body if like_shell else tree.body[-1:]:
        if isinstance(node, ast.Expr) and not (isinstance(node.value, ast.Constant) and isinstance(node.value.value, str)):
            node.value = ast.copy_location(ast.Call(ast.copy_location(ast.Name("__show__", ast.Load()), node.value), [node.value], []), node.value)
    return compile(tree, filename, "exec")


class Recorder:
    """Notes what every variable holds before each line, so a person can step through it."""

    def __init__(self, code, screen):
        self.steps, self.screen, self.frames, self.raised = [], screen, [], None
        # Only names that the program itself mentions are interesting.
        self.names = {n.id for n in ast.walk(ast.parse(code)) if isinstance(n, ast.Name)}

    def text(self, value):
        try:
            words = repr(value)
        except Exception:
            return "(not ready yet)"
        return words if len(words) <= 160 else words[:150] + " ..."

    def variables(self, frame):
        top = frame.f_code.co_name == "<module>"
        return [[name, self.text(value)] for name, value in list(frame.f_locals.items())
                if not name.startswith(("_", ".")) and (not top or name in self.names)
                and not isinstance(value, (types.ModuleType, types.FunctionType, type))]

    def note(self, line, **more):
        if len(self.steps) >= MAX_STEPS:
            raise Enough
        self.steps.append({"line": line, "printed": self.screen.length, **more, "frames": [
            {"name": "" if f.f_code.co_name == "<module>" else f.f_code.co_name, "variables": self.variables(f)} for f in self.frames]})

    def trace(self, frame, event, arg):
        name = frame.f_code.co_name
        if frame.f_code.co_filename != MAIN or name in ("<genexpr>", "<listcomp>"):
            return None
        if event == "call":
            if frame not in self.frames:
                self.frames.append(frame)
        elif event == "exception":
            self.raised = frame
        elif event == "line":
            self.raised = None
            self.note(frame.f_lineno)
        elif event == "return" and frame in self.frames:
            flags = frame.f_code.co_flags
            is_function = flags & 1 and not flags & 0x2A0    # not a class, a generator or a coroutine
            if is_function and frame is not self.raised:
                self.note(frame.f_lineno, gives=self.text(arg), by=name)
            self.frames.remove(frame)
        return self.trace

    def finish(self, frame_values):
        """One last picture, after the last line has run."""
        names = [[n, self.text(v)] for n, v in list(frame_values.items()) if not n.startswith("_") and n in self.names
                 and not isinstance(v, (types.ModuleType, types.FunctionType, type))]
        self.steps.append({"line": None, "printed": self.screen.length, "frames": [{"name": "", "variables": names}]})


def is_noise(value):
    """plt.plot() and model.fit() return objects that nobody meant to print."""
    if isinstance(value, (list, tuple)):
        return any(is_noise(item) for item in value[:20])
    return type(value).__module__.startswith(("matplotlib", "sklearn"))


def show(value):
    if value is not None and not is_noise(value):
        print(repr(value))


def pictures(shown):
    plt = sys.modules.get("matplotlib.pyplot")
    if plt:
        for number in plt.get_fignums():
            file = io.BytesIO()
            with warnings.catch_warnings(action="ignore"):
                plt.figure(number).savefig(file, format="png", dpi=110, bbox_inches="tight", facecolor="white")
            shown.append(base64.b64encode(file.getvalue()).decode())
        plt.close("all")


def hint(error, code):
    """One plain sentence about the most common mistakes."""
    text = str(error)
    if isinstance(error, TabError):
        return "This line mixes tabs and spaces. Delete the space at its start and indent it again."
    if isinstance(error, IndentationError):
        if "expected an indented block" in text:
            return "The line after a colon must start further right. Press Tab at its start."
        return "The spaces at the start of this line don't match the lines around it."
    if isinstance(error, SyntaxError):
        if "expected ':'" in text:
            return "Put a colon at the end of this line."
        if "was never closed" in text:
            return "A bracket was opened and not closed. Count them in pairs."
        if "unterminated" in text:
            return "A piece of text has no closing quote."
        if "Maybe you meant '=='" in text:
            return "Use == to compare. A single = stores a value."
        if "Missing parentheses in call to 'print'" in text:
            return "print needs brackets: print(\"hello\")."
        return "Python can't read this line. Look at it, and at the end of the line above."
    if isinstance(error, UnboundLocalError):
        return "The function changes this name, so it must get a value inside the function first."
    if isinstance(error, NameError):
        name = getattr(error, "name", None) or "This name"
        return f"Python doesn't know {name} yet. Check the spelling, or give it a value on an earlier line. Text needs quotes."
    if isinstance(error, ModuleNotFoundError):
        return f"{error.name} isn't available in the sandbox. Check the spelling, or run this on your own computer."
    if isinstance(error, ZeroDivisionError):
        return "You divided by zero. Is a list empty, or a count still 0?"
    if isinstance(error, IndexError):
        return "The list is shorter than you think. Counting starts at 0, so the last item of 3 is number 2."
    if isinstance(error, KeyError):
        return f"The dictionary has no key {text}. Print its keys, or use .get()."
    if isinstance(error, TypeError):
        if "concatenate str" in text or "unsupported operand" in text and "'str'" in text:
            return "You mixed text and a number. Turn one into the other with int(), float() or str()."
        if "not supported between" in text and "'str'" in text:
            return "You compared text with a number. input() always gives text, so wrap it in int()."
        if "positional argument" in text:
            return "The function got too many or too few values. Compare the call with the def line."
        if "not callable" in text:
            return "You put () after something that isn't a function. Did you reuse a name such as list or sum?"
        if "has no len()" in text:
            return "len() needs something with items, such as a list or text. Did you use one item where you meant the whole list?"
        if "not subscriptable" in text:
            return "You used [ ] on something that has no items. Print it to see what it is."
    if isinstance(error, ValueError) and "invalid literal for int" in text:
        return "int() only understands digits. Use try and except if a person types the value."
    if isinstance(error, AttributeError):
        if "'NoneType'" in text:
            return "This value is None. Often a function forgot its return line."
        return "This kind of value doesn't have that. Check the spelling, or print type(...) to see what it is."
    if isinstance(error, RecursionError):
        return "The function keeps calling itself. It needs a case where it stops."
    if isinstance(error, AssertionError):
        return "An assert line was not true. Print both sides to see the difference."
    return ""


def explain(error, code):
    """Python's own message, without the parts that belong to this page."""
    report = traceback.TracebackException.from_exception(error)
    report.__cause__ = report.__context__ = None
    frames = [f for f in report.stack if f.filename in (MAIN, EARLIER)]
    if isinstance(error, SyntaxError) and error.filename in (MAIN, EARLIER):
        frames, line, file = [], error.lineno, error.filename
    else:
        line, file = (frames[-1].lineno, frames[-1].filename) if frames else (None, MAIN)
    if len(frames) > 12:
        frames = frames[:4] + frames[-4:]
    report.stack = traceback.StackSummary.from_list(frames)
    return {"text": "".join(report.format()).strip()[-3000:], "line": line if file == MAIN else None,
            "earlier": file == EARLIER, "hint": hint(error, code)}


def run_program(code, earlier, answers, seed, send, slowly=False, like_shell=False):
    """Run the program from the start.

    The page can't pause Python while a person types. So when input() has no
    answer, the run ends, the page asks, and the program runs again with the
    answer. The same seed keeps random numbers the same each time.
    With slowly, every step is noted down so that the page can replay it.
    """
    answers, screen, shown, recorder = json.loads(answers), Screen(send), [], None
    result = {"error": None, "needs_input": False, "too_much": False}
    module = types.ModuleType("__main__")
    module.__dict__.update(__show__=lambda value: show(value) if like_shell or not screen.length else None)

    def ask(prompt=""):
        print(prompt, end="")
        if not answers:
            raise NeedInput
        answer = answers.pop(0)
        print(answer)
        return answer

    def sleep(seconds):
        screen.flush()
        if not answers and not slowly:      # don't make people wait again for what they have already seen
            real_sleep(seconds)

    before = builtins.input, time.sleep, asyncio.run, sys.stdout, sys.stderr, sys.modules.get("__main__")
    builtins.input, time.sleep, asyncio.run = ask, sleep, run_async
    sys.modules["__main__"] = module
    random.seed(seed)
    if "numpy" in sys.modules:
        sys.modules["numpy"].random.seed(seed)
    start = time.perf_counter()
    try:
        words = code + earlier
        if "fastapi" in words or "starlette" in words:
            prepare_fastapi()
        if "matplotlib" in words:
            import matplotlib.pyplot as plt
            plt.close("all")
            plt.show = lambda *args, **kwargs: pictures(shown)
        if earlier:
            sys.stdout = sys.stderr = io.StringIO()
            exec(prepare(earlier, EARLIER, like_shell), module.__dict__)
        sys.stdout = sys.stderr = screen
        program = prepare(code, MAIN, like_shell)
        if slowly:
            recorder = Recorder(code, screen)
            sys.settrace(recorder.trace)
        try:
            exec(program, module.__dict__)
        finally:
            sys.settrace(None)
        pictures(shown)
    except NeedInput:
        result["needs_input"] = True
    except TooMuch:
        result["too_much"] = True
    except Enough:
        result["too_long"] = True
    except SystemExit:
        pass
    except BaseException as error:
        result["error"] = explain(error, code)
        with contextlib.suppress(Exception):
            pictures(shown)
    finally:
        builtins.input, time.sleep, asyncio.run, sys.stdout, sys.stderr, sys.modules["__main__"] = before
        with contextlib.suppress(TooMuch):
            screen.flush()
    if recorder:
        if not result.get("too_long"):
            recorder.finish(module.__dict__)
        result["steps"] = recorder.steps
    result.update(pictures=shown, printed=screen.length, seconds=round(time.perf_counter() - start, 2))
    return json.dumps(result)


# ---- SQL ----

TABLES = """
CREATE TABLE employees(id INTEGER PRIMARY KEY, name TEXT, department TEXT, salary INTEGER);
INSERT INTO employees VALUES
    (1,'Asha','AI',90000),(2,'Babul','AI',90000),(3,'Chitra','AI',70000),(4,'Dipa','Support',50000),
    (5,'Emon','Support',42000),(6,'Farida','Sales',61000),(7,'Galib','Sales',58000),(8,'Hasna','Sales',NULL);
CREATE TABLE customers(id INTEGER PRIMARY KEY, name TEXT, city TEXT);
INSERT INTO customers VALUES
    (1,'Zara','Dhaka'),(2,'Omar','Khulna'),(3,'Nila','Dhaka'),(4,'Rafi','Sylhet'),(5,'Tania','Dhaka'),(6,'Imran','Rajshahi');
CREATE TABLE orders(id INTEGER PRIMARY KEY, customer_id INTEGER, order_date TEXT, amount INTEGER);
INSERT INTO orders VALUES
    (1,1,'2026-01-03',500),(2,1,'2026-01-19',250),(3,3,'2026-01-21',1200),(4,2,'2026-02-02',300),
    (5,1,'2026-02-11',800),(6,5,'2026-02-14',150),(7,3,'2026-02-27',950),(8,5,'2026-03-05',400),
    (9,2,'2026-03-09',700),(10,1,'2026-03-30',100);
"""


def sql_hint(text):
    if "no such table" in text:
        return "The tables are employees, customers and orders. Check the spelling."
    if "no such column" in text:
        return "Check the column names in the list of tables. Text needs single quotes: 'Dhaka'."
    if "ambiguous column" in text:
        return "Both tables have this column. Say which one you mean, such as customers.id."
    if "misuse of aggregate" in text:
        return "WHERE runs before rows are grouped. Use HAVING to filter a COUNT or a SUM."
    if "syntax error" in text or "incomplete input" in text:
        return "The mistake is at this word or just before it. Check commas, and the order: SELECT, FROM, JOIN, WHERE, GROUP BY, HAVING, ORDER BY, LIMIT."
    return ""


def statements(code):
    """Split at semicolons, but not at ones inside text."""
    found, current = [], ""
    for piece in re.split(r"(;)", code):
        current += piece
        if piece == ";" and sqlite3.complete_statement(current):
            found.append(current)
            current = ""
    return [s for s in [*found, current] if re.sub(r"--[^\n]*|/\*.*?\*/|;", "", s, flags=re.S).strip()]


def run_sql(code):
    """Every run starts with fresh tables, so nothing can be broken for good."""
    result, start = {"tables": [], "error": None, "changed": 0}, time.perf_counter()
    with contextlib.closing(sqlite3.connect(":memory:")) as db:
        db.executescript(TABLES)
        for statement in statements(code):
            try:
                cursor = db.execute(statement)
                if cursor.description:
                    rows = cursor.fetchmany(MAX_ROWS + 1)
                    result["tables"].append({
                        "columns": [c[0] for c in cursor.description], "more": len(rows) > MAX_ROWS,
                        "rows": [[v if v is None or isinstance(v, (int, float, str)) else repr(v) for v in row] for row in rows[:MAX_ROWS]]})
                elif cursor.rowcount > 0:
                    result["changed"] += cursor.rowcount
            except sqlite3.Error as error:
                result["error"] = {"text": str(error), "hint": sql_hint(str(error)), "line": None}
                break
    result["seconds"] = round(time.perf_counter() - start, 2)
    return json.dumps(result)
