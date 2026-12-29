# III. HA MdA, III. Nr. 12368

The third volume of the Foreign Ministry's file on Michalina Miączyńska's claim, January 1834 to May 1836.
Volumes 1 and 2: `iiihamdaiiinr12366`, `iiihamdaiiinr12367`. Plan of the work: `docs/NR12368_PLAN.md`.

## Made

- Transcribed from the scans (2026-12-23 to 12-25): 74 clean pages, then the 39 draft pages. Readings and
  their settling: `intake/settle.py` (a record). The corpus is built from the page files by
  `intake/build_unit.py` (30 documents; the editor's choice of 2026-12-25: each draft its own document).
- Title: the archive's catalogue title; the cover's heading is kept as `archive_title`.
- English by four Sonnet readers from the translator's own instructions (`intake/translation/`), checked by the
  translation checks and Claude. Summaries written in German (`intake/summaries_draft.py`), claim-checked by a
  second reader (`intake/claim_check.yml`: 159 statements, 27 weakened or cut, a few identifications from
  neighbouring documents kept). Spot sheet: none, at the editor's ruling for this holding (only doubts that
  change a letter's meaning; none does). The doubtful readings are in `intake/unresolved.md`.

## What the volume adds

- **Weigel was paid.** Document 16 (the Polish Commission of Finance, 4/16 November 1835): the treasury took
  over the claim of 180,000 złoty by a settlement of 25 July 1832 between Weigel and Lubowidzki and paid
  "vollständig die Valuta". The sum paid is not named. The pages that said payment was unknown are corrected.
- The Tsar's decree of 3/15 June 1835 (document 12), with its exception in Art. 2.
- The Ratibor court's account of Prince Hohenlohe-Ingelfingen's estate and its list of 135 creditors' cases
  (documents 23 to 28). The list is a table; the column heads repeated on its later pages are left out of the
  table (their spelling varies from page to page; the page files keep them), as is the catchword "Abschluß".

## Where the documents differ

- Document 16 dates the judgment of the highest court for Miączyńska against Weigel **17 July 1830** (read on
  page 0042_a2); the report of 1834 (AGAD, `agad118501169`) has 15 and 17 July **1826**. The edition keeps 1826
  in its own account and the letter as written.
- The annuity fund: document 27 (the court) dates the resolution 5 September 1826 and the priority judgment
  16 April 1825; document 29 (the ministry's draft) gives the resolution the date 16 April 1825. Read on the
  page: the draft's slip.
- Document 26 and 28 add to 22,506 thalers where the total needs 22,560 (page 0067_a2; page 0072 has 22,560).
- On 2026-12-25 two dates of document 29 first read "15 October 1815" and "7 May 1827" were corrected on the
  images to **15 December 1815** and **3 May 1827** (this clerk's "Decbr." and "3"), which agrees with the court.

## Added 2026-12-25 (the editor)

- Catalogue title and permalink (read from the archive's page).
- Connections: `weigel-settlement-1832` and `lichnowski-suit-1827-1835` in `reference/connections.yml`.

## Published

2026-12-25, at the editor's word.

## Catchwords (2026-12-29)

The readers had marked the catchword at the foot of each page (`intake/readers/<page>_r1.txt`,
`_r2.txt`, lines `{catchword} ...`), but the build kept them in the main text. Seventeen are now
in `catchwords.yml` (documents 1, 6, 9, 11, 13, 14, 15, 17, 23, 27, 28, 29), so the reading text
drops them and the word is said once. `reference/english_corrections.yml` removes the doubled
English renderings in documents 1, 9, 11, 23 and 27; the other pages were already translated
across the break. Document 1's `Bevorwortung` is the catchword at the foot of page 1 (the
settled docket line in `intake/settle.py`); the two image readers took it for a pencil docket
word, but the transcription record and the duplicate in the English agree with the catchword
reading.
