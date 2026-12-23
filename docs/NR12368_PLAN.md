# III. HA MdA, III. Nr. 12368: indexing and transcribing the unit

Planned 2026-12-23. Slug `iiihamdaiiinr12368`. It continues Nr. 12367: the cover
calls it "Vol. III vom Januar 1834 - May 1836" of the Foreign Ministry's file on
the compensation request of Frau von Miączyńska, born Prusimska, the claim of
Weigel against her, and that of the Lichnowski brothers. The scans are in
`Downloads\74416_Lacko\III_HA_MdA_III_Nr_12368` (86 images, order 74416).

## What is there

From a survey of thumbnails, to find blank sides and the hand on each page.
**Nothing has been read for content**, apart from the cover and a few headings
and datelines; the descriptions below are provisional.

117 written sides, one of them the cover. About 73 are fair hands (letters,
clerk's copies, translations), about 39 are drafts with corrections, and 4 are
short registry notes.

| Scans | What it looks like | Hand |
|---|---|---|
| 0002 | cover | |
| 0005-0027 | 1834 to October 1835: reports from Warsaw, translations, letters signed Lichnowsky, ministry drafts | mixed |
| 0029-0044 | November and December 1835: a report, translations (one appears to be an imperial decree), a long draft (0033-0040), drafts on blue paper | mixed |
| 0045-0052 | December 1835 to May 1836: short letters and drafts | mixed |
| 0054-0079, 0080 left | April 1836: a letter to the minister Ancillon with copies from the Oberlandesgericht at Ratibor on Prince Hohenlohe's estate, including a table of creditors (0060-0067) | fair, the cleanest in the volume |
| 0080-0084 | drafts of 4 May 1836, the last in the volume | drafts |

## Page splits (waiting on the editor)

`units/iiihamdaiiinr12368/intake/holding.py` holds the folds, the page edges
(30 px off the left, 150 px off the right, clear of the ruler) and the sides left
out, with the reason for each scan where it matters. Nothing is cut until the
editor has checked the fold page (`holding.py --sheet`); their saved file goes to
`intake/folds.json`, then `holding.py --crop`.

## Reading order

The editor: the cleanest pages towards the end first, working backwards, since
the file is mostly chronological and the late pages give context for the early
ones.

**Pass 1: the fair pages, last to first.**

1. The Ratibor enclosure and its covering letter (0080 left back to 0054). The
   table of creditors (0060-0067) is read cell by cell and checked against its
   sums.
2. 0052, 0047, 0045, 0043 left, 0042, 0041, 0033 left to 0029, 0025 left, 0024,
   0020, 0019, 0015, 0014, 0012 to 0008, 0006 left, 0005.

**Pass 2: the drafts, last to first.** 0084-0080, 0050-0049, 0044-0043,
0040-0033, 0027-0025, 0023-0021, 0017-0016, 0006 right. By now the report each
draft answers has been read. The ministry's "zu No. ..." numbers on the drafts
link them to the journal numbers ("No. ... B.") on the incoming papers.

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
