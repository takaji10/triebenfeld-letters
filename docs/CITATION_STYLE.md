# Citation style: one style for the site and the book

**Status: draft for the editor's check (2026-12-20).** The editor's decision: one citation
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
| in the same place, the same work | ibid. | ebd. | tamże |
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
ADWł, BK PAN, B. Ossol.). The archive's own name is given in the language of the text
where the record has one (`name_en`, `name_de`) and in Polish form for the Polish
archives.

| | First note | Short note |
|---|---|---|
| English | Archiwum Państwowe w Poznaniu (APP), Księgi sądu i urzędu grodzkiego w Koninie, 53/17/0/-/Konin Gr.145, *Relationes-oblatae [protocollon]* 1776, fol. 692. | APP, Konin Gr.145, fol. 692. |
| German | Archiwum Państwowe w Poznaniu (APP) [Staatsarchiv Posen], Księgi sądu i urzędu grodzkiego w Koninie, 53/17/0/-/Konin Gr.145, Bl. 692. | APP, Konin Gr.145, Bl. 692. |
| Polish | Archiwum Państwowe w Poznaniu (APP), zesp. Księgi sądu i urzędu grodzkiego w Koninie, sygn. 53/17/0/-/Konin Gr.145, k. 692. | APP, Konin Gr.145, k. 692. |

A letter or document of a file has no leaf cited: *Hohenlohe-Zentralarchiv Neuenstein
(HZAN), Oe 1 Bü 9454, letter 24* (Brief 24; list 24). A file that carries the repository
and fonds in its signature (*I. HA GR, Rep. 7 C, Nr. 421*, GStA PK) needs no separate
fonds. The date of the document cited goes after the locator when the reader needs it:
*… fol. 692 (April 9, 1781).*

A copy is cited as the copy, with the date of its contents: *APP, 53/968/0/-/801 (copies
made about 1930 of documents of 1805-1806)* (an open question for the editor, to-do
t1003).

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
- **A dictionary or encyclopedia entry.** "Garbin," in *Słownik geograficzny Królestwa
  Polskiego*, vol. 2 (Warsaw, 1881), 484. Entries are listed in the bibliography
  under "Dictionary and encyclopedia entries".
- **Newspaper.** "Title" [translation], *Paper* (Place), date, page. No page is
  given where the record has none.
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
| a printed work's author, title, imprint | `literature/<slug>/work.yml`, and the authored entry in `reference/bibliography.yml` |
| a map's maker, title, holder, signature | `reference/maps.yml` |
| the leaf, page or number cited | the footnote's `locator` (`reference/gazetteer/<slug>.yml`), the link to the page or document |

A source added to the site gets its record and its entry in the bibliography (NEW_UNIT.md);
`pipeline/build/bibliography.py --check` stops the build when an entry is missing. The
Polish and German forms of a note are made from the same record, with the terms of
section 2.

## 6. Open points for the editor

1. **"Ibid." or the short form again.** The Manual now prefers the short form to "ibid.";
   the place pages use "Ibid" for the immediately preceding note. Keep "ibid." (ebd.,
   tamże) for the immediately preceding note only, or repeat the short form?
2. **The archive's name in a German or English text.** Give it in the original Polish
   (as in the table above, with the translation in square brackets the first time) or
   in the language of the text (State Archive in Poznań, Staatsarchiv Posen)?
3. **Recto and verso.** Write "fol. 12v" (as the site's locators do) or "fol. 12 verso"
   in full?
4. **Copies.** The date of the contents, with the copy's date in a note (proposed) or
   the copy's date alone (to-do t1003).
5. **A check with a printed edition of the Manual** of the points above and of the
   Polish and German abbreviations, which this sheet gives from the usual practice of
   historical writing in those languages, not from a manual.
