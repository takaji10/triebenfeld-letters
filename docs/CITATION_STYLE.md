# Citation style: one style for the site and the book

**Status: the points of section 6 settled with the editor on 2026-12-20; one check against
a printed edition of the Manual still open.** The editor's decision: one citation
style across the site and the book (to be published in German and Polish, possibly in
English), and **the publisher has no guidelines of its own**, so this sheet is the
guideline. The style is **The Chicago Manual of Style, notes-and-bibliography form**: the
form German and Polish historical writing already takes (footnotes, a full reference at
the first citation and a short title after it), and the one that handles archival sources
best. It is adopted for its structure; where this sheet and a printed edition of the
Manual differ, this sheet wins, and the Manual settles anything this sheet does not say.

## 1. The three forms of a reference

| Form | Where it is used now | What it looks like |
|---|---|---|
| **Full note** (first citation) | the book's footnotes | everything the bibliography has, with the page or leaf cited, in note order |
| **Short note** (later citations) | the place pages' footnotes ("Relationes-oblatae," 1776, 692); the book's footnotes | author, short title, locator |
| **Bibliography entry** | `/sources/bibliography/` | author first, everything else, no locator |

The site's inline labels ("Kneifel (1964)", "Breyer (1935a)") are **reading aids on the
web, not citations**: they are the link text to a work's page and are not used in the
book. Do not rewrite them for the book's sake.

## 2. Terms by language

The content of a reference is the same in every language; the small words change with the
language of the text it stands in.

| | English | German | Polish |
|---|---|---|---|
| page, pages | p., pp. | S. | s. |
| leaf (folio) | fol., fols. | Bl. | k. |
| recto, verso | r, v (fol. 12v) | r, v (Bl. 12v) | r, v (k. 12v) |
| volume | vol. | Bd. | t. |
| number | no. | Nr. | nr |
| edited by | ed., eds. | hg. von, Hg. | red. |
| translated by | trans. | übers. von | przeł. |
| no place, no date | n.p., n.d. | o. O., o. J. | b.m., b.r. |
| fonds, signature | fonds, signature | Bestand, Signatur | zespół (zesp.), sygnatura (sygn.) |
| accessed | accessed | abgerufen am | dostęp |
| letter, document | letter, doc. | Brief, Dok. | list, dok. |

Dates in a note follow the language of the text: April 9, 1781; 9. April 1781;
9 kwietnia 1781. Quotation marks follow the language: "…", „…“, „…”.

## 3. Archival sources

**Order:** archive (its short form after the first mention), fonds or series where the
record gives one, signature as the archive writes it, the leaf, page, letter or document
cited, and, in the first note, the title of the unit as the archive's inventory has it
(roman, not in quotation marks, with a translation in square brackets the first time it
appears in a language other than the text's).

The short forms are those of `reference/repositories.yml` (APP, AGAD, APŁ, GStA PK, HZAN,
ADWł, BK PAN, B. Ossol.). **The archive's name is given in its own language, with a
translation in square brackets at the first mention** (the editor, 2026-12-20): *Archiwum
Państwowe w Poznaniu [State Archive in Poznań] (APP)*; *Geheimes Staatsarchiv Preußischer
Kulturbesitz [Secret State Archives, Prussian Cultural Heritage Foundation] (GStA PK)*. The
translations are the `name_en` and `name_de` of the repository record. After the first
mention the short form alone.

| | First note | Short note |
|---|---|---|
| English | Archiwum Państwowe w Poznaniu [State Archive in Poznań] (APP), Księgi sądu i urzędu grodzkiego w Koninie, 53/17/0/-/Konin Gr.145, *Relationes-oblatae [protocollon]* 1776, fol. 692. | APP, Konin Gr.145, fol. 692. |
| German | Archiwum Państwowe w Poznaniu (APP) [Staatsarchiv Posen], Księgi sądu i urzędu grodzkiego w Koninie, 53/17/0/-/Konin Gr.145, Bl. 692. | APP, Konin Gr.145, Bl. 692. |
| Polish | Archiwum Państwowe w Poznaniu (APP), zesp. Księgi sądu i urzędu grodzkiego w Koninie, sygn. 53/17/0/-/Konin Gr.145, k. 692. | APP, Konin Gr.145, k. 692. |

A letter or document of a file has no leaf cited: *Hohenlohe-Zentralarchiv Neuenstein
(HZAN), Oe 1 Bü 9454, letter 24* (Brief 24; list 24). A file that carries the repository
and fonds in its signature (*I. HA GR, Rep. 7 C, Nr. 421*, GStA PK) needs no separate
fonds. The date of the document cited goes after the locator when the reader needs it:
*… fol. 692 (April 9, 1781).*

**A copy** is cited with the date of its contents, which is what places the document
historically, and the copy's date in the same note (the editor, 2026-12-20, on Claude's
advice): *APP, 53/968/0/-/801, documents of 1805-1806, copies made about 1930.* The
bibliography entry says the same: the title, the date of the contents, then "Copies made
about 1930."

