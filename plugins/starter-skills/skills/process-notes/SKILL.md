---
name: process-notes
description: Turn a lecture slide deck or class document (.pptx, .pdf, .docx) into a full Markdown transcription plus a separate skimmable study-notes file, filed into the course folder. Use whenever the user drops in lecture slides, a class deck, a syllabus, or a lab/assignment writeup and wants it saved, transcribed, or turned into notes, including phrasings like "add these slides", "make notes for this lecture", "transcribe this deck", or "process this pptx".
---

# process-notes

Turn a class document into two files: a faithful transcription (the full story)
and short bulleted notes (what the user studies from).

## Core rules

1. **Keep one copy.** Move the source file into the course folder and tell the
   user where it went.
2. **Always write both files.** A transcription is not notes.
3. **Plain Markdown only**, unless asked.
4. **Never invent content.** If a slide is an image with no text, say so:
   `_Slide 12: diagram, no text_`.

## Where things go

Follow the folder's existing layout or its `CLAUDE.md`. If it has none:

- Source file and transcription: `reference/<NN>-<topic>.{pptx,md}`
- Study notes: `notes/<NN>-<topic>.md`

A syllabus only needs the transcription. If the course folder isn't clear, ask.

## Step 1: Extract the text

**`.pptx`** is a zip of XML. This works without extra tools:

```python
import html, re, sys, zipfile
z = zipfile.ZipFile(sys.argv[1])
num = lambda n: int(re.search(r'(\d+)\.xml$', n).group(1))
for kind in ('slides/slide', 'notesSlides/notesSlide'):
    names = [n for n in z.namelist() if re.match(rf'ppt/{kind}\d+\.xml$', n)]
    for n in sorted(names, key=num):
        print(f'===== {n} =====')
        for para in re.findall(r'<a:p>.*?</a:p>', z.read(n).decode('utf-8'), re.S):
            print(html.unescape(''.join(re.findall(r'<a:t>(.*?)</a:t>', para, re.S))))
```

Include the speaker notes. They are often the real content.

**`.pdf`**: read it directly, or use `pdftotext`.

**`.docx`**: also a zip. Read `word/document.xml` and pull the `<w:t>` text.

## Step 2: Write the transcription

Complete, in the original order, with the original headings.

- Start with the source filename and lecture date.
- Put code into fenced blocks and restore the indentation. Fix smart quotes.
- Turn slide tables into Markdown tables.
- Note slides with no text instead of skipping them.

## Step 3: Write the study notes

```markdown
# <NN>: <Topic>

**Lecture:** <date> · **Text:** <textbook> ch. N
**Sources:** <links to the transcription and the slides>

## Skimmable

## Details worth keeping

## Gotchas
```

- **Skimmable**: bullets only, readable in two minutes. Each starts with the
  term in **bold**, one concept per bullet.
- **Details worth keeping**: tables, diagrams, worked examples, short code.
- **Gotchas**: the mistakes that cost points.

Be concrete. "`fork()` returns 0 in the child and the child's PID in the parent"
beats "fork has different return values."

## Step 4: Finish

- If the folder has an index or README table of lectures, add a row.
- Check that the links you added work.
- Commit only if the user asks.

## Assignments

Keep the grading table, test commands and submission filenames word for word.
Add a short checklist of what to submit. If the spec limits outside help or AI
use, tell the user, and stick to explaining and reviewing their own work.
