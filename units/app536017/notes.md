# 53/6/0/-/17 (APP)

Four documents on five pages (one until 2026-12-01). Document 1: an order of the land court at Konin of June 1589
for an inspection on the ground, in Albertus (Wojciech) Trąmpczyński's suit
against Thomas Łukomski over a pond at Łukom that flooded the woods of
Trąbczyn. Latin with a Polish sentence. The earliest document of the
edition. Added on 2026-10-07 in the second Prusimski-era batch. Status
`translated`. Built and verified locally, **not published**; the editor reviewed the folds on 2026-10-07 (`intake/folds.json`).

## What the editor said (2026-10-07)

"With 53/6/0/-/17, obviously don't import duplicate pages. I think with this
one you should try and re-read it, see if you can fix it, but only if you're
confident."

## Provenance and pages

Archiwum Państwowe w Poznaniu, fonds 53/6, unit 17: "Inscriptiones,
relationes, decreta [inducta] 1589".

- **Three scans**, each an opening: `..864` leaves 26v | 27, `..865` leaves
  27v | 28, `..866` leaves 28v | 29. (An earlier note of mine had the third
  as 27v | 28; it is not.)
- **Two pages of the edition**: `0027_a2` (leaf 27) and `0028_a1` (leaf
  27v). The other halves of those scans are cut and set apart; the third
  scan is not cut.
- **Left out of the editor's file**: "[2]", the heading of the sitting (no
  scan; quoted in `about.md`); "[22]", an entry "Thrampczinski Liber" that
  the editor marks "not relevant" (no scan, and a first reading that cannot
  be checked); and the **second reading of leaf 27 verso** (the duplicate).

## Three more entries on the scans, not transcribed

For the editor to decide. They are the same matter or the same people, and
the decree of 1775 cites them:

1. Leaves 27v to 28, "Lukomski Visionem expediet": the same plaintiff
   against **Stanislaus Łukomski**, nearly word for word as ours.
2. Leaves 28 to 28v, "Thrampczinskich Visio": Nicolaus and Joannes
   Trąmpczyński, brothers, against Albertus, over a pond and a mill in the
   stream between Trąbczyn and Szetlewo.
3. Leaves 28v to 29, "Eorundem Visio": the same against Albertus.

With ours read, 1 could be transcribed with the same confidence; 2 and 3
are the same formulas round new facts and would need more care.

