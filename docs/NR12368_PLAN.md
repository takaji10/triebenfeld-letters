# III. HA MdA, III. Nr. 12368: indexing and transcribing the unit

Planned 2026-12-23. Slug `iiihamdaiiinr12368`. It continues Nr. 12367: the cover
calls it "Vol. III vom Januar 1834 - May 1836" of the Foreign Ministry's file on
the compensation request of Frau von Miączyńska, born Prusimska, the claim of
Weigel against her, and that of the Lichnowski brothers. The scans are in
`Downloads\74416_Lacko\III_HA_MdA_III_Nr_12368` (86 images, order 74416).

## What is there

The hand on each page is in `intake/pages.csv` (a Sonnet reader, from contact
sheets of the cut pages, 2026-12-23; no page is clipped or blank). 117 pages: the
cover, 55 fair, 39 drafts, 17 table pages, 5 short notes.

| Pages | Hand |
|---|---|
| 0002 | cover |
| 0005-0052 | mixed: fair pages, drafts and a few notes (the long draft is 0033 right to 0040) |
| 0053-0059 | fair |
| 0060 left to 0068 left | the table of creditors |
| 0068 right to 0080 left | fair |
| 0080 right to 0084 | drafts, the last in the volume |

**Little has been read for content.** Seen so far: the cover; on 0054 a letter of
19 April 1836 to the foreign minister Ancillon about the claims of the Polish
Government Commission of Revenue and Treasury on the estate of the late Prince
Friedrich Ludwig von Hohenlohe-Ingelfingen, sending reports of the
Oberlandesgericht at Ratibor; after it the judgment of the Geheime Ober Tribunal
and its enclosures.

## Page splits

Approved by the editor on 2026-12-23 (`intake/folds.json`); the 117 pages are cut
into the scan folder's `processed\`.

## Progress

2026-12-23: scans 0054 to 0080 left are transcribed (47 pages: the covering
letter, the two Ratibor reports with their enclosures, the creditor table with
all 135 entries), each page by two readers, settled into `transcriptions/`
(`intake/settle.py`). Doubtful readings: `intake/unresolved.md`. Not yet done for
them: the index, the line ends and catchwords check, the set-apart voices, the
document boundaries. Batch 1 of the rest done the same day (0041, 0042, 0043
left, 0045, 0047, 0052; 53 pages in all). Batch 2: 0029-0033 (seven pages, the
imperial decree of 3/15 June 1835 among them; 60 in all), read from two half-page
images a page (`strips.py --halves`), which is quicker and stays well under the
readers' image limit. Batch 3: 0014, 0015 (two pages), 0019, 0020, 0024, 0025
(seven pages; 67 in all), and the disputed places of 0057-0079 judged again on
the images. Batch 4: 0005, 0006 left, 0008-0011 and the cover (74 pages in all:
every clean copy). Four short office notes (0012 right, 0022 right, 0023 left,
0050 right) are left out with the drafts. Next: the spot sheet of the doubtful
readings, and the document divisions put to the editor.

## Document divisions (approved by the editor, 2026-12-23)

By piece; a report stays with the translation it sends. Pages are the clean
copies only.

| Doc | Pages | What it is | Date |
|---|---|---|---|
| 1 | 0005-0006 | Niederstetter's report | 3 Jan 1834 |
| 2 | 0008-0009 | his report, with the translation of Lubowidzki's letter of 13 Feb | 21 Feb 1834 |
| 3 | 0010-0011 | his report, with the translation of the Justice Commission's letter of 14 Apr | 19 Apr 1834 |
| 4 | 0014-0015 | the Lichnowskis' petition, Brieg | 1 Sep 1834 |
| 5 | 0019-0020 | report, with the translation of the Treasury's letter of 24 Oct | 6 Nov 1834 |
| 6 | 0024-0025 | the Lichnowskis' petition | 5 Oct 1835 |
| 7 | 0029-0033 | report, with the translated letter of 11/23 Oct and the imperial decree of 3/15 Jun 1835 (letter and decree share a page) | 3 Nov 1835 |
| 8 | 0041-0043 | report, with the translated Commission letter of 4/16 Nov | 5 Dec 1835 |
| 9 | 0045 | letter from Berlin about the Grotowski school foundation's 20,000 thalers | 22 Dec 1835 |
| 10 | 0047 | report | 31 Dec 1835 |
| 11 | 0052 | report | 30 Apr 1836 |
| 12 | 0054 | Mühler to Ancillon | 14 Apr 1836 |
| 13 | 0056-0058 | report of the Ratibor court on the Prince's estate | 15 Mar 1836 |
| 14 | 0059 left | extract from the Prince's estate inventory | copy of 15 Mar 1836 |
| 15 | 0059 right-0066 | the list of the creditors' 135 cases | |
| 16 | 0067-0068 left | account of the liquidation estate | 18 Feb 1836 |
| 17 | 0068 right-0071 | Ratibor court's report on the petition of Bauch & Focke | 15 Mar 1836 |
| 18 | 0072-0080 | that report's five enclosures (account, court resolution of 1826, claim of 1825, minister's order of 1826, judgment); the first two share a page | 1825-1836 |

