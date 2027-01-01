# Plan: the literature

Status: **agreed with the editor 2026-10-19; texts brought in and cut into
passages (`dataset/literature/`); the site pages, the index and the first
links built and published (2026-10-19). The second set of six works
(section 10) built, indexed, linked and published the same day.** When the work is done, the standing parts move into
`DATA_MODEL.md`, `NEW_UNIT.md` and `HOUSE_STYLE.md`, and this file becomes a
record of how it was decided.

The aim (the editor, 2026-10-19): books and articles that help to understand
the archival sources, kept apart from them, so that when every holding is in
the editor can put targeted questions to the whole: "was Triebenfeld falsely
inflating the value of the Trąbczyn estates?", "did the Olęders' customs
shape how they farmed?". The literature is context for those questions. It is
not part of the edition's text and is not edited to its standard.

---

## 1. The works

Supplied by the editor in October 2026 (their folder "Books"), each in its
original language and in English. **The English translations were made by
Claude** (the editor, 2026-10-19).

| Slug | Work | Language | Page marks | On the site |
|---|---|---|---|---|
| `paciorkowski1776` | Marcin Paciorkowski, *Regula processus granicialis campestris Regni Poloniae*, 2nd ed., Częstochowa 1776 | Latin | `[p. N]` | yes |
| `held1801` | [Hans von Held], *Die wahren Jacobiner im preussischen Staate*, 1801 | German | `[p. N]` | yes |
| `feuerbraende1807` | [Friedrich von Cölln], *Neue Feuerbrände*, vol. 1, parts 1-3, Amsterdam and Cölln 1807 | German | `[p. N]` | yes |
| `materialien1861` | [anonymous], *Materialien zur Geschichte polnischer Landestheile unter preussischer Verwaltung*, part 1, Leipzig 1861 | German | `— N —` | yes |
| `guradze1898` | Franz Guradze, *Der Bauer in Posen*, Halle 1898 | German | `[p. N]` | yes |
| `seidel2018` | Hans-Joachim Seidel, *Friedrich Ludwig Fürst zu Hohenlohe-Ingelfingen*, Ulm 2018 | German | `[p. N]` | **no** (§4) |

The second set (their folder "Books_2", 2026-10-19; section 10):

| Slug | Work | Language | Page marks | On the site |
|---|---|---|---|---|
| `breyer1935gaue` | Albert Breyer, "Deutsche Gaue in Mittelpolen", 1935, chapters V and VI (Kalisz and Konin) | German | `[p. N]` | yes |
| `breyer1935mutterland` | Albert Breyer, "Ostdeutschland als Mutterland der deutschen Siedlungen in Mittelpolen", 1935 | German | `[p. N]` | yes |
| `breyer1938` | Albert Breyer, "Die deutschen ländlichen Siedlungen des mittelpolnischen Warthebruchs", 1938 | German | `[p. N]` | yes |
| `zychlinski1885` | Teodor Żychliński, *Złota księga szlachty polskiéj*, vol. 7, pp. 187-188 (the Prusimski) | Polish | `[p. N]` | yes |
| `zychlinski1891` | Teodor Żychliński, *Złota księga szlachty polskiéj*, vol. 13, pp. 219-225 (the Miączyński) | Polish | `[p. N]` | yes |
| `pachonski1982` | Jan Pachoński, "Prusimski ... Antoni", *Polski Słownik Biograficzny*, vol. 28, pp. 582-584 | Polish | `\[N\]` | yes |

Found when they were brought in:

- **`blackregister.txt` is not a separate work.** It is pages 140 to 171 of
  the Materialien, word for word: the black register, the list of the Crown
  and church estates given away in 1794-1798 (printed, the Materialien says,
  from a manuscript in Held's papers), with Triebenfeld's entry (16/38) on
  pages 162-164. It is not brought in twice.
- **Triebenfeld's entry in the black register is not about Trąbczyn**: it
  lists Piotrow, Koscielna Wies, Glogowa, Krzywo Sondowo and the lordship of
  Lasky, with their value at the gift, the Kalisz valuation of 1797 and the
  sale prices of 1801. It bears on how such estates were valued, not on
  Trąbczyn's value itself.
- **The Paciorkowski file named "(French)" is the Latin original.**
- **Guradze is of 1898**, not 1918 as the file name had it (the editor; the
  preface is dated "Halle a. S., im Frühjahr 1898"). The archive.org copy
  (`derbauerinposen00guragoog`, digitised by Google from the University of
  California, 108 pages) says the work appeared in the *Zeitschrift der
  historischen Gesellschaft für die Provinz Posen*. The editor's text has no
  page numbers. That copy is the Halle dissertation, a different printing:
  the editor's text follows the Zeitschrift (XIII, pp. 243-339; archive.org
  `zeitschrift1314histuoft`), against which Claude read and paged it
  (2026-11-30, the English 2026-12-01; the work's `notes.md`).

## 2. What the literature is, and what it is not

- **Each work is brought in whole, as the editor supplied it, and never
  tidied**: the same rule as a transcription (`EDITORIAL_RULES.md`). A
  slip in the editor's text is noted, not corrected, unless the editor
  corrects the file.
- **It is not a holding.** No scans, no marks of doubt, no line-by-line
  review, no spot sheets. It never counts in the edition's figures
  (documents, pages, marks of doubt), never appears in the document lists,
  the browse page or the timeline. A newspaper item or a printed edition of
  a single charter about the estate is still a holding (Kuryer Polski, the
  Kodeks): the test is whether it is a document *of* the estate's history or
  a work *about* that history or its setting.
- **Each work says what kind of witness it is.** Held (1801) and Cölln
  (1807) were pamphleteers on opposite sides of the quarrel over the gifted
  estates; the Materialien (1861) is an anonymous, openly polemical
  collection; Guradze (1898) a scholarly study; Seidel (2018) a modern
  biography; Paciorkowski (1776) a practitioner's handbook. An answer to a
  question says "Held alleged in 1801 that...", never "the literature
  says". The work's `work.yml` carries a short account of its author, its
  purpose and how far to trust it, in both languages.
- **The English is Claude's.** It is not checked whole. When a work comes
  in, a few pages are read against the original and the result is noted in
  its `notes.md`. Any passage an answer rests on is read against the
  original before it is quoted. The work's page says who made the English.

## 3. Where it lives

```
literature/<slug>/
  work.yml        bibliography, kind, language, page-mark form, visibility,
                  the account of the work (EN and DE), the card's published
                  line and brief, who made the English
  original.md     the editor's file, unchanged (git may change its line
  english.md      endings, nothing else)
  notes.md        how it came in, the alignment, the spot check of the English
dataset/literature/
  index.json      every work (bibliography, account, visible) and its
                  passages (key, part, page, line and length per language)
  <slug>/<key>.<lang>.txt   one passage in one language (la, de or en)
```

`pipeline/literature/build_literature.py` cuts each work into passages at its
printed page marks, pairs the original's page with the English's, and
reports any page found in one and not the other. What stands before the
first numbered page is the passage `front` (the two languages differ there:
Held has five unnumbered pages in one and seven in the other); an unnumbered
page later in the book is keyed by the page before it (`257-u1`). Where page
numbers begin again in each part (the Neue Feuerbrände) the key carries the
part (`3-133`). A notes section gathered at the end (the Materialien's
"Anmerkungen") is the passage `notes`. A work with no page marks is cut by chapter. The script checks that each file is put back
together exactly from its passages. Each passage file opens with comment lines naming the
work, the page and the citation form, like `dataset/text/`, so a search hit can
be cited from the file it was found in.

## 4. Seidel (2018): in the repository, not on the site

The book is under copyright, and its imprint forbids copying, translating or
electronic use without the author's consent. The repository is public. Claude
put three choices to the editor (a git-ignored folder, a separate private
repository, or the public repository with no page) and said that committing it
publishes it in the copyright sense, whatever the site shows. **The editor
chose the public repository with no page** (2026-10-19), because the book
matters for context. So:

- `work.yml` has `visible: false`. The site build skips such a work entirely:
  no page, no passage, no hit in the search index, no "In the literature"
  line on a person's page, nothing under `site/`.
- Its passages are written to `dataset/literature/` like the others, for
  questions.
- A later choice the editor may make: list it on the Literature page by its
  bibliographic details alone. **Made 2026-10-21, and more**: "For each
  literary source that you don't publish on the site, include an entry with
  a detailed summary of its contents." So every work with `visible: false`
  is listed, with a note that it is under copyright, and has a page that
  holds only a detailed summary of its contents, written by Claude from a
  reading of the whole work (`summary_en`, `summary_de` in its `work.yml`).
  None of its text is on the site: `pipeline/verify_site.py` looks for stretches of
  it in every built file. Its passages still stay out of the index's "In
  the literature" lists and the search.

## 5. On the site

- **"Literature" in the menu** (the editor, 2026-10-19), "Literatur" in
  German, after Sources. The page lists the visible works, each with its
  account. **The book's title is the heading** on the list and on the
  work's page, the citation ("Materialien (1861)") under it (the editor,
  2026-10-19); the browser tab keeps the short citation.
- **One page per work**: the account, who made the English, the contents,
  and the text page by page, each page headed by its printed number so it
  can be cited ("Materialien, p. 162"). **One text at a time, the English
  first, with a button for the original** (the editor, 2026-10-19: as a
  reader switches the views of a document; the two texts side by side
  were "not ideal").
- **Links into the edition**, built up in this order:
  1. the existing index of people, places and estates run over the passages;
     every hit read before it goes live (the index has matched wrongly
     before on a new kind of text: WORKING_NOTES, "Polish text and
     German-made patterns"). A person's or place's page then has a separate
     box, "In the literature", listing the passages that name them;
  2. links written by hand: a passage tied to a document or a holding, with
     a sentence saying why (`literature/links.yml`). The first: the black
     register's entry on Triebenfeld as the Feuerbrände printed it (part 2,
     pp. 83-84), Cölln's remark on it (part 3, pp. 133-134) and the reprint
     of 1861 (pp. 162-164), tied to the Prince's correspondence on his
     estates;
  3. the glossary may cite a passage as its `source:` (Guradze on peasant
     tenure, Paciorkowski on the boundary procedure).
- **The timeline**: perhaps later, selectively (the editor, 2026-10-19). Not
  in this plan.

## 6. Order of work

