# Trąbczyn 1886 (Szreniawa museum, AN-489/5)

Brought in 2026-12-21 (register entry `trabczyn1886` in `reference/maps.yml`, docs/ADDING_A_MAP.md). The collective plan of the whole
Trąbczyn estate on one sheet, drawn in 1886 from Józef Kozłowski's plans of 1861 (the title block; the 1886 surveyor's signature
is not read). Scale "Podziałka miary Nowopolskiej 1:15,000". It is a different map from Pełzucki's plan of 1896 (AN-4456/1-5).
Tiles are in `triebenfeld-maps-2` (pushed 2026-12-21); the register entry is `in_project: false` until the editor's marks are in.

## The lettered areas Trąbczyn A to F (the editor, 2026-12-21)

The table at the top left of the sheet, "Wykaz powierzchni ogólnej" (read from the image 2026-12-21), gives each letter a folwark and its area
(morgs, prętów):

- A. Folwark Trąbczyn 841, 242
- B. Folwark Nowa wieś 386, 201
- C. Folwark Włodzimirów 284, 250
- D. Folwark Przybysław 210, 279
- E. Folwark Stanisławów 127, 6
- F. Folwark Szetlewek 407, 238
- Lasy w ogóle (the forests together) 2185, 264; "Folwarczego razem" 4444, 280; "Uwłaszczeni" (the enfranchised peasants' land) 3404, 189;
  "Dobra Trąbczyn" 7849, 169.

The map's land carries these letters as prefixes on its parcel numbers (A1, B3, ...). **The editor's ruling:** the areas Trąbczyn A to F were
created from the land of those folwarks in the dissolution that followed the peasant reform. **Standing rule for the gazetteer:** every
entry made for one of these areas states that it was created from land that belonged to the folwark before the reform, and names the
folwark (A = Trąbczyn, B = Nowa wieś, C = Włodzimirów, D = Przybysław, E = Stanisławów, F = Szetlewek), with this sheet as the source.

Gazetteer entries that exist and need rewriting after the editor's marks are in: `trabczyn-b`, `trabczyn-c`, `trabczyn-d`, `trabczyn-f`
(each says "likely created after the parcelling of Trąbczyn estate property in the late 19th century", which this sheet corrects), and `trabczyn-g`
(the sheet's table has no G). There is no entry yet for A or E. Not changed yet: the editor is labelling the sheet first.

## Readings left open

- "Cmentarz" and a second word above Szetlewek (about six letters, "ch…"; "choleryczny" is a guess only).
- "Posada borowego" south of Kol. Huta: the editor takes it as "borowego" with a slip scratched out; the sheet shows an extra z-shaped stroke.
  Its possible link to the gazetteer's `posada` (the Słownik entry "Trąbczyn", vol. XII pp. 448-449) is unconfirmed.
- The signature of the 1886 surveyor; the year 1886 and the scale are Claude's readings (the editor to confirm).
- Field names (Trzcianne, Przycierz, Zwierzyniec, Garbin and others): the gazetteer has entries for those the 1861 plan names. Garbin: the Słownik
  (vol. II, p. 484) has "Garbin, wś, pow. słupecki, gm. i par. Trąbczyn", read 2026-12-21.

## The editor's marks (imported 2026-12-21)

46 labels (the file `labels_trabczyn1886_20261221-1145.json`). Two were changed on import because their targets had been removed that day:
`-054` Zwierzyniec is a feature (folwark) of Trąbczyn, like the 1861 label, and `-050` "Okręg III Garbinek" is a new place `Garbinek Okręg`
(it had been linked to the removed Garbin entry). Left as the editor's new places for now: Osiny Okręg, Grabina Okręg, Studzienka Okręg,
Garbinek Okręg, and `Trąbczyn F` (see t1006). `in_project` is true since 2026-12-21 (published); the card needs its thumbnail (pipeline/build/make_thumbs.py) or the Maps page does not carry it.

**Later the same day (the editor):** the six Obręb and Okręg labels (and the four that were new places) are **features of Trąbczyn** (forest), the entries
`wlodzimirow-obreb` and `wielki-bor-obreb` are removed and the Trąbczyn page tells the precincts and districts in a paragraph; the 1861 and 1896 labels
that stood under those entries moved with them. `Okręg III Noga` and `Okreg I Wypalonki` are features too, and (the editor, same day) the entries `noga` and
`wypalanki` are removed as well: both names stay in the list of places as aliases of Trąbczyn ("Noga - see Trąbczyn"), the Noga labels of 1861 and 1896 are
forest features of Trąbczyn, and the Trąbczyn page carries the Słownik's Noga (1881) and the plan of 1896 for Wypalanki. The 1886
F is the existing `trabczyn-f` (the same area), now rewritten like B, C, D. **Georeference:** the editor's MapWarper map 116062 (their .kml in the
sheet's folder, 5 points, RMS 6.3 m) replaces the fit from the marks (about 284 m); all place marks are in georef.yml's `exclude_marks`.
Płociczne Moczydła (a field of the Messtischblatt 1940) has nothing to do with Trąbczyn and is not to be touched (the editor).

## Pastures and features (the editor, 2026-12-21)

Moczydło (or Moczyła), Trzcianne, Błota, Błonie, Stawki, Garbin and Zimne błotko are pastures named by a description of the land and get no
place entries; they stand as **features (type field, or water for Zimne błotko) of Trąbczyn**, and the Trąbczyn entry's text names them.
Przycierz and Zwierzyniec are folwark features of Trąbczyn. The entries `garbin`, `trzcianne`, `przycierz`, `zwierzyniec` were removed
(the Garbin forest plan of 1896 now hangs on Trąbczyn). The 1861 labels of those four stay, as features. Glosses come from Arct (1916,
on Wikisource): Błonie, Błoto/błota, Stawek, Zwierzyniec; Moczydło and Trzcianne are not in Arct (the glosses on the page are derived from
*moczyć* and *trzcina*).

**Przycierz** (searched 2026-12-21): not in SJP, not in any text of pl.wikisource (full-text search finds nothing, so not in Arct or Gloger there),
not in the searches of Linde and Karłowicz. Near words: Arct has *przycier*, a brewing vessel or the first mixing of flour with water for the
mash, and *przycierać*, to wear down by rubbing; neither is shown to be the source of the name, so the page says only that the meaning is not
known. Open: the editor has seen the word in other places in Poland.

