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