**The test reading (2026-11-28, to-do t917)**: the editor asked whether the
three can be transcribed without a mass of errors. Two Sonnet readers read
them blind from the scans (`intake/test_reading_2026-11-28/readerA.txt`,
`readerB.txt`; machine readings, not checked, not the edition's text). They
agree word for word, in order, on 38% of entry 1, 42% of entry 2 and 63% of
entry 3, and the agreement is mostly the court's repeated formulas; the
names, the Polish glosses ("zalial dezena pospolitego rodzayne go dembiny
buchiny" in one reading) and the facts of each entry are where they part.
Each reader was sure of about half its words (A 55-60%, B 45-50%); the top
of leaf 28 verso is under a stain and a pasted slip. Verdict: not without a
mass of doubt. A usable text would need a band-by-band reading by Claude at
high zoom against entry 1's known formulas, and a long spot sheet for the
editor, and would still leave the names and the Polish doubtful.

**Focused reading plan (2026-12-01, to-do t926):** at the editor's word,
skip the repeated court inspection-order boilerplate (the second half of
each entry: ordering the *visio juridica*, messenger chosen by the
defendant, six-week deadline, attendance, return term) and check only the
unique substantive spots:

1. **Entry 1 — "Łukomski Visionem…" (leaves 27v–28):** (a) 27v top:
   heading and defendant's given name (*Stanislaus*/*Stanislaum* Łukomski);
   (b) 27v upper-middle: pond built at Łukom, timing (*anno proximo*) and
   collaborators (*certis viris*); (c) 27v middle: flooded Trąbczyn, Nowa
   Wieś and Osiny, water mechanism (derivation vs retention), and the Polish
   gloss on the trees; (d) 27v middle-lower: 10,000 Hungarian florins
   valuation and equal damages, struck-out words.
2. **Entry 2 — "Thrampczinskich Visio" (leaves 28–28v):** (a) 28 top:
   brothers Nicolaus and Joannes Trąmpczyński vs Albertus Trąmpczyński
   O(r)sa; (b) 28 upper-middle: shared ancient pond in the stream between
   Trąbczyn and *minus Sezlieuo/Sezlinow* (Szetlewek); (c) 28 middle:
   allegation that Albertus seized the whole pond / plaintiffs' half;
   (d) 28 middle: damages figure (*Milli Marc[as?] polon.* — 1,000 Polish
   marks?); (e) 28v lower/stain: what remains legible under the stain.
3. **Entry 3 — "Eorundem Visio" (leaves 28v–29):** (a) 28v top: Nicolaus
   and Joannes vs Albertus and link to the earlier Nicolaus; (b) 28v
   upper-middle: violent occupation of *praedium Drzezgi* (Drzazgi) and
   arable/meadow extent; (c) 28v middle–bottom: boundary route involving
   Kurono/Sezlyewo, Bys…, and the river into Lake Garmyr (Garmin) to the
   shared pond; (d) 29 top: Sezlinow meadows and estate position in
   Trąbczyn; (e) 29 upper-middle: damages figure (*ad quorum/quos millia
   florenorum*).

**The spot sheet (2026-12-01, to-do t949).** The plan above was nowhere the
editor would see it, so the passages were cut from the scans and put on a
sheet (`intake/reading_list.py`: fifteen rows, each with its picture, Claude's
reading at high zoom and the sense). **The verdict of 28 November was too
gloomy**: the readers had whole pages; on a strip of three or four lines, with
the entry already published for the formulas, nearly every word reads, and
several of the plan's readings were wrong: "anno presenti" and "certis vicinis
suis" (not "proximo", "viris"), "detentionem" of the water, "jeszyeniny" (ash),
"Exortis ... Controversiis", "tertium patruum", "Kurowo, Sethlyewo et
Biskupicze", "quor" = "quatuor millia". Claude's, unconfirmed until answered.

## Documents 2 to 4 (2026-12-01)

The editor answered the spot sheet (`intake/reading_list_answers.json`) and the
three entries were built as documents 2 to 4: pages 0028_a2, 0029_a1 and
0029_a2 cut and put in (crops proposed by Claude in `intake/crops.json`; the
image of 0028_a1 renamed for document 2), text in `corpus.txt`, English in
`intake/translation/doc2.yml` to `doc4.yml`, summaries and claim check in
session.

- **The editor's readings stand**: "Otha" (Claude had "Orsza"), "bucziny",
  "Osziny", the ae spellings, "lankamy" (the Polish łąkami), "Eandem",
  "arratorum", "occupat" on leaf 29; the struck-out words left out.
- **"Garmyn"** is the editor's; Claude had read "Harmyn". The division of Trąbczyn
  of 6 October 1693, recited in the decree of 1775 (Konin Gr.145), names the
  ponds "Garmin i Likerowa": the editor is right, and the two readings confirm
  each other.
- **Settled by the editor (t950, 2026-12-01)**: "alias" before "zalial" (they had
  read "a to"); "Ex Certis" in document 1 (Claude's re-reading of 2026-10-07 had
  made their "Ex Certis" into "Exortis") and "Ex certis" in document 4;
  "Judicialibus" for document 1's "motibus[?]".
- **"commune"** (they asked how sure): "stagnū cōe" is the standard
  abbreviation of commune, "stagnum" is a neuter, and the next lines write
  "comūnem et indivisum" and "comūniter et indivise" out. Certain. Where the
  word is spelt out it ends in -nem (the editor), and stands so.
- "citt[averun]t": the scan has citt-rt with a mark above; "cittavit" of document
  1 in the plural. "gurgite[?]" and "occupati[?]" keep their doubt (the editor).
- The head of leaf 28 verso is under a stain: the words are the court's formula
  and are supplied in square brackets (EDITORIAL_RULES, supplied words).
- **Who they are.** The decree of 1775 (Konin Gr.145) cites suits of the same
  sitting of Wojciech (Albertus) with his nephews against Mikołaj Trąmpczyński,
  heir of Szetlewo, over a ditch and a road: the Nicolaus of these entries, and
  the lake "Garmyn" is its pond "Garmin" (both accepted by the editor, t951).
  **The "perpetual division" among three** may be that of 1522 among the brothers
  Wojciech, Mikołaj and Stanisław, which the decree recites (Konin Gr.145, leaf
  669; leaf 690v names only Wojciech and Stanisław): only a possibility. Three
  shares and a Mikołaj fit; but the decree reports of that division only that
  Stanisław got a pond with meadows at Nowa Wieś, does not name Drzezgi, and lies
  67 years before this suit, and nothing says whose sons Albertus and the late
  Nicolaus were. Claude first called it very probable, which the documents do
  not bear. It is on no page.

## The re-reading (2026-10-07)

`intake/corrections.py`: the three paragraphs replaced whole by a reading
from the scans, the editor's text kept in the log. **The method**: every
phrase of the court's order recurs in the entries that follow (leaf 28 top
has the end of the order with no damage), so each was read in two to four
places. Readings that change the sense:

- Heading "Visionem exped[ie]t", not "Visio[ru]m expe[cta]t".
- "Exortis ... Controversiis super citationem literalem".
- "in grave damnum et iniuriam Actoris Aestimationis ad Decem millia".
- "decrevit praesentibusque decernit Visionem Juridicam Nihilominusque
  addidit ... **Ministerialem terrestrem** quem sibi pars Citata elegerit ad
  videndum videlicet et conspiciendum quo in loco cuius in fundo iniuria
  praefata illata et utrum facta necne". The first reading had "Mutem
  terem", which the English took as "a mutual term".
- "Cui Visioni partes ambae interesse debent"; "habituri sunt terminum
  peremptorium ad audiendum a praefata Visione iuris restitutionem coram
  Judicio per Ministerialem".

Still marked: "exped[ie]t", "motibus[?]" (the next entry has what looks
like "juditibus" there), "lucran~", "succumben~", "mix~".

## The link to the decree of 1775

Konin Gr.145 (English pages 30, 45, 46, 61, 62, 74) cites "four Kalisz land
decrees in the Konin land court on Monday before Saint Vitus of 1589"
between Wojciech Trąbczyński and the heirs of Łukomia (Tomasz, Jan and
Stanisław Łukomski, and Barbara Brodzińska), over flooding by a new pond;
the inspection held on them on the eve of St James 1589 and attested in
1592; and an oath laid on Tomasz Łukomski. **This entry is the decree
against Tomasz.** Hence the date: Monday before St Vitus 1589 = 12 June
(`rulings.yml`, `dates: sitting:`, with the basis shown). The editor's
"feria se[x?]ta" in the heading is then "secunda".

## Translation, summary, authorities

- English: revised throughout by Claude in the editor's terms
  (`intake/translation/build_docs.py`, which lists what differs in
  substance). The 33 "[T.N.]" notes are not used.
- Summary: German first, 9 statements, all supported
  (`intake/summaries_draft.py`, `intake/claim_check.yml`).
- People: the Trąmpczyński family entry now takes in this document; new
  family entry Łukomski (`lukomski`), matched here only.
- check_translations.py: 2 rows, none a fault.

## Still to do

- Publishing, at the editor's word. (The folds are the editor's: reviewed on
  the fold page on 2026-10-07, 2 scan(s), 2 of them turned; saved in
  `intake/folds.json` and the pages cut again from it.)
