# 53/15/0/-/Kalisz Gr.414 (APP)

One document on three pages: the delivery of possession of the Lusnia wood
and its twelve Olęder settlers to Stanisław Ścibor Chełmski, 4 November
1771, with the record of its entry at Kalisz on 9 November. Latin with
Polish. Added on 2026-10-07 in the third Prusimski-era batch. Status
`translated`. Built and verified locally, **not published**.

How it was made is in the docstring of `intake/holding.py`.

- **Check**: opening, the Polish delivery with the names, closing and the
  record read against the scans; 6 readings corrected. Not compared: about
  200 words of the recital of decrees. The one that matters: "peracta nemine
  impugnante" (no one contesting), not "per acta nomine impugnante".
- **"[I2867]"** after Celmer was the editor's reference number: taken out.
- **Bogusław Celmer is the Zelmer of the edition**: the existing person entry
  `zelmer` ("the founding patriarch ... on the 1771 list of twelve annexed
  Olęders") matches him here, and the English gives him as Zelmer by the
  editor's ruling of 2026-09-11. The Polish keeps "Celmer".
- Left as the editor has them: "Bonorae" and "Tribunalibus" (the editor
  notes both as the clerk's slips), "W[ielmożnemu?] [Jegomości?]" (the scan
  has "W. JMci"), the name "Serlatkowski", "Frinderberg" (the scan may have
  "Frynderberk").
- **The decree of 1775** (Konin Gr.145, English page 113) names this very
  act: "the delivery of possession made in the Lusnia woodland on Monday
  after the Feast of All Saints" of 1771, by which Chełmski "received twelve
  olędry and the inn with stabling"; it sets it aside.
- New kind of document: `delivery` (delivery of possession), labelled in
  `site/_data/i18n.yml`.
- The fonds' name for 53/15 is not known here; the court is named from the
  text ("Acta Castrensia Calisiensia").

## Still to do

- Publishing, at the editor's word. (The folds are the editor's: reviewed on
  the fold page on 2026-10-07, 2 scan(s), 1 of them turned; saved in
  `intake/folds.json` and the pages cut again from it.)

## Form and language (taken off the public page, 2026-10-30)

The editor ruled the section too descriptive: the languages went to the header, and what changes how a document is read stays in "Contents". The old text:

Leaf 402 is the original itself, a smaller sheet than the book, written on both sides and signed; leaf 403 has the office's record at the top. The other half of the first scan belongs to another document. The Latin is written out from its abbreviations; the Polish stands in the clerk's spelling. A reference number that the editor had put after one settler's name is not part of the text and is taken out.

## How it was prepared (the public text before 2026-10-30)

The editor ruled the tab too detailed: it now tells only what an AI decided that affected the text (`prepared:` in unit.yml). The full account, kept here:

### Scans

The archive supplied two images, each showing two facing pages. Both were cut at the fold. Three of the four pages belong to the document; the fourth carries another text and is not shown.

### Transcription

The editor transcribed the document and supplied it by paragraph, with the abbreviations of the Latin written out.

### Check against the scans

An AI model (Claude) read against the scans the opening, the whole of the delivery in Polish with the settlers' names and the closing, and the record of entry, and corrected six readings. The middle of the recital of the Tribunal's decrees, about 200 words, was not compared. One correction changes the sense: the delivery was completed "no one contesting it", where the first reading had it formally challenged. A reference number of the editor's that stood after one name was taken out. Each change is logged with its reason.

### Division and dating

The original and the record of its entry are one document, dated 4 November 1771, the day of the delivery; it was brought to Kalisz on 9 November.

### Translation

The English is the editor's own translation and was not made again. It was changed in three places where the text had been corrected. The editor's notes are kept as translator's notes; four that commented on readings since corrected are left out.

### Summary

The summary was written in German from the Latin and Polish and translated into English. Each of its eight statements was then checked against the document. All held.

## The Latin audit (2026-11-27)

Read by a Sonnet led reader and a Sonnet blind reader on the original scans; Claude settled on band s02 of leaf 403. Corrected: "Condescesionis" (the doubt lifted). The other findings were "unsure" names (Łomowa, Klinczper, Welner, Serlatkowski) and stay as transcribed.

## The scan check of 2026-12-01 (docs/SCAN_CHECK_PLAN.md, group 1)

The recital of the Tribunal's decrees, not compared before, was read against the scans by Claude and
two Sonnet readers and held against the two copies of the same act in Konin Gr.142. Corrected:
"exequendis", "paenarum Banitionum", "1mae quidem", "inhaerendo", "tum Decreti", "ac alios", "ubi post
plenariam". Not taken: a reader's "Las" for "teraz zaś" (both copies have "teraz zas"), and the raised-o
forms of "obtent° et publicat°", which belong to the Latin audit's expansions. Left with the editor
(to-do t955): "jurevicentis" (the page begins p- or pr-), "Łomowa", "Frinderberg" (a reader: Frynderberk).

### The editor's spot sheet of 2026-12-02 (to-do t955, t956)

The editor read "Frynderberk" (as the first copy in Konin Gr.142; the second copy has Frinderberg).
Confirmed: "Łomowa". "jurevicentis" stays: the editor offered "previcentis" only as an unsure
alternative, and the first copy in Konin Gr.142 also reads "jurevicentis".