1. Bring all six works in; build the passages; report the alignment. *(done
   2026-10-19; what was found is in each work's `notes.md`)*
2. The site pages, tried first with the Materialien; then the other visible
   works. *(done and published 2026-10-19: section 7)*
3. The index of people and places over the passages, read hit by hit.
   *(done and published 2026-10-19: section 8)*
4. The hand-made links, beginning with the black register. *(the black
   register done and published 2026-10-19: section 9)*
5. Guradze's page numbers. *(done 2026-12-01: read against the
   Zeitschrift's print, both languages paged)*
6. Perhaps: the black register as a table (recipient, estates, district,
   value at the gift, later valuation, sale price), which bears directly on
   the question of inflated values.

**When a new work is added**, its links are proposed in the same sitting
(docs/CONNECTIONS.md, "The Connections step"): read the work's passages
against the edition's documents — chains first, figures as hooks — and put
each proposed link before the editor, its per-passage notes with it, flagged
as Claude's reading where an identification is Claude's. The sweep's method
and its measure of relevance are in CONNECTIONS.md; the first sweep is
section 32.

## 7. How the site pages are made (2026-10-19)

- `pipeline/literature/literature_site.py` (a step of pipeline/regenerate.py, after
  build_literature.py) reads `dataset/literature/` and writes
  `site/_data/literature.yml` (the list page) and one page per visible work
  in each language: `site/_literature/<slug>.md` (/literature/<slug>/) and
  `site/_literature_de/<slug>.md` (/de/literatur/<slug>/). All three are
  generated; never edit them by hand. A work with `visible: false` gets
  nothing under `site/`.
- The page: the work's facts and account (`work.yml`), a warning that the
  English is Claude's and the original decides, a list of pages to jump
  to, then every passage as a section with an anchor `#p-<key>` (for
  example `/literature/materialien1861/#p-162`). Each section holds both
  texts; the buttons above the first page ("English", and the original's
  language) show one of them, the English first, and the choice is kept
  between works (`site/assets/literature.js`, localStorage `tf-lit-view`).
  Without the script both stand one under the other. A passage that
  has no English (Paciorkowski p. 27) says so.
- Only the rendering is changed, never the words: footnote markers become
  links to their notes, headings sit two levels down, a "|" outside a table
  and a name printed as asterisks ("v. ****d") are escaped, and a line
  break inside a paragraph is kept. The script's docstring says why.
- `pipeline/verify_site.py` checks that each visible work has its two pages and that
  neither the slug nor the title of a hidden work appears anywhere in the
  built site. The timeline's citations "Seidel 2018, ch. ..." are allowed:
  they cite the book and give none of its text.

## 8. How the index is made (2026-10-19)

- `pipeline/literature/literature_index.py --check` (a step of
  pipeline/regenerate.py, after literature_site.py) runs the edition's own patterns
  for people and places (`pipeline/build/entities.py`) over the originals
  of the visible works. The English is not searched (the original decides,
  and every hit would count twice), and neither is Seidel.
- **Every hit was read before it was ruled** (Claude, 2026-10-19). The
  rulings are in `literature/index.yml`, one per name and spelling found:
  yes, no with the reason, or a default with the passages that take the
  other answer. The first run found 2,690 hits in 240 pairs; 2,508 stand.
  Most of the rejected ones are words ("Sommer" the season, "Gärtner" the
  cottager, "Kuh" the cow), other men of the same name (Danckelmann the
  Silesian minister, Raumer the historian, the regiments Grevenitz and
  Zastrow), or measures ("Berliner" and "Breslauer" bushels).
- The books print some names in forms the edition's patterns miss: the
  black register gives Trąbczyn as "Trombczyn" and "Trobozyn", Feuerbrände
  writes "Hohenloh". These are added for the literature only, under
  `patterns:` in the same file, and ruled like the others. Without them
  Trąbczyn had no hit at all.
- `--check` fails on a hit with no ruling (a new work, or Guradze's text
  corrected) and on a ruling that names a passage where its spelling is no
  longer found, so nothing unread reaches the site. `--sheet` writes every
  hit in context to `review/literature/mentions.md` for reading.
- Where a name in a book is Claude's identification and not the book's
  own statement, the comment at its ruling says so. The editor accepted
  the first five (2026-10-19): Grevenitz, Stössel, Nöldichen and
  Wartensleben on Claude's reading, Stenger once the evidence was written
  out (Karge and Unruhstadt are one town). The editor cannot check such a
  thing in the German: write out what the identification rests on (the
  book's words, the edition's document, the place) so they can judge it
  without reading either.
- **On the site**: a person's entry on /people/ and an estate's on /places/
  has a closed list, "In the literature: N passages", under its documents:
  each work's citation, then a link to every page that names them
  (`site/_includes/lit-mentions.html`, from
  `site/_data/literature_mentions.yml`). 35 people and 11 estates have one.
  Places that are not estates have no list (the Places page shows the
  estates only); their hits stay in `dataset/literature/mentions.json` for
  questions.

## 9. How the hand-made links are made (2026-10-19)

- `literature/links.yml`: each link names passages (`<work>/<key>`),
  documents (their uids) and a sentence in English and German saying why
  they belong together. The sentence is read on both sides, so it names the
  book, the document and what each says; every figure in it was read in
  both (Claude, 2026-10-19). Where they disagree it says so, and the
  difference is flagged in NEEDS_CONFIRMATION and recorded in the work's
  `notes.md` (the editor's rule of 2026-10-20: the documents first,
  `docs/HOUSE_STYLE.md`).
- `literature_site.py` checks every link (the passage exists, its work is
  shown, the document exists) and stops if one fails. Under each linked
  passage it puts a box, "In the edition", with the sentence and a link to
  each document ("Oe 1 Bü 9454, document 85 (4 December 1798)"); it writes
  `site/_data/literature_links.yml`, from which a document's page has an
  entry "In the literature" in the box "About this document" (since
  2026-12-01 its "Related documents" list, with the link's `beside:`
  sentence: docs/CONNECTIONS.md): the sentence
  and the pages by work, in the reader's language. `pipeline/verify_site.py` checks
  both sides of every link.
- **The first four links, the black register** (26 passages, 10
  documents):
  1. *The Prince's gift and the exchange for Krotoszyn*: the register's
     entries on the Prince (Materialien pp. 145-146, 159; Feuerbrände 2-69,
     2-80) and Cölln's correction (3-132), with the gift of 1796
     (I. HA Rep. 7 C Nr. 3570, document 1), the King's refusal of December
     1798 and the Prince's answers (Oe 1 Bü 9454, documents 85, 86, 87, 97,
     101). The register says the Prince himself put the yield at 50,000 a
     year; his letter to the King of December 1798 gives 41,500, the King's
     40,500.
  2. *Triebenfeld's own estates*: his entry (Materialien pp. 162-163;
     Feuerbrände 2-83, 2-84) and Cölln's remark (3-134), with his letters
     of 1799 to 1801 (documents 104, 108, 112). The same valuation (over
     700,000) and resale (750,000) in both; for his own sale to Prince
     George the register gives 400,000, his letter 280,000.
  3. *Krotoszyn*: the "black book" quoted in the Materialien (p. 163) on
     Triebenfeld's administration and Früson's lease at 30,100, with the
     letters that give the same rent (documents 85, 86, 101).
  4. *The other gifts*: the entries on Bischofswerder, Treskow, Zastrow,
     Rüchel and Dolffs, with Triebenfeld's letter of 13 March 1799
     (document 103), which sets the Prince's gift beside the same ones.
     The letter's general was read "Ruchts"; Claude took him for Rüchel,
     the editor agreed, and the scan reads "Ruchels" (2026-10-19; the
     transcription corrected by
     `units/oe1bu9454/intake/scripts/ruechel_103.py`).
- Next, when the editor wants them: Held's book on Krotoszyn (he was there
  in the 1790s) against the same letters, and the passages on the
  Olęders and the boundary procedure (Guradze, Paciorkowski) against the
  holdings they bear on.

## 10. The second set (Books_2, 2026-10-19)

The editor's rulings (2026-10-19):
- The PSB entry is dated 1982 ("1982 is fine to use").
- **Unless the editor says otherwise, every English in their files is a
  machine's.** So each was read against the original, and the English on
  the site is Claude's, written from the original (the PSB file's machine
  English was wrong in substance: `literature/pachonski1982/notes.md`).
- Dennerlein's forewords to her reissues of Breyer are left out.
- Of "Deutsche Gaue in Mittelpolen" only the chapters on Kalisz and Konin
  (V and VI) are brought in.
- Vol. 7 of the Złota księga begins with Krzysztof Prusimski on p. 187; the
  print's "wrzysztof" is kept as printed.
- **A work opens on the English** (section 5).
- **No German translation is made** of a work that lacks one: the site's
  German page of such a work has the original and the English, and that is
  an accepted gap.

How each came in is in its `notes.md`, with the command that made its
`original.md` where one did:
- The three Breyer articles are Dennerlein's digital reissues
  (UpstreamVistula.org, PDF). `pipeline/literature/upstream_pdf.py` makes
  `original.md` from the PDF's text layer (its docstring lists every
  rule: headings, spaced type, footnotes, tables, pages printed on their
  side). They are cited by the reissue's pages.
- Żychliński's two extracts are photographs. Vol. 7's had no text, and vol.
  13's text layer is unusable; both were rendered with PyMuPDF and read in
  session, and `original.md` was written by hand.
- The PSB entry is the Polish half of the editor's file, unchanged.

The index (section 8) was run over the six and every hit ruled: 3,200 hits
in the eleven visible works, 2,946 standing. Claude's identifications not yet
accepted are listed in `docs/NEEDS_CONFIRMATION.md` ("The literature").

**Eleven hand-made links** (section 9), every figure read in the book and
the document (`literature/links.yml`, after the comment "The books of the
second set"):
- Breyer (1938) on the lease of 1806 (APP 53/968/0/-/801, documents 2 and
  3) and on Weigel (Oe 1 Bü 9454, letters 220 and 284);
- Breyer (1935a) on Łazińsk Holland (Konin Gr.136, the inspection of 1754);
- Żychliński (1885) on the line from Krzysztof to the Starost (Konin Gr.145,
  Gr.118 document 23, Gr.136, 53/6/0/-/40);
- Żychliński (1891) on Michalina's marriage (five letters of Oe 1 Bü 9454),
  her mother's death (Nr. 1414, document 2) and Włodzimierz (the summons of
  1860, APP 53/968/0/-/783);
- Pachoński (1984) on the boundary commission (Konin Gr.145), the
  confiscation (Nr. 3570), Venice (Nr. 1414) and the restitution of 1807
  (the two AGAD holdings).

