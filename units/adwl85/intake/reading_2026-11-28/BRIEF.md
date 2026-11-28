# Reading brief: the visitation of the Konin deanery, 1790-1791 (ADWł 85)

You are one of two independent readers of the same pages. Never open another reader's
folder or files. Read only from the photographs.

## What it is

A manuscript volume in Polish (late 18th-century cursive, one scribe), the bishop's
visitation of the parishes of the Konin deanery in 1790-1791. Your pages continue the
visitation of the parish of **Trąbczyn** (the church's altars, its goods and vestments,
its foundations, the parsonage, the fields, the incomes, tithes) and, on leaves 34a to 35,
the description of the church of **Zagórów** (Zagurow). Proper names you will meet:
Trąbczyn (Trambczyn, Trąpczyn), Prusimski, Łazy, Osiny, Porąbki, Maryanton, Nowa Wieś,
Szetlew, Zagórów, Ląd (Lędzki: the Cistercian abbey of Ląd), Łukom.

## The photographs

`J:/Documents/Archive/Genealogy/References/Archiwum Diecezjalne we Włocławku/Wizytacja/Wizytacja_0385_k_<leaf>.jpg`,
one page each, about 2600 x 4500 px. Never write into that folder. A whole page viewed at
once is too small to read: write a small Python script (Pillow is installed; run it with
`python -X utf8`) that cuts each page into horizontal bands of about 8-10 written lines
(about 500-600 px high, overlapping by 80 px), saves them into YOUR OWN folder, and Read
each band; enlarge (2x) any word you are not sure of. Read every word at a size where you
can see its letters.

## How to write the text (the edition's rules for this volume)

- **Each paragraph of the page is one line** of your output. A paragraph is what the scribe
  sets apart: a heading, or text that begins on a new line. Inside a paragraph, join the
  written lines with a space; a word the scribe broke at a line end (with "=" , "-" or
  nothing) is written whole.
- **Spelling exactly as written**: iest, ktorey, Kościoł, Dyecezyi, y for i, capitals as he
  writes them (he capitalises many nouns: keep them). Do not modernise, do not correct.
- **Abbreviations as written**: JWo, Mści, JMci, X., Rku, S., SS., zło, złł; where he marks a
  word cut short (a stroke, a colon or a superscript), write the letters he wrote followed
  by ":" (Gnieznin:, Orde:). Superscript letters are written on the line.
- Figures as written. His dash in an empty place is "—".
- **Tables** row by row, the cells parted by " | ", the heading rows first, as far as he
  wrote the headings.
- A word you read with doubt: your best reading followed by `[?]`. A word you cannot read
  at all: `[...]`. Do not guess silently.
- Struck-out words are left out (mention them in your notes).
- **Catchword**: the word or syllable the scribe writes at the foot of a page to announce
  the next page goes on a line of its own at the end of the page. If the page ends in the
  middle of a word, keep its first part with its break mark (e.g. "Proz-") at the end of
  the last paragraph, then the catchword line.
- Not transcribed: the leaf numbers in the top corners (ink or pencil), and modern pencil
  marks; mention them in your notes.

## Output

Your folder (create it):
`C:/Users/Tersnaus/AppData/Local/Temp/claude/292ee483764eaf57/2d0abcdd-26cb-4694-a1cb-55a7ff4e88f5/scratchpad/adwl/reader<X>/`
(X as given in your task). For each page, `<page id>.txt` (UTF-8): the page's paragraphs,
one per line, nothing else. And one `notes.txt`: per page, every word you marked `[?]` with
the alternatives you considered, struck words, marginal notes (give a marginal note's text
and where it stands), anything odd.

When done, read each page once more in bands against your text, correct it, and report:
per page the number of paragraphs, of `[?]` and of `[...]`.
