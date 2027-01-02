# Files

> **In one line:** read a file, change something, write a new file. Half of all useful programs do this.

**Level:** easy. **Time:** 60 minutes. **You need:** [lists and dictionaries](05-lists-and-dictionaries.md).

![A file goes into a program as text, becomes rows that Python understands, and comes out as a new file](../figures/file-flow.svg)

The sandbox has a small folder of its own, so these examples work there. They can't see the files on your phone or computer.

## 1. Write and read

```python
from pathlib import Path

file = Path("notes.txt")
file.write_text("buy rice\ncall Omar\n", encoding="utf-8")

for line in file.read_text(encoding="utf-8").splitlines():
    print("-", line)
```

```text
- buy rice
- call Omar
```

`\n` means a new line. Always write `encoding="utf-8"`, or Bangla text may break on Windows.

**Careful:** `write_text` throws away what was in the file before. To add to the end:

```python
with open("log.txt", "w", encoding="utf-8") as f:
    f.write("first\n")
with open("log.txt", "a", encoding="utf-8") as f:
    f.write("second\n")
print(open("log.txt", encoding="utf-8").read())
```

```text
first
second
```

`"w"` is for a new file, `"a"` is for adding, and `"r"` is for reading. `with` closes the file for you, even if something goes wrong.

## 2. CSV: a table as text

One line for each row, with commas between the columns. Every spreadsheet program can save one.

```python
import csv
from pathlib import Path

Path("sales.csv").write_text("day,item,taka\nSat,tea,300\nSat,cake,450\nSun,tea,280\n", encoding="utf-8")

with open("sales.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

print(rows[0])
print(sum(int(r["taka"]) for r in rows if r["item"] == "tea"))
```

```text
{'day': 'Sat', 'item': 'tea', 'taka': '300'}
580
```

Each row is a dictionary. Look closely: `'300'` is **text**. A CSV doesn't know about numbers, so you need `int()`.

## 3. JSON: lists and dictionaries as text

Programs on the internet talk to each other in JSON. It looks almost like Python.

```python
import json

person = {"name": "Mina", "skills": ["Python", "SQL"], "job": None}
text = json.dumps(person, indent=2)
print(text)

back = json.loads(text)
print(back["skills"][0])
```

```text
{
  "name": "Mina",
  "skills": [
    "Python",
    "SQL"
  ],
  "job": null
}
Python
```

`dumps` makes text, and `loads` reads text. The **s** stands for string. Without the s, `json.dump` and `json.load` work with a file.

Add `ensure_ascii=False` to `dumps` when your text is in Bangla.

## 4. Look into a folder

```python
from pathlib import Path

folder = Path("downloads")
folder.mkdir(exist_ok=True)
for name in ["photo.jpg", "cv.pdf", "cat.jpg"]:
    (folder / name).touch()

for file in sorted(folder.iterdir()):
    print(file.name, file.suffix)
print(len(list(folder.glob("*.jpg"))), "photos")
```

```text
cat.jpg .jpg
cv.pdf .pdf
photo.jpg .jpg
2 photos
```

`/` joins a folder and a name. `.suffix` is the file's ending. To move a file: `file.rename(folder / "photos" / file.name)`.

**Before you run a script that moves or deletes files,** print what it *would* do, and read the list. Then try it on a copy.

## Your turn

### Your turn: From CSV to JSON

Read the rows, turn `mark` into a number, and print them as JSON.

```python
import csv
import io
import json

data = "name,mark\nAsha,91\nBabul,48\n"
rows = list(csv.DictReader(io.StringIO(data)))

# change every mark into a number here

print(json.dumps(rows))
```

It should print:

```text
[{"name": "Asha", "mark": 91}, {"name": "Babul", "mark": 48}]
```

<details><summary>Show one answer</summary>

```python
import csv
import io
import json

data = "name,mark\nAsha,91\nBabul,48\n"
rows = list(csv.DictReader(io.StringIO(data)))

for row in rows:
    row["mark"] = int(row["mark"])

print(json.dumps(rows))
```

`io.StringIO` lets you treat text as if it were a file. It is handy for tests.

</details>

### Your turn: Where does each file go?

Print the folder for each file: `.jpg` and `.png` to photos, `.pdf` to documents, and everything else to other.

```python
from pathlib import Path

names = ["cat.jpg", "cv.pdf", "song.mp3", "map.PNG"]
folders = {".jpg": "photos", ".png": "photos", ".pdf": "documents"}

for name in names:
    print(name, "->", "?")
```

It should print:

```text
cat.jpg -> photos
cv.pdf -> documents
song.mp3 -> other
map.PNG -> photos
```

<details><summary>Show one answer</summary>

```python
from pathlib import Path

names = ["cat.jpg", "cv.pdf", "song.mp3", "map.PNG"]
folders = {".jpg": "photos", ".png": "photos", ".pdf": "documents"}

for name in names:
    ending = Path(name).suffix.lower()
    print(name, "->", folders.get(ending, "other"))
```

Did `map.PNG` surprise you? Capital letters count, so make everything small first.

</details>

## Check yourself

1. What does opening a file with `"w"` do to the old content?
2. You read a CSV, and `"300" + "280"` gives `300280`. Why?
3. What is the difference between `json.dumps` and `json.loads`?

<details>
<summary>Answers</summary>

1. It deletes it. Use `"a"` to add to the end.
2. Everything in a CSV is text. Use `int()` before you add.
3. `dumps` turns Python values into text. `loads` turns text into Python values.

</details>

**Next:** [Text patterns](08-text-patterns.md)