- The editor's word on the three entries not transcribed.
- The editor's look at the reading and the English.

## Form and language (taken off the public page, 2026-10-30)

The editor ruled the section too descriptive: the languages went to the header, and what changes how a document is read stays in "Contents". The old text:

The entry begins halfway down leaf 27 under a heading in large letters, "Łukomski Visionem expediet", and ends in ten lines at the top of leaf 27 verso. The Latin is abbreviated in nearly every word; the transcription fills the abbreviations out, and marks the five places where a word is not fully read. 

Three more entries on the same leaves concern the same people and are not transcribed. The next, on leaves 27 verso and 28, is the same plaintiff's suit against Stanislaus Łukomski in nearly the same words. Two more, on leaves 28 to 29, are suits of Nicolaus and Joannes Trąmpczyński against Albertus. 

The entry has no date of its own. The heading of the sitting stands on leaf 2, which the editor transcribed but which is not among the scans: "Actum in terminis terrestribus particularibus Coninensibus feria se[x?]ta ante festum Sancti Viti Martyris proxima Anno Domini 1589 in Conin celebratis". That is, it was done at the particular land court terms of Konin, held at Konin on a weekday before the feast of Saint Vitus the Martyr (15 June) 1589. The editor read the weekday with a doubt. The decree of 1775 gives the day of these decrees as the Monday before Saint Vitus, which in 1589 was 12 June, and the document is dated from that.

