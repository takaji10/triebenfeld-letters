# A guide to reading the court books - the plan

The editor, 2026-12-26: "this mini-project got too deep, too fast. My intention was to write a brief guide for
understanding standardised court document structures from this period; and to show how to approach reading and
deciphering them." One page with a few images. **The goal: a reader can examine court books from the scans
available from Polish sources and know where to look for what they need.**

This replaces the three-part book of 2026-11-26 (in git history). Its two written chapters
came off the site on 2026-12-26; their text is kept in `docs/archive/court_books_guide/` and the old addresses
forward to the page. The harvest (`reference/guide/`) and the quotation check (`pipeline/guide/check_quotes.py`) are kept.

**Status: written 2026-12-26 (`site/guide/court-books/index.md`), waiting for the editor's reading (t940). The
pictures are cut by `pipeline/guide/guide_crops.py`. Left off the page: the sitting judges of the land court (no
transcribed heading names them; the scans of other sessions not looked at).**

## Rules for the page

- One page, English, under /guide/court-books/. About 2,000 words plus tables and images.
- **Every written example is a crop of the writing, then its transcription with every abbreviation expanded and
  the supplied letters in square brackets**: `Calissien[sis]`.
- Nothing is stated that the edition's documents, a catalogue or a named work does not show.
- No grammar lessons, no exercises, no separate Polish part.

## 1. Where the books are

Two sites to look in, and one finding aid.

| Site | What it gives | Seen 2026-12-26 |
|---|---|---|
| **Szukaj w Archiwach** (szukajwarchiwach.gov.pl), the state archives' catalogue | every volume, with its reference, series and years; scans for some courts | Konin land court (53/6/0): 76 volumes, 26,795 scans. Konin municipal court (53/17/0): 170 volumes, **no scans** |
| **Skanoteka, court books** (sadowe.genealodzy.pl, reached from skanoteka.genealodzy.pl), the Polish Genealogical Society | scans by court and volume, with tags on some pages | Konin municipal court: 22 volumes, 10,248 images (Inscriptiones Gr.61, 76-79, 82-88; Relationes Gr.114-123) |

So the order is: find the volume on Szukaj, then look for its scans there and on Skanoteka.

**Table of book types.** For each series word: what it holds, and a real volume with its reference. Inscriptiones,
Relationes, Relationes-oblatae, Resignationes, Decreta, Citationes; in one line the others a reader will meet in
the lists (Iuramenta, Regestra, Inquisitiones, Extracta, Dissoluta). The meanings are checked against a named
work before they are written.

**[protocollon] and [inducta].** The protocol is the register first written; the inducta is the second book into
which entries were carried (the wording to be checked against a named work). The same act can stand in both, and
often only one survives. From the catalogue lists:

| Court and series | What the catalogue lists |
|---|---|
| Konin municipal, early books | both forms together to 1496 (Gr.1-4) |
| Konin municipal, 1499-1623 | **inducta only; no protocol** |
| Konin municipal, 1624-1682 | both |
| Konin municipal, after 1712 | **protocols only; no inducta** |
| Konin land court, decrees | inducta from 1593 to 1791, with gaps; protocols only for 1750-1765, 1773-1775 and 1777, 1781-1791 |

These are statements about what the catalogue lists, not about what was once written.

**Teki Dworzaczka** (tekidworzaczka.bkpan.pl, Kórnik Library). Włodzimierz Dworzaczek's summaries (regests) of
entries from Greater Poland's court books, in Polish, 193,074 on the site, among other material.

- Search a surname or village; a result gives the year, the parties, the matter and the leaf, as "(f. 85)".
- Narrow by court and series under "Zakres i sortowanie". Try spellings: the site's own advice is to search the
  stem ("Czarnk") so that "z Czarnkowa" is found too.
- **Its limit, in its own words' sense:** Dworzaczek did not summarise every volume; he sometimes read ten books
  and passed over the next several. Finding nothing does not mean nothing is there.
- Its **inventories** list the books of the land and municipal courts with old and new numbers, series,
  protocol or inducta, years and number of leaves.

Image: none, or one screen of a search result (the editor's choice).

## 2. Finding your way in a volume

Indexes rarely exist: **the reader pages through the whole volume** (the editor's own way).

1. **Find the "Actum" line.** It was written at the start of a sitting; many entries follow it, and their date is
   its date. So page back from an entry to the nearest heading above it.
2. **Expect blank stretches.** Large parts of pages can be empty (the editor's observation; perhaps room left for
   entries never written up - **the reason is not known** and the page says so). Do not stop at a blank page.
3. **Read the short line over an entry** naming the parties (*Ex parte ... contra ...*): the quickest way to scan
   for a family.
4. **Read the date.** Three forms stand in the edition's own headings:

| Form | Example (to be shown as crop and expansion) |
|---|---|
| By the church calendar only: weekday, counted from a feast or a Sunday | *Feria Secunda post Festum Sancti Andreae Apostoli proxima Anno Domini 1771* (Konin, Gr.115) |
| Church calendar and then the day of the month | *... videlicet Die 16ta Mensis Augusti Anno Domini 1775* (Konin, Gr.116) |
| Day of the month only | *Die 14 Mensis Martii Anno Domini 1785* (Konin, Gr.120) |

   A small key: *Feria secunda* = Monday ... *Sabbatho* = Saturday; *post*, *ante*, *in Vigilia*, *in Crastino*,
   *ipso die*; movable feasts (Easter and what hangs on it) need a calendar for the year.
5. **The land court's heading differs:** it names the court and the term (*in Judiciis Terrestribus Palatinatus
   Calissiensis Districtualibus ... in Konin celebratis*). The editor believes the sitting judges were listed
   before the rulings. **None of the land-court headings transcribed in the edition lists them**, so this is
   checked on the scans of 53/6/0 before anything is written.

Images: a whole page with heading, party line, entry and blank space labelled; a land-court heading.

## 3. What kind of entry is this?

A table: the opening words, the kind of entry, and what it can tell you (the messenger's report, the protest, the
acknowledgement or transfer, the copy entered into the book, the decree, the short note).

## 4. The shape of an entry

One short entry, as a crop, numbered: who appeared, what they did, against whom, how it closes. Then the expanded
transcription with the same numbers, then the English.

## 5. Deciphering it

The method: heading and names first; then recognise the set phrases and pass over them; read the rest last.
Look-alike strokes (i, n, u, m), c and t, the long s. A short index of abbreviation types, a **general guide, not
a rule**, each with a crop:

| Type | Usual expansion |
|---|---|
| p with a stroke through the tail | per |
| p with a looped or curled stroke | pro |
| p with a bar or mark above | prae |
| final hook or stroke after a word | -um |
| mark above after a, e | the missing m or n |
| q with a stroke or mark | que, quod, quam by the shape |
| doubled consonant with a mark (Actt~, Citt~, Litt~) | a plural |
| word cut off with a mark (Calissien~) | the ending follows the word it agrees with |

The shapes in this table are filled from crops of the edition's own pages, two readers each; the descriptions
above are the starting point, not yet checked.

## 6. Quick lookup

About twenty common words; the titles that place a person (Magnificus, Generosus, Nobilis, Providus ...); place
names in their Latin forms (from `reference/guide/places_latin.yml`); links to complete documents in the edition
where scan, Latin and English stand side by side.

## Before writing

1. Meanings of the series words and of protocollon and inducta: a named work (Gloger, the fonds descriptions).
2. The land-court judges: on the scans.
3. How a Teki Dworzaczka result leads to a volume and leaf: tested on one regest from end to end.
4. Crops: cut from the pages; where the web images are too small, from the originals.