Each work's `notes.md` says which planned links were not written and why
(for one, the Łazińsk tables of 1868 do not name the estate's owner).

Found in the checking: **the dispatch from Venice of 14 December 1796
already speaks of the death of Prusimski's wife**, against Żychliński's
"2 September 1797". And the lease of 1806 differs from Breyer's account
in three points: the date, the dike clause, and pasture and wood.

## 11. Three more works (2026-10-20)

| Slug | Work | Language | Page marks | On the site |
|---|---|---|---|---|
| `pachonski1973` | Jan Pachoński, "Les Polonais dans la République de Venise (1794-1797)", in *Italia, Venezia e Polonia tra illuminismo e romanticismo*, Florence 1973, pp. 237-256 | French | `[p. N]` | yes |
| `maczak1968` | Antoni Mączak, "Export of Grain and the Problem of Distribution of National Income in the Years 1550-1650", *Acta Poloniae Historica* 18, 1968, pp. 75-98 | English | `[p. N]` | yes |
| `szwiec2009` | Piotr Szwiec, *Katalog architektury regionalnej dla obszaru „Puszczy Pyzdrskiej”*, Pyzdry and Poznań 2009 | Polish | `[p. N]` | yes |

- **Pachoński and Mączak were first built as holdings** (`units/`), by a
  desktop session that had not fetched the cloud's work and did not know the
  literature existed. The editor: "Literature definitely has its own page!
  Don't touch the Sources page, that's for primary-source material from
  archives." Both were moved here the same day; their texts and English were
  carried over unchanged in their words (each work's `notes.md`).
- **The list page, by author** (the editor, 2026-10-20): the works in the
  order of their authors' surnames (`author_sort`), each with the author
  (surname, first name), the title as printed and the English title in
  italics under it, where it was published, and its language. The "Author"
  line and the short citation are no longer shown in the list.
- **Pictures** (`figures` in `work.yml`): Pachoński's map (p. 246), Mączak's
  map (p. 81) and chart (p. 97), and Szwiec's 80 pages of photographs and maps,
  each above its page's text.
- **A work printed in English** (Mączak): no `english.md`, one text, no
  buttons.
- Szwiec's catalogue was made from its Word-printed PDF by
  `pipeline/literature/szwiec_pdf.py`; its English by
  `literature/szwiec2009/make_english.py`. Its captions name no village, so
  no photograph is tied to Trąbczyn, though Trąbczyn, Wrąbczynek,
  Wrąbczynkowskie Holendry and Orlina are among the villages it studied.
- The index: the new hits were read and ruled (`literature/index.yml`); the
  ruling "Venise: no", made for a title in the PSB, had to become a default
  with that one exception, or it would have dropped every Venice in
  Pachoński (1973).

## 12. Wąsicki (1953) (2026-10-21)

| Slug | Work | Language | Page marks | On the site |
|---|---|---|---|---|
| `wasicki1953` | Jan Wąsicki, "Kolonizacja niemiecka w okresie Prus Południowych 1793 – 1806", *Przegląd Zachodni* 1953, no. 9-10, pp. 137-179 | Polish | `[p. N]` | yes |

From the editor's scanned PDF; its OCR was not taken over, every page was
read from the images (`literature/wasicki1953/notes.md`). The Poznań
department's table of colonies (pp. 162-167, printed sideways), the plans and
the fold-out table of costs are shown as pictures. It names the Hohenlohe
estates of Zagórów and Trąbczyn and the colonies founded there in 1805 (pp.
174-176, from Breyer 1938): a hand-made link to APP 53/968/0/-/801, document
3 (the lease of 1806), is the obvious next one, once the figures are read on
both sides.

## 13. Chodyła (2015) (2026-10-21)

| Slug | Work | Language | Page marks | On the site |
|---|---|---|---|---|
| `chodyla2015` | Zbigniew Chodyła, *Zarys najstarszych dziejów osad olęderskich w Puszczy Pyzdrskiej 1746 – 1793*, Pyzdry 2015 | Polish | `[p. N]` | yes |

The editor gave a Word conversion of the book (".docx.md") and a machine
English. The book's own PDF, in their Books folder, was used instead for the
text: it has the printed pages, the notes at the foot of each page and the
25 illustrations. `pipeline/literature/chodyla_pdf.py` makes `original.md`
from its text layer, and the result was checked word by word against the
editor's file. The machine English was read and not used: the English is
Claude's, page by page (`literature/chodyla2015/notes.md`).

The book is about the edition's own ground: the founding of the Trąbczyńskie
Stare Olędry and the Luśnie Olędry by Paweł and Katarzyna Prusimski in 1746,
Łazy, the Trąbczyńskie Nowe Olędry, and 55 other Olęder settlements of the
Pyzdry Forest to 1793, from the court books the edition holds (Konin Gr.145,
Gr.136, Gr.153, Kalisz Gr.414, the summons of 1860). Five of its details
differ from the edition's documents (the owner in 1860, the date of the
sitting of 1782, the wood Lusina in 1754, the hearths of 1789, the date of
the register of 1797). The edition takes the documents (the editor's rule of
2026-10-21) and NEEDS_CONFIRMATION records each. Six hand-made links
(`chodyla2015-*`). Published 2026-10-21 at the editor's word, with Wąsicki
(section 12).

## 14. Boniecki (1900) (2026-10-21)

| Slug | Work | Language | Page marks | On the site |
|---|---|---|---|---|
| `boniecki1900` | Adam Boniecki, *Herbarz polski*, part I, vol. 2, Warsaw [1900], "Chełmscy h. Ostoja" (from p. 364), the branch that held Łukomia | Polish | none: cut at headings (`chapter`) | yes |

The editor gave a saved page of M. J. Minakowski's online edition of
Boniecki (article 2.976), "a source for the family tree of the Chełmski
family", and asked for only the part on Stanisław Chełmski, his brother
Heliodor, the transfers of Łukom, and Łukom, Bukowe, Łomów and Imielno
("Mielna" there). So the work is an excerpt, like Żychliński (1891):
`literature/boniecki1900/make_original.py` takes items 2.976.162-240 of the
running text, joins each paragraph's lines, marks what it leaves out "[…]"
and heads each part with the item numbers; the saved page is not kept (its
header carries the editor's login). The English is Claude's.

What the documents say first: the brothers of 1728 (APP 53/6/0/-/40), the
brothers of 1775 (Konin Gr.145) and the four estates of 1778 (Konin Gr.117)
agree with Boniecki; Heliodor's canonry and the year of Stanisław's title
differ, and the edition follows the documents (NEEDS_CONFIRMATION,
"Boniecki (1900)"). Four hand-made links (`boniecki1900-*`). Published
2026-10-21 at the editor's word.

## 15. Encyclopedia of Camps and Ghettos (2012), the Warthegau (2026-10-21)

| Slug | Work | Language | Page marks | On the site |
|---|---|---|---|---|
| `dean2012warthegau` | *The USHMM Encyclopedia of Camps and Ghettos, 1933-1945*, vol. II A, ed. Martin Dean and Mel Hecker, Indiana University Press 2012: the chapter "Warthegau Region", pp. 34-39, 48, 57-61, 63-64, 99-100, 120-121 | English | `[p. N]` | yes |

The editor gave the JSTOR download of the chapter and named the pages for
the twentieth-century part of the edition: the introduction and the entries
on Chocz, Grodziec, Kalisz, Konin, Rzgów and Zagórów (the hamlet ghettos of
Kreis Konin, 1940-1941). `pipeline/literature/warthegau_pdf.py` reads the
text layer (an accent font for the Polish letters, spaces of no width,
hyphens told apart by the space the layer keeps after a real one) and
checks every letter against the PDF. The book is CC BY-NC-ND 4.0: shown in
English as printed, no translation, pictures left out (their lenders'
credits), captions given. The PDF is not kept (its feet carry the
download's internet address). "Betchatów" is Bełchatów (editor). No links
yet; how much bears on the edition is the editor's to say. Published
2026-10-21 at the editor's word.

## 16. Frost (2007), the nobility of Poland–Lithuania (2026-10-21)

| Slug | Work | Language | Page marks | On the site |
|---|---|---|---|---|
| `frost2007` | Robert I. Frost, "The Nobility of Poland–Lithuania, 1569–1795", ch. 9 of H. M. Scott (ed.), *The European Nobilities in the Seventeenth and Eighteenth Centuries*, vol. II: Northern, Central and Eastern Europe, 2nd ed., Palgrave Macmillan 2007, pp. 266-310 | English | `[p. N]` | yes (given a page at the editor's word; what it displays is a later choice) |

The editor's PDF (a scan with no text layer) holds, beside the Frost
chapter, the volume's Guides to Further Reading (pp. 410-415, with the
Poland-Lithuania section pp. 411-415) and the opening page of the
Russian-nobility chapter (p. 311). Only Frost's article was transcribed, at
the editor's word ("only the article by Frost"); what was left out is
described in `literature/frost2007/notes.md`, and the guides are not to be
added (the editor: "Don't add the guides from the PDF", 2026-10-21). The
book is under copyright (its imprint forbids reproduction without written
permission; the chapters (c) their authors 1995, 2007): put in with
`visible: false` after section 4, then given a page at the editor's word
the same day ("Give it a page - I'll need to decide later what gets
displayed"); what the page displays is a later choice of theirs
(NEEDS_CONFIRMATION). Read spread by spread from page images at
200 dpi, doubtful spots at 300 dpi; not OCR. The chapter's notes are
endnotes, kept on their printed pages so a note can be cited (no `notes:`
in work.yml). The passage index reads it now that it has a page; its four
new pairs are ruled (the Radziwiłł magnates, Hieronim Florian's given
name and Augustus II are not the edition's; Repnin the Russian ambassador
is ruled to the letters' Prince Repnin, which the editor confirms
(2026-10-21)).

## 17. Pinkas Hakehillot (1976): Zagórów, Pyzdry, Konin (2026-10-21)

| Slug | Work | Language | Page marks | On the site |
|---|---|---|---|---|
| `dabrowska1976` | *Pinkas Hakehillot Polin*, vol. I (Yad Vashem, 1976), ed. Danuta Dąbrowska and Abraham Wein: the entries Zagórów (p. 103), Pyzdry (pp. 202-203) and Konin (pp. 235-238), in JewishGen's English translation by Morris Gradel | English (from Hebrew) | `[p. 103]`, `[p. 202-203]`, `[p. 235-238]` | summary only |

The editor gave the three JewishGen pages. JewishGen's notice forbids
copying without its permission; the editor ruled to keep the work as Seidel
(section 4): in the repository, the site showing only a detailed summary.
`literature/dabrowska1976/make_original.py` takes each entry from a saved
copy of its page (not kept), as given, every letter checked against the
page. The entries are the source the Encyclopedia of Camps and Ghettos
(2012, section 15) cites. Against the documents: the town status of
Zagórów, 1368 in the entry, 1407 in the edition's KDW doc. 14.

## 18. Janocki (1779): the Lochowski entry, a sub-item of Paciorkowski (2026-10-21)

| Slug | Work | Language | Page marks | On the site |
|---|---|---|---|---|
| `janocki1779` | Jan Daniel Janocki, *Ianociana, sive clarorum atque illustrium Poloniae auctorum Maecenatumque memoriae miscellae*, tomus II, pp. 159-160 (the entry "Stanislaus Lochowski", LXXVII), Warsaw and Leipzig 1779 | Latin | `[p. N]` | yes |

The editor asked for a literary source **attached to the
*Regula processus granicialis* (`paciorkowski1776`)** stating that
Paciorkowski plagiarised his whole book from an earlier one by Stanisław
Lochowski, and named the entry in the *Ianociana* at archive.org
(`ianocianasivecl00janogoog`); they then supplied the PDF
(`Downloads/ianocianasivecl00janogoog.pdf`: the title page and printed
pp. 159-160), from which the unit was built. The PDF is not kept in the
repository.

- **The first sub-item.** `parent: paciorkowski1776` in the work's `work.yml`
  makes it one. `build_literature.py` and `literature_site.py` carry
  `parent`, `note_en` and `note_de` into the site data; the Literature page
  renders the sub-item inside its parent's section (and nowhere as a
  top-level entry; the parent key is dropped when empty, because Liquid
  reads "" as true); the parent's page carries the note — Janocki's own
  words on the plagiarism — with a link to the sub-item's page; the
  sub-item's page links back ("Attached to").
- **The citation.** The parent's `cite` is now "Paciorkowski (1776) [= Lochowski
  1641]", so every place the edition cites the handbook names the original:
  the corpus passage headers, the work page's standfirst, the "In the
  literature" lists. The editor may reword the bracket; it was chosen
  without them.
- **What the entry says** (p. 160): Lochowski's *Processus iuris limitanei,
  Regni Poloniæ* (Cracow 1641) was twice printed again in Paciorkowski's own
  age, which "oppresso LOCHOWSKII auctoris veri nomine, temere atque
  insolenter opus sibi ipsi tribuit" — suppressed the true author's name and
  claimed the work for himself — under the *Regula processus granicialis*
  title, editions of 1749 (Częstochowa) and 1760 (Lublin). Against the 1776
  title page in the edition, which calls the book Paciorkowski's own
  ("Editio secunda ab ipso authore aucta"): the difference is recorded in the
  work's `notes.md` and both accounts name it.
- The entry runs to p. 161 (item V and two more notices of Lochowski's); the
  extract stops at p. 160, where item IV closes with Lochowski's
  subscription, so the supplied pages carry items I-IV whole. No new hits in
  the index (nothing in the entry matches the edition's people or places);
  `literature_index.py --check` passes unchanged.

## 19. Karwowski (1900) (2026-10-21)

| Slug | Work | Language | Page marks | On the site |
|---|---|---|---|---|
| `karwowski1900` | Stanisław Karwowski, "Klasztor pp. cystersek w Ołoboku", *Roczniki Towarzystwa Przyjaciół Nauk Poznańskiego*, T. XXVI, pp. 1-114 (Poznań 1900) | Polish | `[p. 87]` | excerpt: two paragraphs of p. 87 |

The first article of the volume, a history of the convent of the Cistercian
nuns at Ołobok from its foundation to the winding-up of the house. Read from
the WBC digitisation (id 118639, DjVu; the files not kept in the repository),
the text taken from the page image at 300 dpi, doubtful words at word-level
zooms, the scan's text layer used only as a check. Only the two paragraphs
of p. 87 the editor quoted are brought in, with their footnote 2 (the files
of the state archive at Poznań, the Ołobok convent's, bundle b, no. 7 — the
article's own notes expand the abbreviation); the rest of the page is left
out, marked "[…]", and the left-out paragraph that the passage's first words
refer back to is summarised in the work's `notes.md`. Out of copyright
(author d. 1917). The passage bears on the debts of Zagórów: its sale in
1812 to Ignacy Trzciński, the auction of 1827 to Karol Bogumił Weygel, and
the 40,000 złp. of the nuns lost with the interest owing from 1806.

## 20. Kucharski (2023) (2026-10-22)

| Slug | Work | Language | Page marks | On the site |
|---|---|---|---|---|
| `kucharski2023` | Robert Kucharski, "Sądownictwo szlacheckie od XV do XVIII wieku", *Consilium Iuridicum*, vol. 1, no. 3-4 (2022), pp. 226-253, DOI 10.52097/ci.5671 | Polish | `[p. N]` | yes |

The editor's word (2026-10-22): "I want to add a new literary source -
12+Robert+Kucharski.pdf in the Downloads folder", the article's page at
ojs.academicon.pl giving the facts (Consilium Iuridicum 1(3-4) 2022, published
10 October 2023; the journal's own citation is "Kucharski, R. (2023)", which
the slug follows). The whole article is brought in; the three pictures
(Ryc. 1-3) are not rendered, their captions and "Źródło:" lines stay, being
text. The article is CC BY 4.0, so it is shown whole.

The first work taken from the journal's own PDF (the others came from books,
scans or the editor's files): its text layer is clean, and
`pipeline/literature/kucharski_pdf.py` makes `original.md` from it and holds
every page's letters against the layer (`--check`); 45 notes at the foot of
their pages, numbered through the article, their raised marks checked against
the order 1 to 45. The author names in the notes are printed letterspaced
("K u c h a r s k i"); the spaces are taken out where the joined word is one
the article prints elsewhere within a line, so note 36's "M B o r u c k i"
keeps its spaces. The article sets its paragraphs flush, marking them only by
the short last line; the first paragraph after a heading, a caption or a list
carries the indent. A word divided over two pages is given whole on the first
(six of them). The English is Claude's, page by page; the article's own
English abstract and key words (pp. 252-253) stand as printed, being the
author's. The PDF is not kept in the repository; the journal's page holds the
open-access copy.

The index found five hits only, all already ruled (Józef Wybicki, quoted and
cited, and the Warsaw of two bibliographical references), and one false
friend: the municipal court "w Brześciu" of the Matuszewicz story (p. 246) is
Brześć on the Bug, not Brześć Kujawski - ruled out (NEEDS_CONFIRMATION).
No hand-made links yet: nothing in the article names the edition's people,
estates or holdings; what it gives the edition is the setting of the court
books it holds.

## 21. Mielewczyk (2017) (2026-10-22)

| Slug | Work | Language | Page marks | On the site |
|---|---|---|---|---|
| `mielewczyk2017` | Wojciech Mielewczyk, "Zmiany przestrzeni wsi w drugiej połowie XIX i na początku XX wieku na przykładzie wybranych map ze zbiorów Muzeum Narodowego Rolnictwa i Przemysłu Rolno-Spożywczego w Szreniawie", *Z Dziejów Kartografii*, tom XXI, 2017, pp. 41-57 (Zespół Historii Kartografii, IH PAN) | Polish | `[p. N]` | yes |

The editor's word (2026-10-22): "I want to add a new literary source to the
project - the PDF is located in the Downloads folder and is called
ZDK_21_041-057.pdf", with the bibliographic facts; asked, they ruled the
article **visible, the figures skipped, a link to the article provided
somewhere, and the whole article brought in**. The link is the open-access
copy at maphist.waw.pl (the `scan:` of `work.yml`, shown on the work's page,
as Kucharski's is). The article bears directly on the edition's ground:
**fig. 4 is a fragment of the map of the estates of Trąbczyn of 1861**
(1:15 000, AN 489/5) with the field of the enfranchised peasants marked, and
p. 48 names **Kolonia Łazińskie and Kolonia Huta** among the villages founded
on the parcelled lands of the Trąbczyn property - the edition's Staro- and
Nowo-Łazińska colonies, though the article does not say so (the editor's
ruling of 2026-10-14, APP 53/968/0/-/783). The rest is the setting of the
nineteenth-century documents (the enfranchisement and separation, the
Settlement Commission's parcellation, the melioration, the consolidation).

The second work taken from a journal's own PDF with a clean text layer:
`pipeline/literature/mielewczyk_pdf.py` makes `original.md` from it and holds
every page's letters against the layer (`--check`); all 17 pages match. The
layer's quirk is the **"fi" ligature** with a space after it ("Kartograﬁ i",
"graﬁ cznie", "ﬁ elds"): twelve joins, each listed by --report. The article's
19 notes stand at the foot of their pages; the fourteen figures (Ryc. 1-14)
are not rendered, their captions staying as text - on four pages (43, 45, 49,
51) a caption stands between two pieces of one paragraph, and a body line
never joins a paragraph of another kind. A paragraph ends even when its last
run is a note mark (p. 52, "347 tysięcy.[^16]"). The English is Claude's, page
by page; **the article's own English block of p. 57 (the title, the summary,
the key words) stands as printed**, being the author's; the `title_en` of
`work.yml` is the one given with the work by the editor. The fourteen map
titles of Źródła kartograficzne stand as printed with bracketed English
renderings. The copyright is the Institute's (2017) and no open licence is
stated; the editor ruled the article visible whole, and the Licences page was
not changed (it names open licences only). The index found 17 mentions, all
ruled (Trąbczyn pp. 45, 48, 56; Zagórów pp. 45, 46, 48; the commune of Rzgów
p. 48; the map titles' Kaliszskoj and Konińskim p. 56; the minister
Poniatowski refused, p. 52); the article's "Kolonia Łazińskie" is not matched
by the edition's patterns, which take only the Staro-/Nowo-Łazińska forms -
a pattern would have to say which colony (NEEDS_CONFIRMATION). No hand-made
links yet: the article says nothing of the estate's owners or dates that a
link's sentence could read.

## 22. The Minakowska pages (2026-10-22)

A saved page of M. J. Minakowska's Wielka genealogia Minakowskiej
(sejm-wielki.pl) becomes one excerpt work, one per person:

| Slug | Work | Language | Page marks | On the site |
|---|---|---|---|---|
| `minakowska2026prusimski` | M. J. Minakowska, Wielka genealogia Minakowskiej (Wielcy.pl), the page of Antoni Michał Kazimierz Ostroróg-Prusimski z Kolna h. Nałęcz (ID: 4.285.619), wydanie z 22.10.2026 | Polish | none: cut at headings | yes: the editor's sections only |
| `minakowska2026zielonacka` | M. J. Minakowska, Wielka genealogia Minakowskiej (Wielcy.pl), the page of Helena Zielonacka (ID: 2.976.216), wydanie z 22.10.2026 | English (the site's English user interface; the names and the source lines Polish) | none: cut at headings | yes: the editor's sections only |
| `minakowska2026miaczynski` | M. J. Minakowska, Wielka genealogia Minakowskiej (Wielcy.pl), the page of Stanisław Adam Miączyński (ID: 4.285.278), wydanie z 22.10.2026 | Polish | none: cut at headings | yes: the editor's sections only |
| `minakowska2026ottotrampczynski` | M. J. Minakowska, Wielka genealogia Minakowskiej (Wielcy.pl), the page of Wojciech Otto-Trąmpczyński (ID: sw.35437), wydanie z 22.10.2026 | Polish | none: cut at headings | yes: the editor's sections only |

The editor's word (2026-10-22), the standing rule for the pages of this
database that follow:

- **One work per person**, slug `minakowska2026<name>`, cited "Minakowska
  (2026, *name*)", the person ID and the page's own edition date (its
  "wydanie z …" line) in `published:`. The saved page is never kept in the
  repository: its header carries the editor's login and its footer the
  visitor's IP address. `make_original.py` in the work's folder makes the
  texts from it; the page is written in ISO-8859-2 unless it says otherwise.
- **`full.md` is the knowledgebase**: the whole page, its every section,
  in reading order - the biography, the parents, the ancestor tree, the
  marriages and the descendants, the mother's other marriages, Stryjowie
  lub wujowie oraz ciotki, i kuzynki, the nearest PSB persons, and Uwagi
  with the page's own sources. Tracked, searchable with the other works'
  passages in questions, **never shown on the site**.
- **`original.md` is what the work is**: only the sections the editor names
  for the person - here the biography, the parents, the ancestor tree, the
  marriage and the children and grandchildren - and those are shown on the
  site **in full detail**, not summarised. What the editor has not named
  stays out of `original.md`, so the build, the index and `pipeline/verify_site.py`
  need no change for it. The script's rules are its docstring; two headings
  are the script's, not the page's (# Przodkowie, # Wnuki).
- **The database's estimated dates are never taken into the edition's
  prose**: not the "?1710-" tokens, not the "prawdopodobnie" and
  "około" forms, whatever person they concern
  (docs/EDITORIAL_RULES.md). A date enters the edition's prose only where a
  source the edition can cite states it. Where the source writes "ca",
  the date keeps its "ca" and NEEDS_CONFIRMATION keeps it open to
  qualification from the documents.
- **The page's subject has a page of their own on the site**
  (`reference/genealogy.yml`, `pipeline/build/person_pages.py`, the layout
  `person`): who they are, their life dates, their family with the source
  of every fact, the documents that name them, the literature that names
  them. `Uwagi` reaches the site only as a sentence on that page saying
  what its sources are. A future page of the database adds one block to
  `reference/genealogy.yml` and makes its person's page the same way.
- **The documents first**, as everywhere: every fact of the page is read
  against the edition's documents before anything is built on it, the
  differences are recorded in the work's `notes.md` and flagged in
  NEEDS_CONFIRMATION, and the edition follows the documents.
- **The index is read and ruled** like any work's; a genealogy names
  relatives the edition has no entries for, so most surname-only rulings
  for such a work are "no, this is the father/the son", with the reason.

Additions the second page brought (2026-10-22), standing with the rule:

- **The work's language is the saved page's own.** The database renders its
  pages in the reader's language, so one saved page is Polish and the next
  English. A work whose page is English has `language: en` and no
  `english.md` - the page as saved is the one text, as Mączak (1968) is;
  the names, the offices and the source lines stay Polish whatever the
  interface. A future page takes whichever language its saved page carries.
- **The ID tells where the person's entry comes from.** The database's
  Boniecki-derived IDs are `2.976.*` (the article number of the online
  Boniecki): Helena Zielonacka's 2.976.216 is an entry of the article the
  edition holds as `boniecki1900`, and lies inside the item range that work
  brought in. Check such an ID against the edition's works before ruling
  what the page adds.
- **A standalone person page.** The page's subject may be in none of the
  edition's documents (Helena is the Chełmski wife, and the family is a
  family entry): her block in `reference/genealogy.yml` then carries
  `standalone: true` with its own heading and biography, her page has no
  list of documents, and the literature she belongs to is named by hand
  (`literature_passages:`), because the index matches only the edition's
  own persons. A source may name a work without a passage: it links the
  work's page.
- **The status line is chrome, the fact is recorded.** Each page's header
  carries a status line ("Najbliższa rodzina uczestnika Sejmu Wielkiego",
  "Not belonging to the Genealogy of descendants of the Great Sejm"): it is
  dropped with the rest of the chrome, and its statement goes into the
  work's `notes.md`, not into the site's text.

The first page (Antoni Prusimski, 2026-10-22): what it brought against the
documents is in its `notes.md`; the family, the Uwagi sentence and the 115
documents are on /people/prusimski/ (German /de/personen/prusimski/), linked
from his entry on the People page. The index: 31 hits, all ruled.

The second page (Helena Zielonacka, 2026-10-22, "related to Chełmski"): the
Chełmski line through the wife of the decree of 1728's Józef - the
marriage, the canon Heliodor and the Treasurer Stanisław of the decree of
1775, and Tomasz's line; the regest of 1727 (her dowry recorded on
Józef's estates, the Konin books) is in the knowledgebase. What it brought
against the documents is in its `notes.md`; her page is
/people/helena-zielonacka/ (/de/personen/helena-zielonacka/), a standalone
person with the literature named by hand. The index: 6 hits, all the
Chełmski family's, all ruled.

The third page (Stanisław Adam Miączyński, 2026-10-22): the edition's
`miaczynski` himself - the second husband of Michalina Prusimska, heir of
Trąbczyn and Wieniec by the legitymacja of 1838, with the marriage act of
17 August 1810 that the page cites (the edition's entries say "about 1814",
inferred from the letters of 1815: NEEDS_CONFIRMATION, nothing changed
yet). His page /people/miaczynski/ is the first whose genealogy block hangs
on an entry of the edition: the documents and the automatic literature box
beside the family. What the page brought against the documents and the
entries is in its `notes.md`; the index: 47 hits, all ruled - including the
four pairs the second page's session had left unruled (Bronisz, Chełmska,
Małachowski, Wieruszowa) - and the two duplicate `Miączyński:` keys of the
miaczynski section stood merged, whose shadowing had silenced the three
zychlinski exceptions since 2026-10-22.

The fourth page (Wojciech Otto-Trąmpczyński, 2026-10-22): the
sixteenth-century man of the edition's Trąmpczyński family - the
database's "sw." number, its first of the Teki Dworzaczka regest numbers,
and the regest of 1614 (his son's marriage portion, Pyzdry books) is the
page's one source. His page /people/wojciech-otto-trampczynski/ is the
second standalone, and its slug is deliberately not the family entry's:
**a standalone block's slug must not be an entry's slug** - a block keyed
`trampczynski` collided with the family entry's heading and bio in the
layout, and was renamed. What the work forced in the pipeline: the index
dedup dropped an extra pattern's hit whenever an edition pattern of the
same slug fullmatched the surface, whether or not it could fire - an
`only_in` person's literature hits could never be counted; it now asks
`applies()` first. The index: 9 hits, all ruled, `--check` clean.

## 23. Łukasiewicz (1997) (2026-10-22)

| Slug | Work | Language | Page marks | On the site |
|---|---|---|---|---|
| `lukasiewicz1997` | Dariusz Łukasiewicz, "Nowa analiza „Czarnego Rejestru". Studium źródłoznawcze", *Kwartalnik Historyczny* R. CIV (1997), nr 2, pp. 31-62 (Poznań; the RCIN digitisation) | Polish | `[p. N]` | yes |

The editor's word (2026-10-22): the article at the RCIN address, the PDF also
in Downloads (`WA303_4071_KH104-r1997-R104-nr2_Kwartalnik-Historyczny_03_Lukasiewicz.pdf`);
asked, they ruled **the whole article, visible, the appendix tables as HTML
tables**. It is the modern source study of the black register the edition
carries in print (the Materialien, pp. 140-171): Łukasiewicz found the
register's manuscript in the Secret State Archive (GStAPK, I HA Rep. 7c
Südpreußen Nr 14, Fasz. 23), read it against three other lists (the tax
returns of the Poznań department, AGAD GDS I Nr 651/652; the Polish list of
the Duchy of Warsaw, AGAD AZ 96) and Grünhagen's and Philippson's
compilations, and put the register's headline figures right: not 52
donataries and 20 million Thaler, but 48 donataries, 52 donations, 245
estates, a nominal value of 2 069 550 Thaler and a real value he sets at 4-7
million, nearer 4. The giveaway turned into a corrupt affair (Hoym's circle,
Triebenfeld's purchases and resales, the rescripts against selling to Poles);
the article names the edition's people (Massenbach, the Prince of Hohenlohe,
Triebenfeld, Rüchel, Zastrow, Keyserlingk, Lüttichau, Grevenitz's affair,
Wybicki's and General Niemojewski's confiscated estates) and its tables give
every donation's values and sale prices.

Read from the digitisation: every page rendered at 300 dpi and read in two
halves; the PDF's OCR text layer used as a scaffold only, corrected against
the images line by line (the layer's own errors: *l* for *i* and *ti* for *ci*
in the English summary, dropped words, the "fi" of names). The four appendix
pages (printed 55-61) are printed sideways and were read from the pages
rotated; the tables' column geometry was taken from the print's own vertical
rules (the six columns of Tabela 1, its number row 1-6 counting the names
column as 1). The print has **no serial numbers in Tabela 1's name column** -
the draft's first pass had added them and they were struck on the evidence of
the page. Table notes are `[^t1-n]` and `[^t4-n]` (the print numbers them
1-29 and 1-7 afresh); the print's slips are kept and listed in the work's
`notes.md` ("narząd" p. 36, "s. 12x" in n. 78, "St. Patem", "Eysenberg",
"Boumann", "Krockwitz" in Tabela 4, the dates "2 II 801", "10 VII 798",
"22 V 796", and the rest). The two notes the print splits across a page foot
(47, 115) keep their split, each part on its printed page. The journal's own
English summary (p. 62, transl. A. Rodzińska-Chojnowska) stands as printed,
with its French-stressed spellings ("estâtes", "interprétation", "crédits" -
verified on enlargements to be printed so). The English beside it is Claude's,
page for page; the bibliography notes keep their titles.

Where the article's figures differ from the edition's documents, the
documents stand (the standing rule): the register's own entry for Triebenfeld
(Materialien pp. 162-164) and the letters give his sale to Prince George at
400,000 and the resale at 750,000, where the article's telling gives 450,000
to the Prince and the resale "the same year"; the difference is his reading of
Dorow's printing of the memorial and is not silently mended anywhere.

The index: 292 hits in the work (181 of people, 111 of places), every one
read; the rulings in
`literature/index.yml` (the kings ruled yes; Massenbach yes on his own n. 24,
which gives the Prince's chief of staff of 1806; Niemojewski and Wybicki yes
on the confiscation list; the historian Adelheid Simsch refused to the
Princess; the donatary Grävenitz, councillor Schmaling and the Freiherr von
der Reck refused, each with its reason, the three open in NEEDS_CONFIRMATION,
"The literature"; the imprint towns Frankfurt a. M. and Heidelberg and the
titles carrying Berlin refused). Two hand-made links: the Triebenfeld story
and Tabela 4's row to the Prince's three letters (oe1bu9454-104, -108,
-112), and Tabela 1's Hohenlohe row to the five letters of the register's
Hohenlohe link; every figure in the sentences was read on both sides
(Łukasiewicz's this session, the letters' as ruled on 2026-10-19). Open: the
editor's look at the English; publication at the editor's word.

## 24. Kneifel (1964) (2026-10-22; published the same day at the editor's word; two pages added 2026-10-23)

| Slug | Work | Language | Page marks | On the site |
|---|---|---|---|---|
| `kneifel1964` | Eduard Kneifel, *Geschichte der Evangelisch-Augsburgischen Kirche in Polen*, Selbstverlag des Verfassers, Niedermarschacht über Winsen/Luhe 1964 | German | `[p. N]` | yes: the excerpt, 23 printed pages |

The editor's word: "Add this literary source to the project ... Use the two
.md files for the German and English transcriptions/translations. Be careful
not to go too deep into this text: don't call out new people/estates/etc.
unless it's something related to Trąbczyn/Zagórów areas. This is a large
text, so surely large parts of it will also not be relevant to the project.
Don't labour intensively over it." Asked, they ruled: the excerpt carries
the place-named pages **and** the two colonisation sections; the work is
shown on the site; only the excerpt scripts and the cut pages are committed.

- **The first work from the editor's Markdown files, not from a PDF or
  scans.** The two files in their Books folder — the German transcription
  with the printed page numbers ([7] to [319]) and GFM footnotes defined at
  the foot of their own pages, and an English translation that pairs it
  page for page — are read by `literature/kneifel1964/make_original.py`
  from J: and are **not kept in the repository**. The script's rules are its
  docstring; a page kept whole keeps its footnotes, a page kept in part
  keeps only the notes its kept text points to. The page marks are
  rewritten `[N]` → `[p. N]`; nothing else is changed, the print's slips
  stand.
- **The excerpt** (the `notes.md` lists every cut): pp. 39-42 (the rural
  colonisation; p. 41 the founding of Łazińsk by "Paul von Kolno-Prusinski,
  Grundherr von Trombczyn"); pp. 89-93 (the Prussian colonisation; p. 92
  "die Städte Konin, Zagórów und Koło"); pp. 45, 94, 102, 112, 123, 165,
  166, 179, 226, 235, 236, 256 (the schools, the Grodziec contract, the
  parishes and the diocese list, the Zagórów church and its pastors, the
  Łazińsk brethren's circles, the statistics of 1938). The scan of the whole
  book found the relevant material scattered in a general church history;
  the false friend "Trombin bei Rypin" (p. 101) is ruled out.
- **Two pages added 2026-10-23** (the editor's test for what belongs: "look
  at the proposed events and ask 'is this applicable to the same people in
  the Zagórów parish?'"): **p. 180**, the parsonage's foundation stone of
  16 October 1913, the church's building line of p. 166 continued (kept to
  the building-dates run, the confirmands' home in Sompolno and the Koło
  parsonage riding along); **p. 257**, the close of the 1938 statistics —
  the church-wide total "Seelenzahl im ganzen (einschließlich Zagórów):
  420 610", the figure the excerpted p. 256 explains the leaving-out of
  Zagórów from, and Doberstein's quoted reasoning that the ratio of the
  German- and Polish-language confirmands is the decisive measure. The
  whole book was proposed page by page and the rest declined by the same
  test: the neighbours' parishes' events (Marggraff's circuit of 1776,
  Sompolno's parish founding, the Konin founding obstructed from Żychlin,
  the interwar pastors of Grodziec, Babiak and Stawiszyn, the
  "Koniner Angelegenheit") touch places the edition knows but no person
  the Zagórów parish shares; Kegler's death in the rising of 1830/31
  (p. 115 against p. 168, the book contradicting itself) has no Zagórów
  counterpart to link to. The one false friend of the second scan:
  p. 250's "Rzgowskastraße" is a Łódź street, not Rzgów.
- **The sources changed shape on 2026-10-23** (the Books folder was
  reorganised): the German file moved to
  `Eduard Kneifel - [1964] Geschichte der Evangelisch-Augsburgischen
  Kirche in Polen\Eduard Kneifel - [1964] Geschichte ....md` (same text);
  the English pairing file is gone, and in its place stands the whole-book
  English translation made from the German that day, which carries the
  editor's ruling that country names are translated in the English
  (Poland, Prussia, Russia) while place names keep the print's forms.
  `make_original.py` reads the new paths; the excerpt's English is now
  cut from that file, and the two new pages' English came with it.
- **In copyright** (published 1964): put to the editor before anything was
  shown; they chose the visible excerpt. The Licences page was not changed.
- **Corrected against the print 2026-12-01** (`print_corrections.txt`; the work's
  notes): the forms `Trombezyn`, `Zagörow`, `Zagö-röw`, `Zagöröw`, `Lazinsk` and
  `Brzyczka` named below were the OCR's, not the print's, and are gone.
- The index: 140 hits at the first ruling, all read; new forms `Trombezyn`,
  `Zagörow`/`Zagö-röw` (a literature-only pattern beside the edition's own),
  `Lazinsk` (the editor's ruling of 2026-10-22) and `Prusinski`;
  `Brzyczka` refused; five old rulings sharpened with exceptions
  (Schröttersdorf, the Posen imprints, "Lissewo-Pyzdry", Dembina- and
  Koneck-Holland, Wielun by exception). The added pages brought one new
  form, `Zagöröw` (p. 257, the umlaut on both vowels), ruled in
  2026-10-23. One
  hand-made link, p. 41 against the summons of 1860 and the boundary decree
  of 1775; Kneifel names the husband alone, the documents the couple, and
  the edition follows the documents. The literature has 31 works, 29 on the
  site (two summary-only). Published the same day at the editor's word.

## 25. Werner (1904), the parish histories of the province of Posen (2026-10-23)

| Slug | Work | Language | Page marks | On the site |
|---|---|---|---|---|
| `werner1904` | Albert Werner, *Geschichte der evangelischen Parochien in der Provinz Posen*, überarbeitet von Johannes Steffani, herausgegeben von dem Königlichen Consistorium der Provinz Posen, Lissa: Friedrich Ebbecke 1904 | German | `[p. N]` | yes: the excerpt, entry 201 (pp. 422-424) whole |

The editor's word (2026-10-23): the page images of the WBC digitisation
(publication 34695, edition 51858) in Downloads
(`51858_Geschichte_der_evangelischen_Parochien_in_der_Prov`), "only entry 201
about Wreschen is relevant for the project, hence that's what's made
available here". The book is a numbered parish-by-parish history of the
evangelical parishes of the Prussian province of Posen, each entry with its
founding, its church buildings and its pastors. Out of copyright (1904);
shown whole as far as it is brought in.

- **The excerpt**: entry 201, the parish of Wreschen (Września), printed
  pp. 422-424, whole - the leave of Matthias Lodzia Poniński of 1758, the
  renewal by the Crown Treasurer Prince Adam Poniński and the privilege of
  1 May 1778 (the orangery house in the castle garden for a church, two
  buildings for parson and cantor, one Culm Hufe for the parsonage), the
  parish approved by the Consistory in Lissa in 1779, the loss in 1817 of
  "eine an deutschen Hauländereien reiche Gegend mit den Städten Peisern und
  Zagorowo" when those places came to Russia, the rebuilt church of 1822,
  the new church of 1895 and its building sums, the Filial Wilhelmsau of
  1892 (a Bethaus of the Royal Ansiedlungskommission), and the ten pastors
  of 1779-1904. The title page is the work's `front`.
- **What it bears on**: the German Hauländer country around Peisern (the
  edition's Pyzdry) and Zagorowo (Zagórów) - the edition holds the place
  `peyserschen-hauland` - which the parish served until 1817. No document,
  person or settlement of the edition is named; no hand-made links.
- **The first literature work read from page images by OCR alone** (no
  transcription, no text layer in the repository): the *lunaroute* document
  converter over the whole pages, the bands and the single lines, the passes
  checked against each other; Fraktur's long s (ſ→f/j) and kt→ft handled by
  rule, every reading a name or fact rests on that the passes did not settle
  on the editor's spot sheet (`scratch/werner1904_sheet.py`, 20 rows with
  crops from the page images, answers to
  `review/werner1904/query_answers.json`). The work's `notes.md` records
  what the passes agreed on and the two identifications from outside the
  page (Orangeriehaus, Hesekiel).
- The index: three hits stand (`Peisern`, `Zagorowo` - the print's German
  form - and `Rußland`); refused with reasons: the title page's and the
  heading's `Posen` (the province and the Diözese, not the town), `Liegnitz`
  and `Pommern` (pastors' birthplaces), and `Sokolnik` (a village of the
  Wreschen parish, not the edition's Amt Sokolnik by Wieruszów - open in
  NEEDS_CONFIRMATION). The literature has 32 works, 30 on the site (two
  summary-only). Committed, not published; the spot sheet open.

## 26. Słowiński (2023), finished, and Słowiński & Połom (2024), "Zerwane ogniwo" (2026-10-22)

| Slug | Work | Language | Page marks | On the site |
|---|---|---|---|---|
| `slowinski2023` | Mirosław Słowiński, *Przeżyć tę jedną zimę. Listy żołnierza Wehrmachtu odkryte w ścianie domu kantora*, Konin: Wydawnictwo Setidava / Miejska Biblioteka Publiczna im. Zofii Urbanowskiej w Koninie 2023, ISBN 978-83-67258-15-9 | Polish | `^<!-- s. N [PDF M] -->$` | summary only |
| `slowinskipolom2024` | a collective work edited by Mirosław Słowiński and Katarzyna Połom, *Zerwane ogniwo. Ewangelicy na ziemi zagórowskiej*, Zagórów: Urząd Miejski w Zagórowie 2024, ISBN 978-83-969906-0-0 | Polish | `^<!-- s. N [PDF M] -->$` | summary only |

The twin volumes of the editor's Zagórów history, brought in together on
2026-10-22 from the editor's own checked Markdown exports - Polish and
English page for page, made from the PDFs' text layers (the PDFs and the
.md files not kept in the repository; `docs/WORKING_NOTES.md`, "Two of
Słowiński's books checked against their PDFs", the letter check of that
session: every PDF page's letters held to the layer page by page, the
look-alike letters written as the book prints them). Both books are under
copyright (living authors; the 2024 volume published by the Municipal
Office in Zagórów, sold by the town's library): at the editor's word both
are kept like Seidel (2018) - in the repository for questions, the site
showing the detailed summary in both languages and none of the text,
`visible: false`, pipeline/verify_site.py checking that no stretch of their text
appears anywhere.

- **The 2023 volume** (`slowinski2023`) had been read in the earlier
  session of the day but its folder stood untracked until this one; it
  comes in now whole: the original.md, the English and the corpus passages.
  Its English is **the editor's own English .md** - the planned Claude
  translation (the 30 working files of `translation_chunks/` at the
  project root, left untracked) was not carried out, because the editor's
  files supply one; `slowinski_md.py` gained a `--english` flag for it,
  and the check holds the English's marks to the original.md's. Its year
  in the work file and the notes corrected to **2024 where the text spoke
  of the sister volume** (the 2024 title page says 2024).
- **The 2024 volume** (`slowinskipolom2024`): 336 printed pages read whole
  (Part I, the studies - Grzonkowski's parish history, Kowalski's
  Hauländer settlement of 1746-1806, Wunsz's interwar church, Połom on the
  kantors and cantorates, Kruczkowski on the Beutlers, Słowiński on the
  Mielke letters, Połom on Breede; Part II, the memoirs, Erich Kuhn's
  among them; Part III, the German-era testimonies - the *Der Heimatbote*
  note on Łazińsk, the parish history, the chronology table, the German
  place names, the 1928 cantors' council protocol, the 1945 list of the
  inhabitants of Michalinów Trąbczyński, Łazińsk and Huta Trąbczyńska, the
  forged Reichsstelle document; the appendix, the FRYDHOF file). The
  intake script is `pipeline/literature/slowinskipolom_md.py`, the twin of
  `slowinski_md.py` with one change: this book's export sets each picture
  plate's captions in a block of their own after the running text has
  flowed past the plate, the block opening with the plate's page mark
  again and closing with the mark of the page the text had reached - often
  a greater number, which the old rule (marks never run backwards) dropped.
  The script returns on any mark whose page was opened before and switches
  to that page's object; the pictures (119) are not rendered, their
  captions stay, being text. The check: **0 PDF pages differ** (the
  allowances - the clock-face O of the cover written OGNIWO, the tables of
  contents' twice-printed section titles, the word divisions over page
  ends and the spread captions - in the work's notes.md); the English's
  336 marks are the original.md's, in order.
- **What it bears on**: the founding of Łazińsk in 1718 a third witness
  (the 1942 article's date; the ruling still wanted); the founders of 1746
  in yet another form (Katarzyna née Rozdrażewska among them); the Mielke
  dates conflicting (all three in NEEDS_CONFIRMATION). The work is
  invisible, so the index rules nothing and no hand-made links are written
  (the Słowiński 2023 precedent); `literature/index.yml` and
  `literature/links.yml` untouched.
- The literature has 34 works, 30 on the site and four summary-only
  (Seidel 2018, Dąbrowska 1976, Słowiński 2023, Słowiński & Połom 2024).
  Committed, not published.


## 27. Kraus (2001), chapter III and Anlagen 8 and 10 (2026-10-23)

| Slug | Work | Language | Page marks | On the site |
|---|---|---|---|---|
| `ostensacken2001` | Gerlinde Kraus, *Christiane Fürstin von der Osten-Sacken: Eine frühkapitalistische Unternehmerin und ihre Erben während der Frühindustrialisierung im 18./19. Jahrhundert*, Stuttgart: Franz Steiner Verlag 2001 (Beiträge zur Unternehmensgeschichte, Bd. 10), ISBN 3-515-07721-9 | German | `^\[p\. (?P<page>[^\]]+)\]\s*$` | full text, at the editor's word |

Gerlinde Kraus's dissertation on Christiane Fürstin von der Osten-Sacken
(1747-1811), born Freiin von Dieskau, the heiress of the Hoym estates, mother
of Marianne Gräfin von Hoym, and her heirs. Brought in on 2026-10-23 from the
editor's own two-up page scans (35 TIFFs in `D:\Pictures\Scans\Christiane,
Fürstin von der Osten-Sacken (2001, Kraus)`; the raw scans and the JPG
conversions, the Tesseract outputs and the zoom crops stay out of the
repository, in the scans folder's `processed/` and the repo's `cache/`):

- **Chapter III whole** (printed pp. 33-42): the marriage of 1782 between
  Marianne Gräfin von Hoym and Friedrich Ludwig Fürst zu
  Hohenlohe-Ingelfingen, the prince's career, his failed undertakings, the
  purchase of the Rittergut Bytkow (1801) and its rescue by his
  mother-in-law, the divorce of 1799-1801, Marianne's second marriage to
  count Friedrich Ludwig von der Osten-Sacken, and the marriage contracts of
  1781 and 1787.
- **Anlage 8** (pp. 325-326), Marianne's letter of 12 October 1811, "Ein
  Wort des Vertrauens", and **Anlage 10** (pp. 327-328), the mother's
  codicil of 6 November 1807. The editor's word on the range between:
  **"Skip what's between"** - Anlage 9 (the obituary of 9 July 1811) and the
  first lines of Anlage 11 on p. 328 are not brought in, marked with `[.]`
  lines (the Kneifel convention). The title page and the publishing page
  gave the bibliographic record only ("Bibliography only").
- **The book is in copyright (2001; the imprint forbids reproduction and
  translation).** The standing rule puts such works on the site as a
  detailed summary only (section 4; Seidel 2018, Dabrowska 1976, the two
  Slowinski volumes). Put to the editor with the rule named, they ruled:
  **"Full text, at my word"** - `visible: true`, the third exception of its
  kind (the TwojaSłupca report, Werner's entry). Recorded in `work.yml` and
  the work's `notes.md`.

**The reading.** No transcription existed; every line was read from the page
images by two OCR engines checked against each other - Tesseract 5.5.3 with
the German traineddata (installed for the newspaper work; not on PATH, the
program at `C:\Program Files\Tesseract-OCR\tesseract.exe`, `deu` from the
session's tessdata folder) and the lunaroute converter - with Tesseract's TSV
output locating doubtful words, read at 3x-6x zoom crops. The lunaroute pass
proved the better reader of the superscript note markers (Tesseract renders
unresolved superscripts as `?`, `*`, `'`, `"` - its closing-quote misreadings
at "helfen." and "verstarb." are markers, not quotes) and of the French
letter in note 21. The readings settled at zoom and the print's own slips
(„Zransact" against its own "Transact"; "(1792-1822)" for Hardenberg;
"Vollblütigkeit"; the "60/m tausendstel" of the codicil; the note-37 anchor)
are written out in the work's `notes.md`. The chapter's notes 1-43 and the
Anlagen's own numbering (4-9) collide, so the footnote keys are page-scoped
(`[^p33-1]`, `[^p325-4]`), as in Kneifel (1964). Notes 21 and 41 are split by
the print over two pages' footnote areas; each is brought whole where its
marker stands. Notes 4 and 7 of the Anlagen print on pages of the excerpt but
their markers stand in text not brought in (Anlage 7's end on the unscanned
p. 324, Anlage 9's end); the definitions are kept verbatim and may not render
on the site (the text stays in the corpus passages either way).

**What it bears on**: p. 42 records that the prince, to come by "baare
Mittel", sold on again **"weit unter Wert"** the lordships "Betsche,
Zogorowo, Trobczyn, Botkowo und Winiec" - the book's spellings of the
edition's **Zagórów and Trąbczyn** among them, the sale the wlodzimierz-era
ownership line witnesses. A hand-made link ties that passage to the royal
consent of 28 January 1806 to the parcelling of "Zagurowo und Trompczyn"
(app539680801-2). Index ruled: the new spellings "Zogorowo" and "Trobczyn"
entered as literature-only patterns and ruled yes; "Betsche" already ruled;
Baildon, Cosmar, Glenk, Kircheisen, Emilie, the princes August, Adolph and
Alexander, Öhringen, Langenburg, Neuenstein, Kirchberg, Oppurg and
Schlawentzitz (Sławięcice) ruled yes; the medieval Albrecht and Eberhard of
Hohenlohe and the house of Bartenstein ruled no.

- The literature has 35 works, 31 with pages in both languages and four
  summary-only (Seidel 2018, Dabrowska 1976, Slowinski 2023, Slowinski &
  Polom 2024). Committed, not published; publish at the editor's word.

## 28. Kneifel (1937), the parish monographs of the Kalisch diocese (2026-10-23)

| Slug | Work | Language | Page marks | On the site |
|---|---|---|---|---|
| `kneifel1937` | Eduard Kneifel, *Die evangelisch-augsburgischen Gemeinden der Kalischer Diözese*, Verlag Günther Wolff, Plauen im Vogtland 1937 ("Forschungen zur Geschichte der evangelisch-augsburgischen Kirche in Polen, 1. Band"; printed by Papierodruk, Posen) | German | `[p. N]` | yes: the excerpt, 79 printed pages |

The forerunner of the sibling work (section 24): the same author nine years
before, writing the parish monographs of the Kalisch diocese one parish at a
time in a fixed scheme. Added on branch `kneifel1937` as a sitting of its own
(2026-10-23): the German `original.md` first, then the same day the English
`english.md`, `work.yml` and the site integration, all on the branch, to be
merged into main later.

- **The excerpt** (79 printed pages of the 274): the wrappers and title
  page, the diocese's introductory chapter (printed 7-16, with the school
  statistics and the succession of the superintendents), and the monographs
  of **Kalisch** (55-79, the diocese's mother parish), **Grodziec** (67-79,
  which administered Zagórów 1843-1856 and again 1878-1892), **Konin** with
  its filial **Maślaki** (163-182), and **Zagórów** (248-266) with the
  sub-entry on the **filial of Lissewo-Pyzdry** - the parish of the edition's
  ground, with the Łazińsk cantorate founded 1746 and the long quarrel with
  the cantorates that produced the filial. Ranges are cut at the editor's
  list of pages; the gaps carry the `[…]` convention and the two portrait
  plates (Herzberg, Modl) and the Kalisch church photograph are brought in as
  captions only, no images.
- **The reading.** Every page read twice and compared: Tesseract 5.5.3
  (`deu`, `--tessdata-dir cache/kneifel1937/tessdata`) against the PDF's own
  text layer, page by page as word multisets; weak pages (the letter-spaced
  STATISTIK headings, the tables, the Ortschaften lists) recovered by band
  OCR; pages 60-72 (Kalisch) taken from the editor's own transcription on J:,
  the one page of the book a .md already existed for. Doubtful names and
  figures went to zoom crops only when the two witnesses disagreed; what
  could not be settled went on a spot sheet (`review/kneifel1937/`). The
  printed↔PDF mapping drifts at the tipped-in matter (portrait plates
  unnumbered, the church photograph before the Grodziec chapter); the marks
  carry the printed page numbers read at the page feet, the unnumbered ones
  `[p. unnumbered]`. The footnote numbering restarts per parish entry and per
  sub-entry, so the keys are page-scoped (`[^p7-1]`, `[^p262-6]`), as in
  Kneifel (1964). The print's slips are kept as printed and listed in the
  work's `notes.md` (Pastor "von Modi" for von Modl, Spleszyński/Spleczyński
  alternating, the bare ")" after "beschlagnahmten", the damaged note markers
  read at the page feet).
- **The English** was made the same sitting, page by page from the German
  finals and held to them mark for mark: the same 79 marks, the same 81 note
  ids, the same seven elisions. The ruling of section 24 holds: place names
  keep the print's forms (Kalisch, Grodziec, Slesin, Peisern, Łazińsk), the
  German quoted matter stands in German with a bracketed English gloss where
  needful, the print's slips are mirrored, and the STATISTIK headings are
  translated.
- **What it bears on**: the founding of the Zagórów parish (the Łazińsk
  cantorate of 1746, the Trąbczyn villages), its church building of
  1877-1882, the filial of Lissewo-Pyzdry and its cantorates (Łazińsk
  20 Morgen, Ciemierów, Wrąbczynkowska Kolonia), Grodziec's administrations
  of Zagórów, and the diocesan frame the edition's congregations stood in.
  Index ruled: the new spellings of the sitting entered with their rulings -
  Adamierz, Ląd (the monastery), Skokum, Peiserner, Meseritzer, Zagóróws,
  Warschau6 yes; Alexandrien (Ptolemy of Alexandria), the Koninerstrasse,
  Wieruszew, Wrąbczyner Hauland and Wrąbczynkowska Kolonia (the colony by
  Wrąbczynek) no; Fischbach, Godlewski, Jankowski, Küster (the office) and
  Kunkel no, each not the edition's person; Zelmer yes - Heinrich Zelmer,
  elder of the Zagórów church council, presumably of the Trąbczyn family,
  Claude's presumption, recorded in NEEDS_CONFIRMATION.

- The literature has 36 works, 32 with pages in both languages and four
  summary-only (Seidel 2018, Dabrowska 1976, Slowinski 2023, Slowinski &
  Polom 2024). Committed on the branch, not published; publish at the
  editor's word.

## 29. Rostworowski (1918), the Dziennik of the Governing Commission (2026-10-26)

| Slug | Work | Language | Page marks | On the site |
|---|---|---|---|---|
| `rostworowski1918` | Michał Rostworowski (ed.), *Materyały do dziejów Komisyi Rządzącej z r. 1807*, T. 1, *Dziennik czynności Komisyi Rządzącej*, Kraków: nakładem Akademii Umiejętności 1918 | Polish | `[p. N]` | yes: the excerpt, four passages (9 printed pages) |

The editor's word (2026-10-26): the SBC digitisation (publication 94492,
edition 89178; the PDF in Downloads, not kept in the repository), "I only
want to add some passages that are relevant to Michalina
Prusimska/Dąmbska", with the four passages named by their PDF pages. Asked,
they ruled: **the whole sitting (Sesya) is brought in for clarity and
context**, and for p. 322, which has no session heading, **the whole
protocol that contains the passage** (Directorium Nr. 3).

- **The excerpt** (printed pp. 43-44, 54-55, 303-304, 321-323; PDF page =
  printed page + 22): sitting 51 of 13 February 1807 (the Dąmbska memorial
  referred to the Director of Justice for general rules on the
  confiscations), sitting 58 of 18 February (the opinion "a matter of a
  purely political character", the resolution to petition the Emperor and
  the order to the Administrative Chambers to watch the estates), sitting
  210, extraordinary, at Dresden, 21 July (the Emperor's Wybicki decree
  extended to Dąmbska, General Niemojewski and Wichrowski), and the
  Directorium Generalne's protocol Nr. 3 of 15 July 1807 (the numbered
  dispatches of the council left governing in Warsaw, in the first person of
  the Director of Police Łubieński), which reports her among the very many
  leaving for Dresden. The parts of the boundary pages outside the units
  carry "[…]" (the Kneifel convention); no footnote of the print is brought
  in, all three on the kept pages' feet belonging by their markers to text
  not brought in.
- **The reading.** Two witnesses held against each other (the PDF's own
  text layer, uneven - spaced small caps split into single letters, dotless
  ż, plain misreads - against a lunaroute OCR pass over each kept page at
  300 dpi); the settlements and the print's kept slips are listed in the
  work's `notes.md`, and the six doubtful spots went to the served spot
  sheet (`scratch/rostworowski1918_sheet.py`, the crops from the PDF's own
  word positions), which the editor answered the same day: **"300/m"** and
  **"anzeatycznym"** ruled against the transcript's first takes, X-żę,
  "Riviera Załuski", "ściągniąnym" and "Kaiena" confirmed, and the stray
  line of p. 321 left open ("I have no idea", NEEDS_CONFIRMATION). The
  images could not be read directly in the session (the harness returned
  them stripped), so the settlements rest on the two witnesses and sense
  alone - the standing zoom pass of Kraus (2001) was not possible. A word
  the print divides over a page turn is given whole on the first page (the
  Kucharski rule).
- **Kind `collection`**, like the Materialien: an edited primary record, a
  century after the manuscript - the test of section 2 (a record of the
  Duchy's government printed for its history, not a document *of* the
  estate's history) put to the editor with the plan and accepted. Out of
  copyright (the print of 1918; Rostworowski d. 1940).
- **The index**: 23 hits in the work, all ruled. New spellings:
  "Małachowskiego" (the President; p. 44 excepted to "no" - there it is the
  late Director of the Treasury, Jan Nepomucen, whose accounts the
  Commission closed on 12 February), "Niemojewskiego" and "Wichrowski" (the
  edition's precedent men of the decree), "Magnuski" refused (Piotr
  Magnuski, writer of acts at Kościan, not the Prince's creditor of 1805).
  A literature-only pattern gives the literature the print's modern
  genitives of Michalina's married surname ("Dambskiej", "Dąbskiej") and
  the print's own bracket "Dambski[ej]", which the edition's pattern (built
  on the documents' -kiey forms) misses; all ruled to her.
- **Three hand-made links** (`rostworowski1918-february`, `-decree`,
  `-dresden`): the February record against her file (her letter of 20 July
  saying she has already twice asked; the draft of 21 July), the decree of
  21 July against the register's resolution (AGAD 1/174/0/1/6) in wording
  near the print's ("z Prusińskich Dambskiey" against "z Prusimskich
  Dambskiej") and her letter of 23 July, and the protocol's Dresden report
  against her three letters written at Dresden of 20-23 July. Every date
  and figure read on both sides; the identification rests on the edition's
  own register, not on Claude's eye alone.
- The literature has 37 works, 33 with pages in both languages and four
  summary-only (Seidel 2018, Dabrowska 1976, Slowinski 2023, Slowinski &
  Polom 2024). **Published 2026-10-26** at the editor's word.

## 30. Muszyńska-Zygmańska (1947) (2026-10-31; published in full 2026-11-01)

| Slug | Work | Language | Page marks | On the site |
|---|---|---|---|---|
| `muszynska1947` | Janina Muszyńska-Zygmańska, *Wielkopolska w powstaniu kościuszkowskim*, Nakładem Głównego Komitetu Kościuszkowskiego w Krakowie, Poznań 1947 | Polish | `[7] <!-- p.7 -->` | yes, in full |

The editor supplied the Polish transcription and an AI-made English
translation, and asked for the book to be added after a bilingual QA pass. The
QA read all 411 body paragraphs and all 521 notes against the Polish and
recorded 87 findings (3 S1, 23 S2, 61 S3; 68 fixed, 15 source notes, 3 author
queries, 1 rejected). This is stronger than the literature's usual spot check:
`english.md` is the corrected text, not the first draft.

- **The text:** front matter, the five chapters (pp. 7–154) and the notes.
  The bibliography (pp. 178–181), index (pp. 182–188) and errata (p. 189) are
  apparatus and are not cut into passages, as Frost's endnotes are kept but his
  volume's apparatus is not. The notes are one passage (`## Przypisy` /
  `## Notes`); the transcription gives their pages 155–177 no page marks, so a
  note is cited by number. **150 passages:** the front, pp. 7–154, and the
  notes; every numbered page is present in both languages.
- **The English:** Claude's, corrected in the QA pass. The translation
  package's termbase and decisions govern (Greater Poland, voivodeship,
  district, Commission of Order, Regierung, Landrat); the English keeps the
  author's long sentences and her plain judgements.
- **Visibility:** published in full at the editor's word (2026-11-01):
  `visible: true`, the text on the site. The book is of 1947; the rights remain
  the editor's responsibility. The literature index found 269 hits of the
  edition's people and places; 243 stand after the false friends were ruled
  out, and 26 new pairs (68 hits) were ruled (the Silesian Danckelmann, the
  Prussian general Lichnowski, Jacek Małachowski, Colonel Pirch, Kamionna on
  the Bzura, the Silesian Oleśnica, the town Świecie, and the surnames
  Kaliszowski, Łukomski and Rogaliński). `--check` passes.
- **No hand-made links:** the book names none of the edition's people, estates
  or holdings; it is the setting of the South Prussian files, not a source
  about Trąbczyn.
- The literature now has 40 works, 34 with pages in both languages and six
  summary-only (Seidel 2018, Dabrowska 1976, Slowinski 2023, Slowinski & Polom
  2024, nmpol, slownik).

## 31. Dorow (1843), the memoir of Triebenfeld (2026-11-01)

| Slug | Work | Language | Page marks | On the site |
|---|---|---|---|---|
| `dorow1843` | Wilhelm Dorow, *Erlebtes aus den Jahren 1813-1820*, part II, Leipzig 1843 - the memoir of the war councillor von Triebenfeld ("Pohlen unter Friedrich II. und Friedrich Wilhelm II.", 1813), the volume's printed pp. 11-24 | German | `[p. N]` | yes |

The source the edition had been citing without holding: Łukasiewicz (1997)
and the Materialien (1861) both rest on Dorow's printing of Triebenfeld's
memoir, and the memoir is the longest thing Triebenfeld is known to have
written, and in his own words - the classifications and the giveaway of the
estates of South Prussia told by the official who did the work, in the third
person. The editor's PDF (the Staatsbibliothek zu Berlin's digitisation,
PPN 167107372X, Bibl. Varnhagen 936, Public Domain Mark, image-only) was
downloaded 2026-10-19 with the first literature set and left unprocessed; the
editor ruled (2026-11-01) that the memoir only is brought in, not the whole
part II.

- **The excerpt:** the memoir's title leaf ("Pohlen unter Friedrich II. und
  Friedrich Wilhelm II. vom Kriegsrath von T. / Siehe I. Theil Seite 19.")
  and its Goethe motto leaf - unnumbered, the volume counts them pp. 11-12,
  and the contents list the piece at p. 11 - as the work's front, then
  printed pp. 13-24, ending with Hardenberg's verdict of November 1816 on
  the whole ("ein glorreiches Beispiel von unsrer jezigen Verwaltung...").
  Reischach's piece begins at p. 25; the rest of the volume is not brought
  in. 13 passages.
- **Read by OCR** (the PDF has no text layer): Tesseract 5.5.3 with the
  `script/Fraktur` model from tessdata_best, fetched into
  `%LOCALAPPDATA%\Tesseract\tessdata` beside the deu and pol models already
  there (the install's own tessdata carries English only, and the German
  model of the newspaper work does not read Fraktur). Whole pages at
  300 dpi, doubtful lines re-read as 900 dpi bands in the Fraktur and deu
  models. The lunaroute converter was planned as the second engine (as for
  Kraus 2001) but could not be reached this session; the human witness in
  its place was the Materialien (1861), which reprints this memoir in
  extract (pp. 205-216) in the editor's own file - read line against line
  with `difflib` after the draft was composed. What that reading settled and
  what it exposed (the 1861 compiler's added motto, added pointers,
  omissions and slips) is in `literature/dorow1843/notes.md`.
- **The spot sheet** (`scratch/dorow1843_sheet.py`, answers to
  `review/dorow1843/query_answers.json`): the nine readings the passes and
  the reprint did not settle - the 9/5 Procent digit of p. 14 (the
  Materialien prints 5 with its own "(?—)" pointer), *gebauset/gehauset*
  (p. 15), *Offizcianten* against the print's own whole-word *Offizianten*
  of p. 17 and the reprint's *Officianten* (p. 15), *Würkungskreis* and
  *bewürken* against the reprint's *Wirkungs-* forms (p. 21), *kukken*
  (p. 23), *Michelis/Michaelis* (p. 22), and the title leaf's display word
  and cross-reference. **Answered the same day** (eight of nine rows; the
  editor's rulings worked into `original.md`, recorded in the work's
  `notes.md`): 5 Procent, *gehauset*, *Officianten*, *Würkungskreis*,
  *bewürken*, *kukken*, *Michelis* and *Pohlen* stand; the cross-reference
  row was not answered and stays open in NEEDS_CONFIRMATION. **Published
  2026-11-01** at the editor's word ("Publish"): pushed to main
  (21a7d01f7), the Build and deploy run 41286917735 succeeded, and
  /literature/dorow1843/ and /de/literatur/dorow1843/ answer.
- **The figures:** the memoir's own figures are Triebenfeld's (the 10 and
  the volunteered 24 per cent, the 27 millions of the title, Prince Karl
  George of Hessen's 230,000 purchase valued at 800,000, the 200,000 of
  Heymann Ephraim's loan with its 30,000 proxeneticum). The memoir does not
  print the story of Triebenfeld's own estate - Łukasiewicz's telling of
  Dorow's printing - and the register's entry and the letters (400,000 and
  750,000) stand against both (the standing rule). Łukasiewicz's "the
  buying of the head of the valuation commission cost him 35 000" is his
  figure, not the memoir's: the memoir makes the valuation itself cost the
  prince "etwa 3500 Thlr." (p. 22).
- **The index:** 60 hits of the edition's people and places (Hoym 23,
  Schulenburg 10, Berlin 6, Triebenfeld 4, Südpreußen 4), every spelling
  already ruled for the other works; `--check` passes with 0 unruled.
- **One hand-made link** (`dorow-memoir`): the memoir's two
  self-identifying passages (pp. 18-19) to the same three letters of the
  Prince that stand against Łukasiewicz's telling (oe1bu9454-104, -108,
  -112); the letters' figures in the sentence are those ruled on
  2026-10-19, the memoir's side names no figures. The attribution of the
  memoir is the volume's own and the Materialien's note 152 spells it out;
  nothing of it is Claude's guess, so NEEDS_CONFIRMATION is not touched.
- The literature now has 41 works, 35 with pages in both languages and six
  summary-only. **Published the same day** at the editor's word ("Publish").


## 32. The call-outs reworked: "Related", one note per passage, a gutter column with a toggle (2026-11-01; branch `related-callouts`, published at the editor's word)

The editor reported (2026-11-01) that the boxes under the literature's
passages repeated themselves and were not always about the page they stood
under. The finding: 18 of the 33 links named several passages of one work,
and `literature_site.py` stamped the identical box under each — the worst,
`register-other-gifts`, nine times in the Materialien and seven in the
Feuerbrände, with a sentence written for all of the gifts at once.

The rework, the editor's choices of that day (asked and answered):

- **"Related" / "Bezüge"** is the heading of the passage-side entry; the
  document-side box keeps "In the literature". (HOUSE_STYLE's rule stands:
  the site does not call itself "the edition".)
- **Per-passage notes inside one link** rather than links split by passage:
  a link keeps its cross-work span (the register's three printings stay one
  connection), and gains `about:` — one entry per passage, each with its own
  en and de and its own documents (a subset of the link's; left out, the
  link's documents stand). A link with several passages must carry an entry
  for every passage; a link with one passage needs none and may not carry
  one; every document of the link must belong to at least one passage.
  `literature_site.py` stops on any breach.
- **A gutter column**: from a 64rem viewport the entry stands in a
  right-hand column beside the passage, top-aligned with it; below that it
  folds under the passage text. A "Related" button beside the view buttons
  (alone for the English-only works) hides the column page-wide, the choice
  remembered like the view choice (`tf-lit-related`), default on; without
  JavaScript the column shows. Checked with the mobile crawler over all 42
  works in both languages at 320 to 1920 (504 checks, none overflowing; the
  toggle exercised on every page that carries it).
- **The entries pruned to their documents' reach**: the Treskow and
  Wendessen entries (Materialien pp. 152, 153, 171; Feuerbrände 2-74,
  2-90) left the link `register-other-gifts` — the letter of 13 March 1799
  does not touch them, and a call-out with nothing behind it is not
  relevant. Per-passage notes were written for all 18 links that had
  repeated themselves (72 passage entries now stand where 73 repeated
  placements stood), each read in the passage and in its documents.
- **One new link from the rework's reading** — `register-donations`: the
  donation dossier I. HA Rep. 7 C Nr. 3570 (Hoym's proposal of 14 July
  1796, the King's cabinet order of 23 July given at Pyrmont, the deeds of
  9 August 1796) set against the register's entries whose deeds and
  valuations it holds: Blücher's Duninow, Pontanus's Sieradz, Dolffs's
  Strzelec with the deed date the register prints, and Goldbeck's
  chancery. Where they disagree the notes say so (NEEDS_CONFIRMATION).
- **The first sweep of new links** — the works section 9 had queued:
  - `held-krotoszyn`: Held (1801) prints the papers of Früson's suit —
    Triebenfeld's administration of Krotoszyn until 1791 at some 17,000 to
    18,000 rt a year, Früson's nine-year lease at 30,100 from 1 July 1791,
    the composition that took it from him — against the letters' side
    (the King's Abstand of 26,000 rt for the Abtretung der Pacht of 1795,
    oe1bu9454-85; the rent of 30,100 in the Prince's answers and his second
    petition, -86, -101). Claude's reading, NEEDS_CONFIRMATION.
  - `guradze1898-emancipation`: Guradze dates the end of hereditary
    subjection in the Duchy of Warsaw to the constitution of 22 July 1807
    and the decree of 24 December 1807; the lease's paragraph 13 had freed
    its eighteen lessees of it two years before (app539680801-3).
  - `paciorkowski1776-boundary`: the 1768 constitution's approval rule and
    its rules on boundaries destroyed or privately erected, beside the
    Tribunal's approval of 23 January 1782, the demolition act of
    28 November 1782 and Chełmski's protest of 1778 (Konin Gr. 153, Konin
    Gr. 117). Claude's reading, NEEDS_CONFIRMATION.
- Next batches of the sweep (the editor to steer): Paciorkowski's remaining
  passages (the process's forms and definitions, 178 passages), the works
  of the edition's ground not yet linked (Werner, Mielewczyk, Muszyńska,
  Mączak, Frost), then the rest. The measure of relevance: a document that
  confirms, corrects, extends or dates what the passage says — in that
  order of value.
- Verified: build and `pipeline/verify_site.py` clean (302 link-pairs
  checked on both sides, 37 links, 40 documents). Published at the editor's word, 2026-11-01: the two commits cherry-picked onto main (the Pełzucki 1896 map work beneath the branch left unpublished, the editor's word), the Build and deploy run 41331884277 succeeded.


## 33. The cards shortened: `published_card` (2026-11-01)

The editor (2026-11-01): the cards on the Literature page are too lengthy,
especially "with the punishing details" - and the site is not called the
edition. Read across all 41 cards, the length sat almost entirely in the
published line, which reused the work page's full `published:` string and had
collected six kinds of matter that are not the original imprint: what the site
holds of the work ("chapters V and VI only", "the extract pp. 159-160"), the
reissues and digitisations the pagination is cited from (Dennerlein's
UpstreamVistula reissues, Minakowska's online Boniecki, the RCIN
digitisation), the year-inference notes ("not read off a title page"), the
licences and permissions, the production credits (ISBNs, printers, funders,
designers, photographers) and translated glosses.

**The standing rule**: a card gives the original imprint or
first-publication citation - who wrote and published the work, where and
when - and the brief says what the work is and what it gives the site.
Everything about how the site holds the work (excerpt spans, reissue
pagination, digitisations, year inferences, licences, ISBNs, printers,
funders, credits) lives on the work's own page, which keeps the full
`published:`. The same rule for the briefs: a brief does not say which part
of the work the site gives ("of which page 87 is given"); the work page's
account does that.

**How**: a new `published_card:` field in a work's `work.yml`, beside
`published:` (language-neutral: once the glosses are stripped the line is
bibliographic, so one string serves both languages). `literature_site.py`
carries it in `card_extra()`; the card include renders
`w.published_card | default: w.published`, for the top-level cards and the
sub-item (Janocki 1779). A work without the field is unchanged. The work
page's layout keeps the full `published:`; nothing is cut from the site.

**The 24 works given a `published_card`** (the card's line; the full line
stays on the work's page): boniecki1900, breyer1935gaue,
breyer1935mutterland, breyer1938, chodyla2015, dabrowska1976,
dean2012warthegau (prefixed "In: ", for the chapter stands inside the
Encyclopedia), guradze1898, janocki1779, kneifel1937, kneifel1964,
lukasiewicz1997, mielewczyk2017, the four minakowska2026 pages,
pachonski1982, rostworowski1918, slowinski2023, slowinskipolom2024,
szwiec2009, werner1904, zychlinski1885, zychlinski1891. The other 17 works'
published lines were already the bare imprint.

**Five briefs trimmed** of the clause naming what the site holds:
karwowski1900 ("of which page 87 is given"), werner1904 ("of which the entry
on Wreschen is given"), zychlinski1885 ("Two pages of"), zychlinski1891
("Seven pages of"), breyer1935gaue ("Two chapters of") - in both languages.

**The card titles left alone** (the editor to rule, not forced): several
titles carry excerpt detail (`dean2012warthegau`'s page list,
`zychlinski1885`/`1891`'s "str. ...", `janocki1779`'s "pp. 159-160",
`boniecki1900`'s "s. 364 i n."). The title is also the work page's heading
and names what the site holds; shortening them would need a ruling on each.

Future works: the field is written when the work comes in, and the rule is
in HOUSE_STYLE.md ("Concision").

**The titles, the editor's ruling the same day** ("I don't need to see page
numbers in the title cards"): a card's title is the work's own title, without
the page span of what the site holds. Six titles carried one
(`boniecki1900`, `dabrowska1976`, `dean2012warthegau`, `janocki1779`,
`zychlinski1885`, `zychlinski1891`) and four carried one in the English
title (`boniecki1900`, `janocki1779`, both Żychlińskis): each got
`title_card:` / `title_en_card:` beside its full `title:` / `title_en:`,
rendered by the same `| default:` fallback as the published line. The work
pages keep the full titles; the account there already says which part of the
work the site gives. The Minakowska titles' person IDs (4.285.619 and the
like) are the database's own identification of the page, not a page span,
and stay.

## 34. The Teki Dworzaczka (2026-11-12)

`tekidworzaczka`: Włodzimierz Dworzaczek's regests of the Greater Poland
court books (Biblioteka Kórnicka PAN, online), the ones that bear on the
Trąbczyn estate, brought in so that the person pages can cite them and the
bibliography is the work's own entry ("ensuring that any bibliography
mentions can be easily made since you'll preserve the sources", the editor).

- **One work for the whole files**, not one per regest: each regest is a
  passage, cut at a heading of the edition's own ("# Nr. 1420 (1642)"),
  the regest below it as supplied (breadcrumb, number line, text). Keys
  c01, c02, ... in the order they came in; **a new regest is appended**,
  never inserted, so the keys already cited do not move.
- Polish as supplied, Claude's English expanding the abbreviations, the
  readings that are Claude's in the work's `notes.md` ("s. o.", "wyd.",
  "pos. i t. w.", "Br.").
- Visible (four short abstracts); the rights and the imprint wait on the
  editor (NEEDS_CONFIRMATION).
- The first four: 1614 (Stanisław's marriage settlement, quoted on
  Minakowska's page), 1642 (the conveyance to Debrzyński), 1663 (Anna
  Bojanowska's dowry), 1692 (Teresa Prusimska's dowry). The person pages
  that cite them are in `reference/genealogy.yml`.

## 35. Mucha and Olczak (1976), Bukowe (2027-01-01)

`muchaolczak1976`: Maria Mucha and Jerzy Olczak, "Bukowe, gm. Zagórów, woj.
konińskie. Stanowisko I", *Informator Archeologiczny* 9 (Badania. Rok 1975),
1976, pp. 279-280 — a short report of the 1975 excavation of an early modern
glassworks of the second half of the 17th century at Bukowe, gmina Zagórów,
naming the seven glassmaking sites found in eastern Wielkopolska in 1974
(Bukowe, Huta, Huta Stara I and II, Królików, Łukom, Trąbczyńska Huta). The
editor's ruling of 2027-01-01: it is a work of the literature, not a
newspaper item (the article is about the history), shown whole. Original from
the AMU repository PDF (`scan:`); the repository record states CC BY-SA; the
cover and citation pages (PDF pp. 1-2) are not transcribed. The English is
Claude's, 2027-01-01, unchecked. Page marks `[p. 279]`, `[p. 280]`. No
hand-made link yet; the index takes Bukowe, Zagórów, Trąbczyńska Huta and
Łukom. See the work's `notes.md`.