## How it was prepared (the public text before 2026-10-30)

The editor ruled the tab too detailed: it now tells only what an AI decided that affected the text (`prepared:` in unit.yml). The full account, kept here:

### Scans

The archive supplied three images, each showing two facing pages of the bound volume. The entry given here stands on the right page of the first image and the left page of the second; those two were cut at the fold and are kept whole. The other pages carry none of the transcribed text and are not shown.

### Transcription

The editor transcribed the entry and supplied it by paragraph. The hand of 1589 abbreviates nearly every word, and the first reading left most words of the court's order in doubt, with 109 marks of doubt in all. The editor's file also had the end of the entry in two readings, an entry from leaf 22 marked as not relevant, and the heading of the sitting from leaf 2. Leaves 2 and 22 are not among the images. The heading is quoted in the description of this holding; the entry from leaf 22 and the second reading are left out.

### Reading again from the scans

At the editor's request an AI model (Claude) read the entry again from the scans, to put it right where that could be done with confidence. It could, because the three entries that follow on the same pages are orders of the same kind in the same set words, and the next one is the same suit against another defendant nearly word for word. Each phrase was read in all the places it occurs. The whole text was replaced by this reading; the editor's first reading is kept beside it in the log. Five places stay marked as not fully read: the tense of the verb in the heading, one word after "under the penalties", and three words whose endings the clerk did not write.

### Division and dating

The entry is one document. It has no date of its own, and the editor's reading of the weekday in the heading of the sitting is in doubt. The boundary decree of 1775 cites this order with its day, the Monday before Saint Vitus 1589, which was 12 June. The document is dated from that.

### Translation

The editor's English had been made from the first reading and marked 33 places as unresolved. It was revised throughout by Claude to follow the new reading, keeping the editor's terms. The largest change: the court does not set "a mutual term"; it adds one of its messengers, chosen and paid by the defendant, to see where and on whose ground the wrong was done. The editor's notes, each on a word that was then unread, are not used.

### Summary

The summary was written in German from the Latin as read again and translated into English. Each of its nine statements was then checked against the document. All held.

## The Latin audit (2026-11-27)

Read by a Sonnet led reader on the original scans. Nothing was proved against the transcription: the reader's findings were "unsure" readings of abbreviation strokes and of names, struck words rightly left out, and (Kalisz Gr.425) one Polish word, "kładamy" for "kłodamy", kept for the later Polish audit. The text stands as it was. The findings are in review/latin_audit/app536017/reader_a.json (not committed).

## The headings of the sittings (2026-11-27)

The editor photographed and transcribed the heading of the sitting ("Actum in
...") that each undated entry stands under, with its page (to-do t915).
`sitting_headings.yml` keeps each heading as the editor wrote it, its page and
its English; the site shows it at the head of the entry's first page in every
view, marked "[p. ...]", set apart from the entry's own text (it is not on the
entry's page image). The entries are dated by them (`dates: sitting:` in
`rulings.yml`). Every heading's feast reckoning agrees with the weekday and the
day of the month it states, which checks the readings; where an entry's date
was a month or a year, it is now the day of its sitting.

- The heading opens the land court's term at Konin on the Friday before St
  Vitus 1589, 9 June. The entry keeps 12 June: the boundary decree of 1775
  cites the decrees of this sitting as given on the Monday before St Vitus,
  inside the term.