## Drafts in the holding

The editor, 2026-12-23: **drafts are shown as page images without text; in
place of the text the page says that it is a draft and links to the clean copy
that has been transcribed.**

**Matched the same day** (two readers, `intake/drafts_r1.md` and
`drafts_r2.md`; Claude checked every heading): the drafts are the ministry's
own outgoing letters, so **none of them has a clean copy of itself in this
file**. Each can link to the document it answers or passes on. The "zu Nro." /
"ad Nr." at a draft's head is the receipt number stamped on that document.

| Draft pages | What it is | Date | Document |
|---|---|---|---|
| 0006_a2 | to the Lichnowskis, sending the consul's report | 14 Jan 1834 | 1 |
| 0016_a2-0017_a1 | to the consul Niederstetter (zu 6771) | 11 Sep 1834 | 4 |
| 0017_a1-0017_a2 | to the Lichnowskis | 11 Sep 1834 | 4 |
| 0021_a2-0022_a1 | to the Lichnowskis (zu 8453) | 29 Nov 1834 | 5 |
| 0025_a2-0027_a2 | to Niederstetter (zu 8114) | 21 Oct 1835 | 6 |
| 0033_a2-0035_a1 | to the Lichnowskis (zu 8957), on the Tsar's decree | 5 Dec 1835 | 7 |
| 0035_a2-0038_a1 | to the minister Count Lottum, on the Eysenhardt heirs' claim | 5 Dec 1835 | 7 |
| 0038_a1-0040_a2 | to the minister Altenstein, on the Grotowski foundation | 5 Dec 1835 | 7 |
| 0043_a2-0044_a2 | to Niederstetter (ad 9932) | 23 Dec 1835 | 8 |
| 0049_a2-0050_a1 | to the Justice Minister Mühler (ad 166); Mühler answers it in document 12 | 19 Jan 1836 | 10 |
| 0080_a2-0084_a1 | to Niederstetter (ad 3374); copies out much of the court report of document 17 | 4 May 1836 | 12, 17 |
| 0084_a1 | to Mühler, thanking him | 4 May 1836 | 12 |

Registry notes (the office's own deadline notes, not letters): 0012_a2 (Aug
1834), 0022_a2-0023_a1 (1835), 0050_a2 (Mar 1836). Pages 0017_a1, 0038_a1 and
0084_a1 each hold the end of one draft and the start of the next.

**Decided by the editor, 2026-12-23: the drafts are transcribed after all**
(39 pages), in small batches, each on the editor's word to go on, last drafts
first. The four registry notes stay images, labelled as office notes. This
replaces "Scope" below. Draft images: `strips.py --draft`; readers follow
`intake/DRAFT_BRIEF.md`. **A draft page takes six images, so a reader gets at
most three pages** (with six, both readers of D1 ran past their image budget).

| Batch | Pages | State |
|---|---|---|
| D1 | 0080_a2-0083_a1 (May 1836 draft, 6 of its 8 pages) | transcribed 2026-12-25 |
| D2 | 0083_a2, 0084_a1, 0049_a2, 0050_a1, 0043_a2-0044_a2 | transcribed 2026-12-25 |
| D3 | 0035_a2-0040_a2 (the drafts of 5 December 1835 to Lottum and Altenstein) | transcribed 2026-12-25 |
| D4 | 0025_a2-0027_a2, 0033_a2-0035_a1 (the drafts of October and December 1835 on the Lichnowsky claim) | transcribed 2026-12-25 |
| D5 | the rest, 0006_a2 to 0022_a1 | transcribed 2026-12-25 |

Draft pages are read from coded images (`intake/draft_seal.py make`: image 1 the margin, 2 to 6 the writing
column), two readers, three pages each; `draft_seal.py take` rejects a reading whose codes are wrong and
copies the others to `intake/readers/`. Claude then opens the page images, settles the differences and
adds the page to `settle.py`. D1: all 12 readings had the right codes.

## Integrity check (the editor, 2026-12-23: "we can't have fake readings")

Every one of the 74 pages was read again blind from images carrying random
codes (`intake/sealed.py`; readings in `intake/sealed/`, codes in
`intake/sealed_codes.json`): 74 of 74 gave the right codes, and the session log
shows no reader opened a transcription. Against our text: 204 places differ in
12,799 words (case, points, accents, ss/ß and c/k are not counted).

**Next, before any draft is read:** settle the 204 places of
`intake/sealed_differences.txt` (ours | blind reading) on images that show,
names, dates and sums first; then the spelling differences the comparison
ignores. Drafts are then read with `sealed.py` too: coded images, two readers.

### Settling the differences

Batch 1 (2026-12-25): 0002_a to 0010_a2, the first 26 differences. Changed: "Hochwohlgeborn" twice on 0009
and "ev." (for "w.") in the margin note of 0010. The rest are the same words listed in another order (the
receipt stamps), the archive's own label, or doubts already marked in the text. **178 left**, from 0014_a2 on.

