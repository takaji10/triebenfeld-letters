# Guradze (1898): notes

## How it came in (2026-10-19)

From the editor's folder "Books": "Der Bauer in Posen (Guradze, 1918)
(Fixed).md" is `original.md`, "(English).md" is `english.md`, copied
unchanged. The year in the file names is wrong: the work is of 1898 (the
editor; the preface is dated "Halle a. S., im Frühjahr 1898"). The English
is Claude's (the editor).

A scan is at archive.org, `derbauerinposen00guragoog` (digitised by Google
from the University of California, 108 pages). It says the work appeared in
the *Zeitschrift der historischen Gesellschaft für die Provinz Posen*.

## Alignment

**Being read against the print (begun 2026-11-30, the editor's word).**
The editor's file is the version printed in the *Zeitschrift der
Historischen Gesellschaft für die Provinz Posen* XIII (1898), pp. 243-339,
not the Halle dissertation of the same year that archive.org's
`derbauerinposen00guragoog` holds. The dissertation is "I. Theil
(1772-1815)", with "(seit 1772.)" in the title, a longer preface (the "great
reform law of 8 April 1823" and a promised statistical last part) and its
own pages (chapters on pp. 1, 15, 38, 58, 74 and 83 of 97). The journal's
text matches the editor's word for word on the pages compared. The journal
is read from the University of Toronto's scan of volumes XIII-XIV
(archive.org, `zeitschrift1314histuoft`, leaf = page + 20). The numbers in
the editor's contents (1, 2, 14, 33 ...) were their Google Docs pages, not
the print's, and the contents is left out.

Claude reads each page against the scan (the editor does not read German;
their word, 2026-11-30: Claude reads, second readers only for doubtful
passages; none was needed). Everything is made by `intake/build.py` from the
editor's two files, kept unchanged in `intake/`, and these lists:
`corrections.tsv` (each correction to the German, with page and reason:
119), `page_starts.tsv` (the first words of each printed page),
`print_slips.tsv` (the print's own slips, kept as printed), and for the
English `corrections_en.tsv` and `page_starts_en.tsv`. Only the reading of
the editor's file is corrected: the print's own spellings and slips stand
("Speziakakten", "Gutshern", "Verhälnisse"). The print's spaced type for
emphasis is not rendered, as in the editor's file. Each note stands at the
foot of the page where its number is. The print's "ꝛc." (etc.), which the
OCR read as "u.", is restored. **The German is done: all of pp. 243-339,
read 2026-11-30.** **The English is done too (2026-12-01)**, and the site
cuts the work by printed page (`work.yml`, `[p. N]` marks; the index's
exceptions and the link `guradze1898-emancipation` moved from chapter keys
to pages). How the English of chapters II to VI was made:

- **Pp. 258-300 (most of chapters II and III) were never translated**: the
  editor's English file carries the German there. At the editor's word
  (Sonnet translation, Claude checks) six Sonnet sub-agents translated it in
  batches, six others reviewed each batch against the German (one error
  found: "unmarried" for "vacant"), and Claude settled the terms across the
  batches (Annehmungsbriefe as "letters of acceptance (Annehmungsbriefe)",
  the domain office's people, "Hofgericht", "dependants"). The text is
  `intake/translation/a1.md` to `b3.md`, spliced in by `build.py`.
- **Pp. 301-339**: five Sonnet chapter readers read the editor's English
  against the corrected German and proposed the page starts and the
  corrections; Claude checked every row before it went in (three changed:
  pp. 304, 324, 332). The rows are in `corrections_en.tsv` and
  `page_starts_en.tsv`.

Found:

- The editor's file turned the print's "A." and "B." (the two classes of
  peasant, pp. 248 and 250) into a numbered list; restored.
- **Note mark 3 on p. 245 has no note**: the print sets "Grundherrn.³)" but
  prints no third note on that page or the next. The editor's file gives
  the note as "-" (note 4 in its numbering); kept.
- **A note the editor's file lacked** (p. 324): "In der Woche; es sind das
  die eigentlichen kleinen Gespann-Bauern", on the "Drei-, Zwei und
  Eintägner" of the Polajewo table. It is numbered 171a, so that no later
  number changes. The table itself (pp. 323-324, the services of the
  Polajewo peasants) had lost its row numbers, ditto marks and the second
  Halbbauern row; read again from the print, split at the page turn where
  the print repeats its heading.
- The print's own slips, kept: the text (p. 255) puts the extraordinary
  Reichstag and its constitution "of 24 February of that year" in 1766, its
  note "Constitution vom 24. Februar 1768"; the ordinance of 8 November
  1773 is "vom 6. November" once (p. 279); the declaration of 25 March 1790
  is "25. Februar" once (p. 294); the Warsaw ordinance is of "24. Dezember
  1807" (p. 325) and "21. Dezember" after it, and "21. Dezember 1808" three
  times (pp. 331, 337, 338). All in `intake/print_slips.tsv`.
- Guradze's cross-references count the article's own pages from 1: "S. 2
  Anm. 1" (note 5) is p. 244, note 1; "S. 3 Anm. 2" (note 9) is p. 245.
  The journal page is the article's page plus 242.

**The English's notes**: they were never translated; each is a copy of the
German note, numbered on its own. Three were not Guradze's but the
translator's queries ("1750s?", "possibly local advisers", a general
definition of corvée) and are dropped; six German notes had no mark in the
English (1, 2, 4, 5, 26, 167). The English now takes the German numbers and
the corrected German notes (`intake/english_notes.tsv`). The English of
chapter I was also corrected where it got the German wrong: "Holländer"
and "Hauländer" the wrong way round (p. 244), the Constitution of 1543
left out (p. 246), "provocirt" given as "provoke" (p. 256), and others, each
with its reason in `corrections_en.tsv`.

## Spot check of the English

The opening of chapter IV read against the German (2026-10-19): right in
substance but weaker than the German: "die größten Vortheile" (the greatest
advantages) is "benefited significantly", "die ersten gewaltigen Schritte"
(the first mighty steps) "the first significant steps". A passage an answer
rests on is to be read in the German.

## Why it is here

Kept from the work's account, which said it on the page until the voice review of 2026-10-29 (the editor: the reasoning for why a work is relevant is for the notes, not the reader):

> It is the background to the tenures of the Olęder settlers and the
> hereditary leases of 1805 and 1806 on the Trąbczyn estate, which it does not
> name.
