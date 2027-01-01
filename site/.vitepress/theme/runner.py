"""Runs one exercise's tests inside the browser and returns tidy results."""

import importlib
import json
import os
import re
import sys

import pytest

sys.dont_write_bytecode = True
ROOT = "/exercises"


class Collector:
    """A pytest plugin that turns reports into short messages."""

    def __init__(self, filename):
        self.filename, self.tests, self.error, self.printed = filename, [], None, []

    def describe(self, report):
        crash = getattr(report.longrepr, "reprcrash", None)
        message = crash.message if crash else str(report.longrepr)
        if "NotImplementedError" in message:
            return "Not written yet."
        line = None
        for entry in getattr(getattr(report.longrepr, "reprtraceback", None), "reprentries", []):
            where = getattr(entry, "reprfileloc", None)
            if where and where.path.endswith(self.filename):
                line = where.lineno
        lines = [x for x in message.strip().splitlines() if not x.strip().startswith(("Omitting", "Use -v", "...Full"))]
        # The tests compare what the code returned, on the left, with the right answer.
        compared = re.match(r"AssertionError: (.*\n)?assert (.+?) == (.+)$", "\n".join(lines[:2] if "assert" not in lines[0] else lines[:1]))
        if compared and len(lines[0]) < 300:
            return f"{(compared[1] or '').strip()}\nYour code gave: {compared[2]}\nExpected: {compared[3]}".strip()
        text = "\n".join(lines[:8])[:600]
        return f"Line {line} of your code. {text}" if line else text

    def pytest_collectreport(self, report):
        if report.failed:
            lines = str(report.longrepr).strip().splitlines()
            # Keep the end: it has the line number and the real error.
            start = next((i for i, text in enumerate(lines) if self.filename in text and "line" in text), -4)
            self.error = "\n".join(text[4:] if text.startswith("E   ") else text for text in lines[start:])
            self.error = self.error.replace(f"{ROOT}/starter/", "")[-800:]

    def pytest_runtest_logreport(self, report):
        if report.capstdout and report.when == "call":
            self.printed.append(report.capstdout)
        if report.when == "call" or report.failed:
            self.tests.append({
                "name": report.nodeid.split("::")[-1],
                "passed": report.passed,
                "message": "" if report.passed else self.describe(report),
            })


def run(name, code, test, helper):
    os.makedirs(f"{ROOT}/starter", exist_ok=True)
    os.makedirs(f"{ROOT}/tests", exist_ok=True)
    for path, text in ((f"starter/{name}.py", code), ("tests/helper.py", helper), ("tests/test_exercise.py", test)):
        with open(f"{ROOT}/{path}", "w", encoding="utf-8") as file:
            file.write(text)
    for module in ("helper", "test_exercise", name):
        sys.modules.pop(module, None)
    importlib.invalidate_caches()
    collector = Collector(f"{name}.py")
    pytest.main([f"{ROOT}/tests/test_exercise.py", "-q", "--tb=short", "-p", "no:cacheprovider",
                 f"--rootdir={ROOT}"], plugins=[collector])
    return json.dumps({"tests": collector.tests, "error": collector.error, "printed": "".join(collector.printed)[:4000]})