Batch 2 (2026-12-25): 0014_a2 to 0032_a2, 22 differences. Changed: the pencil notes of 0014 and 0024 put
back to what the pages themselves carry (the text had the note of the sheet underneath); "hieselbst" on
0032; "5853" without its doubt; "1[0?] September" on 0020. **156 left**, from 0041_a2 on.

Batch 3 (2026-12-25): 0041_a2 to 0052_a2, 30 differences. Changed: "Rücksicht" (for "Hinsicht") on 0043;
"Rrthlr" on 0045; the receipt stamps of 0045, 0047 and 0052 read "p d", not "pr"; the comma in "90,187" on
0042; doubt marks on a leaf count (0042), a signature (0043) and a date (0047). **126 left**, from 0056_a2 on.

Batches 4 and 5 (2026-12-25): 0056_a2 to 0063_a2. Changed: "gradehin" on 0058; "Fascicel" (for
"Fascicul") on 0060 and 0063; doubt marks on "Slawencitz" (0059), "ab agnitionem" and "Slawentzitz"
(0060) and creditor 66's name (0063). Ordinal endings and the flourishes of "ggr" and "sgr" are written
as before. Page 0054 had been missed in batch 3 and was settled with these: the small number under
"III 2724" is "24[?]3" again.

Batches 6 and 7 (2026-12-25): 0064_a1 to 0080_a1, the last 71. Changed: "[v?] Giesche" (0065),
"6 proCt" (0065), "Namen des Liquidanten" (0066), "v" restored before "Hohenlohe" three times (0074,
0075), and "Schuldentilgungsfond", the "en" written in under the line (0076). **All 204 differences
are settled.** The editor then asked for the drafts (2026-12-25); the spelling differences the comparison
ignores and the spot sheet are still to do.

## Picking this up elsewhere

The editor (2026-12-23): work in **small batches, about six pages, and stop after
each until they say to go on**, so that a token limit never strands work.

- The work is on the branch `nr12368-wip` (a push of it does not publish; only
  `main` does). Merge it into `main` to carry on there.
- **The scans are not in the repository.** Copy the folder
  `III_HA_MdA_III_Nr_12368` (86 images) to the other computer, set the
  environment variable `NR12368_SCANS` to its path, and cut the pages with
  `python units/iiihamdaiiinr12368/intake/holding.py --crop` (the folds are
  saved in `intake/folds.json`).

One batch:

1. `python units/iiihamdaiiinr12368/intake/strips.py <pages>`
2. Two Sonnet readers, each briefed with `intake/READER_BRIEF.md`, its name
   (r1 or r2) and at most six pages. Commit their files as soon as they arrive.
3. `python units/iiihamdaiiinr12368/intake/compare.py <pages>`
4. Settle each difference on a crop (`zoom.py`, `lines.py`, `words.py`,
   `rows.py`), enter it in `settle.py`, run `settle.py`.
5. Put doubts in `intake/unresolved.md`, update Progress above, commit, push
   (`git push origin main:nr12368-wip`).

## Scope

The editor, 2026-12-23: **only the clean copies are transcribed; the drafts are
skipped.** This replaces pass 2 below. The page images of the drafts stay.

## Reading order

The editor: the cleanest pages towards the end first, working backwards, since
the file is mostly chronological and the late pages give context for the early
ones.

**Pass 1: the fair pages and the table, last to first.** 0080 left back to 0068
right; the table (0068 left to 0060, read cell by cell and checked against its
sums); 0059 to 0052; then the other fair pages of 0005-0047 as listed in
`pages.csv`.

**Pass 2: the drafts and notes, last to first.** By then the report each draft
answers has been read.

## The index

`units/iiihamdaiiinr12368/intake/index.csv`, one row per page, filled as each page
is read: page, scan, side, hand (fair, draft, note), document, date, writer,
addressee, kind (report, draft, translation, copy, enclosure, registry note),
journal number, the number it answers, language, one line of content, doubts.

A running `intake/context.md` lists the people, places, offices, file numbers and
sums, each with the page it was first read on. It helps to decide between two
readings of a word on a page. It never supplies a word the image does not show.

## Method

- One document, or at most about five pages, at a time; each batch committed.
- Two independent readers (Sonnet) from full-resolution strips; Claude settles
  disagreements on crops. Figures are checked twice.
- Office marks, margin notes and second hands are set apart, and catchwords
  listed, as the file is read (`docs/GOVERNMENT_FILES.md`).
- How the pages group into documents is put to the editor before the
  boundaries are cut (letters with their enclosures, drafts on a letter's sheet).
- Doubtful readings go on one spot sheet linked from the to-do page.
- No paid model runs.

## After the transcription

With the editor's metadata: `unit.yml`, the build, translation and summaries in
the session with the claim check, the holding page, people, places and glossary,
timeline entries, and the connections with Nr. 12366, Nr. 12367 and the
Hohenlohe papers. Nothing is published until the editor says so.
