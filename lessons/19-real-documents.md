# Lesson 19: Real documents: PDFs, tables and scans

> **In one line:** if the text comes out of the document broken, nothing after it can be right.

**Level:** medium. **Time:** 50 minutes. **You need:** [Lesson 9](09-rag.md).

In a tutorial, the documents are clean text. In a job, somebody sends you 900 PDFs: some scanned upside down, some with tables, one that is a photo of a fax. This part of the work is not glamorous, and it decides if your system works.

## A PDF is a drawing, not a text

A PDF says: put an "S" at this place, then an "i" a little to the right. It doesn't know what a sentence, a column or a table is. Programs have to guess.

Here is a page with two columns. Each piece has a place: from the left, and from the top.

```python
>>> page = [
...     (0, 0, "Sick leave:"), (300, 0, "Travel:"),
...     (0, 20, "14 days a year."), (300, 20, "Ask your manager"),
...     (0, 40, "Bring a note."), (300, 40, "one week before."),
... ]
>>> " ".join(text for x, y, text in sorted(page, key=lambda p: (p[1], p[0])))
'Sick leave: Travel: 14 days a year. Ask your manager Bring a note. one week before.'
```

Line by line, across both columns: nonsense. And no error message. Now one column after the other:

```python
>>> " ".join(text for x, y, text in sorted(page, key=lambda p: (p[0] > 200, p[1])))
'Sick leave: 14 days a year. Bring a note. Travel: Ask your manager one week before.'
```

The same letters, and now they mean something.

![A page with two columns. Read straight across, the sentences mix. Read one column after the other, they make sense](../figures/two-columns.svg)

## First find out what you have

| The document | How you notice | What to use |
| --- | --- | --- |
| Made on a computer | You can select the text | A text extractor. Fast, free and exact |
| A scan or a photo | You can't select anything | OCR, or a model that reads images |
| Tables | Numbers in rows | A tool that keeps rows and columns |
| Slides and charts | The meaning is in the picture | A model that reads images describes it |
| Word, web pages | It has real headings | Use the headings. Don't make a PDF out of it |

**Don't send everything to the most expensive tool.** Sort first:

```python
>>> def kind(characters, pages):
...     per_page = characters / pages
...     return "scan" if per_page < 50 else "text"
>>> kind(characters=52_000, pages=20), kind(characters=120, pages=20)
('text', 'scan')
```

That is a rough rule, and it already catches most scans.

## Tables: keep the header with the number

A table that became plain text looks like this:

> Sick 14 20 Annual 10 15

Fourteen what? For whom? A chunk of a table needs its headers. The simplest way is one full sentence for each row:

```python
>>> header = ["Leave", "Full-time", "Part-time"]
>>> rows = [["Sick", "14 days", "7 days"], ["Annual", "20 days", "10 days"]]
>>> for row in rows:
...     print("; ".join(f"{h}: {v}" for h, v in zip(header, row)))
Leave: Sick; Full-time: 14 days; Part-time: 7 days
Leave: Annual; Full-time: 20 days; Part-time: 10 days
```

Now "sick leave for part-time staff" finds the right row, and the answer is inside.

For sums and comparisons ("which office spent the most?"), don't use RAG at all. Put the table into a database, and let the model ask it with a [safe query tool](15-planning-and-tracing.md#what-not-to-give-a-model-access-to).

## Models that read pictures

Many models can look at a page as an image. They understand layout, handwriting and charts, and they are the easiest way through a difficult document. Know their weak sides:

- **They can misread a digit, and sound sure.** 1,380 becomes 1,830. OCR leaves garbage that you can see. A model leaves a clean, wrong number.
- **They can fill gaps.** A part that nobody can read may come back as a nice sentence.
- **They cost more** and are slower than a text extractor.

So check what can be checked. Invoices are kind, because they add up:

```python
>>> invoice = {"lines": [1380, 450, 95], "total": 1925}
>>> sum(invoice["lines"]) == invoice["total"]
True
>>> misread = {"lines": [1830, 450, 95], "total": 1925}
>>> sum(misread["lines"]) == misread["total"]
False
```

When the check fails, a person looks. This small rule is why document automation works in real companies.

## Bangla documents: a trap of their own

Many older Bangla files use fonts such as SutonnyMJ, typed with Bijoy. On the screen you see Bangla. Inside, there are Latin letters: **আমার** is stored as `Avgvi`. Your search finds nothing, and nobody knows why.

Check before you index:

```python
>>> def bangla_share(text):
...     letters = [c for c in text if c.isalpha()]
...     return sum("\u0980" <= c <= "\u09ff" for c in letters) / max(len(letters), 1)
>>> bangla_share("আমার সোনার বাংলা"), bangla_share("Avgvi †mvbvi evsjv")
(1.0, 0.0)
```

A Bangla document with a share near zero needs a converter to Unicode, or OCR. Few teams outside Bangladesh know this, so it is a good story for your interview.

## The factory line

1. **Sort** by kind, and count them
2. **Extract** with the cheapest tool that works for that kind
3. **Check** by machine: empty pages, characters per page, sums, the share of strange letters
4. **Read 20 results yourself**, next to the original. Nothing replaces this
5. **Cut into chunks** at headings, with tables whole, and with the title, page number and date
6. **Keep the original page**, so an answer can show it
7. **Write down what failed.** "31 of 900 documents couldn't be read" is honest. A silent gap is a wrong answer that waits

## Measure this step too

Choose 30 facts from your documents, such as a date, a price or a name. Look them up by hand. How many came out right? If this number is 85%, your whole system can't do better than 85%, whatever model you choose.

## Check yourself

1. Your RAG answers mix two topics in one sentence. The source has two columns. What happened?
2. Why can a model that reads images be more dangerous than bad OCR?
3. All chunks of a table contain only numbers. What is missing?

<details>
<summary>Answers</summary>

1. The text was read across both columns. Extract one column after the other.
2. Its mistakes look right. Bad OCR leaves visible garbage, and a model leaves a clean, wrong number.
3. The headers. Each chunk needs the column names, for example as one sentence for each row.

</details>

**Practise:** take one real PDF with a table from a public website. Extract it, and compare ten numbers by hand.

**Next:** [Lesson 20: Building with AI coding tools](20-ai-coding-tools.md)