## 4. Printed and published works

Written as in the bibliography (`reference/bibliography.yml`); a note takes the same
information in note order, with the page cited.

- **Book.** *First note:* Eduard Kneifel, *Geschichte der Evangelisch-Augsburgischen
  Kirche in Polen* [History of the Evangelical-Augsburg Church in Poland]
  (Niedermarschacht: Selbstverlag des Verfassers, 1964), 41. *Short:* Kneifel,
  *Geschichte*, 41.
- **Article.** *First:* Dariusz Łukasiewicz, "Nowa analiza 'Czarnego Rejestru'"
  [A new analysis of the "Black Register"], *Kwartalnik Historyczny* 104, no. 2 (1997):
  45. *Short:* Łukasiewicz, "Nowa analiza," 45.
- **Chapter in a volume.** Author, "chapter," in *Title*, ed. Name (Place: Publisher,
  year), pages.
- **A source edition.** The volume and the number of the document, as the edition does:
  *KDW*, vol. 2, no. 1204 (full reference to the volume in the bibliography, the
  editor of the volume named there).
- **A dictionary whose entries are signed** (*Nazwy miejscowe Polski* gives the initials of each entry's author at its end): cited by the work, the volume and the page, as the place pages' notes do (*Nazwy miejscowe Polski*, 1:44); the entry's author is named only where the book quotes or discusses that author's reading. The volumes cited are listed in the bibliography with each volume's own imprint (`volumes:` in the record's `bib:` block; the title page's copyright holder stands as publisher where none other is named).
- **A dictionary or encyclopedia entry.** "Garbin," in *Słownik geograficzny Królestwa
  Polskiego*, vol. 2 (Warsaw, 1881), 484. Entries are listed in the bibliography
  under "Dictionary and encyclopedia entries".
- **Newspaper.** "Title" [translation], *Paper* (Place), date. The page is given where the record has it and
  left out where it has not: Chicago does not require the page of a newspaper article, which varies from
  edition to edition, and a clipping that carries no page number (the Kurjer Poznański of 1933) is cited by its
  date alone (the editor, 2026-10-22).
- **Web page, database.** Author, "title," site, date, address; accessed on a date
  where the page is undated. A page the site keeps as a copy is cited as the page
  with its capture date.
- **A map or plan.** Maker, title, date, holder, signature, address.
- **The editor's own surveys and databases.** *Lacko, Justin*, the title, the kind of
  record (survey, database), the date.

Titles of works in other languages stay in the original; the translation in square
brackets follows the first mention in a language and is not repeated in short notes.

## 5. How the site's data feeds the references

| Part of a reference | Where it is kept |
|---|---|
| archive, fonds, signature, inventory title, date | `units/<slug>/unit.yml` (`repository`, `fonds`, `ref`, `archive_title`, `date_span`) and `reference/repositories.yml` |
| a printed work's, a press item's or a web page's author, title, imprint, address | the `bib:` block of its record (`literature/<slug>/work.yml`, `newspapers/<slug>/item.yml`, `places/<place>/<slug>/source.yml`), written out by `pipeline/build/bibrender.py`; the fields are explained there |
| a dictionary or encyclopedia entry | the glossary entry's `source:` line, and `reference:` and `reference_works:` in `reference/bibliography.yml` |
| a map's maker, title, holder, signature | `reference/maps.yml` |
| the leaf, page or number cited | the footnote's `locator` (`reference/gazetteer/<slug>.yml`), the link to the page or document |

A source added to the site gets its record, and the record a `bib:` block (NEW_UNIT.md);
`pipeline/build/bibliography.py --check` stops the build when the block is missing. The
Polish and German forms of a note are made from the same record, with the terms of
section 2 (`bibrender.TERMS` holds them).

The notes of the place pages are made from the same data: the footnote's references (source
and locator) and the source's `short:` and `loc:` in `reference/gazetteer_sources.yml` give the short
note (`pipeline/gazetteer/short_note.py`), and the editor's own words stay where a footnote is
more than a citation. Every entry of the bibliography has the anchor `bib-<slug>`; a work's
page, the lists of works and the glossary lead to it.

## 6. Settled with the editor (2026-12-20)

1. **No "ibid." in the book.** A later note repeats the short form (author, short title,
   locator); this is what the current Manual prefers and it avoids the difference between
   *ibid.*, *ebd.* and *tamże*. The place pages' notes, which are the editor's gazetteer
   text kept as written, still say "Ibid"; they are not rewritten.
2. **The archive's name** in its own language, the translation in square brackets at the
   first mention (section 3).
3. **Recto and verso** as "fol. 12v", "Bl. 12v", "k. 12v".
4. **Copies:** the date of the contents, the copy's date in the same note (section 3).

## 7. Still open

The Polish and German abbreviations in section 2 are from the usual practice of
historical writing in those languages, not from a manual: check them against a printed
edition of the Manual, and against a Polish and a German historical journal's style
sheet, before the book relies on them.
