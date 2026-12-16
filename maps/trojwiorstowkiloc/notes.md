# Trójwiorstówki (LoC) (`trojwiorstowkiloc`)

Added 2026-12-15 at the editor's word, **not yet published** (`in_project: false`).

The Library of Congress's copy of the sheet **Râd XVII List D** of the Russian General
Staff's *Военно-топографическая карта Европейской России*, 1:126 000, lettered in
Russian: the same sheet as `trojwiorstowki1880` (the k.u.k. reprint, German lettering,
Mapster), a different print. LoC: G7010 s126 .R8, LCCN 2017588176, set "Russia 1:126 000;
Sheets 1001-1500", image 406, file `…-003-cs001342.jpg`. The west half of the sheet is
blank (the sheet ends at the Prussian border); the edition's ground is in the east half.

## Files

On J: in `Maps/Congress Poland (1815-1915)/Topographic map 1-126 000, Rad XVII List D
(Library of Congress)/`: the JPG (7844 x 6045, **the map of record**: its size equals
MapWarper 115671's), the `.kml`, and the key sheet `…-001-cs000007.tif` (7189 x 5648).
The TIF of the sheet itself (8132 x 6345) is a different size from MapWarper's and is
not used.

## State (2026-12-15)

- Tiles in the **second tile repository** (`tiles_repo: triebenfeld-maps-2`, 12 MB),
  published; georeferenced from the editor's 5 MapWarper points, order 1, RMS 117.5 m.
- Labelling page served (port 8780, `review/maps/trojwiorstowkiloc/`). The editor's
  arrangement is that of `mapadrogi1890`: they mark each name with the **Polish standard
  form** in the form field; Claude reads the Russian as written afterwards, from the crops,
  two independent readers each, settled by Claude, every crop opened afresh (CLAUDE.md,
  "NEVER MAKE ANYTHING UP"); `form`, `form_standard`, `form_map_conf`.
- **To do:** the editor's marks; the Russian forms; the printed date in the lower margin
  (not yet read; the catalogue's [1865?-1917?] is all there is, so the register has no
  year and the slug and short form are proposals); the key sheet as a "Texts on the sheet"
  section (`texts.yml`: transcription of the Russian read twice, English and German; the
  editor's word, 2026-12-15) and an abbreviations table from it; what the heading and the
  footer settle for `trojwiorstowki1880`'s open question (which Russian series, its date).
- Not used: the other LoC files in Downloads (`cs001339`-`cs001341`), not asked for.

## The editor's marks and rulings of 2026-12-16

- **Imported** from `labels_trojwiorstowkiloc_20261216-1022.json`: 55 labels (54 gazetteer places and one
  new place), the fit again (the 5 MapWarper points alone, RMS 117.5 m; the 30 marks of places with
  coordinates measured against it, RMS 266 m, none flagged). The forms are the editor's Polish standard
  forms; the Russian as written is still to be read by Claude (the `mapadrogi1890` arrangement).
- **Label 100, "Gaiowy[?]"**: the editor reads Г-а-і-о-в-ы and takes it for a forester's house (no manor
  house there). Claude's first reading "Лаговъ" was withdrawn. No place of that name is in the
  gazetteer, the register or the texts; *gajowy* is the Polish word for a forester (the summons of 1860:
  "dni gajowe", "gajowych"), so the label may be the common noun and not a name. On the German print
  (`trojwiorstowki1880`) the spot reads "J.H." (the editor; Claude saw it as J too), perhaps a misreading of
  F.H. (Forsthaus), or J.H. = Jägerhaus. Not yet made a place.
- **The German print copies the Russian sheet** (the editor's suspicion, shown by Claude): the Russian
  "Ф. Куровъ" is "Kuros" there, the final в read as s and the Ф. dropped.
- **Prefixes** (the sheet's key, read at full resolution: Ф. = Фольварокъ, Колон. = Колонія, Госп. д. =
  Господскій домъ, П. = Пасѣка, Кл. = Кладбище, Р. = рѣка): **Кол. = colony; Хол. = Cholendry = an
  Olęder settlement, not a colony** (the editor); **П. Копчикъ = an apiary** and so "Bn. H." of the German
  print (the editor: Bn. H. is the German rendering of П.); Richter's "Kar." = karczma, a tavern (the editor;
  the map's other Kar. label, Beźsług, is a tavern). **Ус.** (Imielanka, Dziadolina, Białobrzeg Młyn) is
  unread as to meaning: *osada* or *усадьба* fit all three; where the Russian has Ус. the German print has
  "G." (Imielno, Dziadolina). Open.
- **New label types** `colony` and `apiary` (marking tool, import, map pages: Colony / Kolonie, Apiary /
  Bienenstand). **Every label whose form begins Kol./Kolonia/Kolonja/Kolonie/Колон and that showed
  "village" now shows "colony"** (25 labels in six maps: ams1962, mapadrogi1890, richter1843, slupca1957,
  trojwiorstowki1880, trojwiorstowkiloc); Хол./Hol./Chol. labels are untouched. Kopczyk shows "apiary" on this
  map and the 1880 print, "tavern" on Richter 1843 (was "other" with the note "Forester's hut", which stays).
  The gazetteer's entry Kopczyk now reads "Apiary".

## Further rulings of 2026-12-16

- **Label 100 is a Jägerhaus** (the editor: the German print's "J.H." is Jägerhaus). New label type
  `foresters-house`, shown as "Jägerhaus" (English and German); label 100's form is the editor's Cyrillic
  reading Гаіовы, the Latin "Gaiowy[?]" kept as `form_standard`. The place has no name on any map seen
  (this sheet's Гаіовы is the common noun gajowy, forester; Richter 1843 and AMS 1962 show no name there;
  Reymann, Messtischblatt and the others not looked at). **No gazetteer entry yet**: proposed, awaiting the
  editor's yes (see the chat of 2026-12-16): heading "Forester's house southwest of Stanisławów", about
  0.8 km southwest of the folwark (52.1110 N, 17.9707 E, from this sheet's fit).
- **Types split and added**: `manor` (Manor house) separate from `folwark` (the button "Folwark or manor" is
  gone); `settlement` (Settlement, osada) separate from `hamlet`, and the gazetteer's kind "settlement" now
  fills it in. Relabelled: the four "Dwór" labels to manor (ams1962 035 and 105, messtischblatt1940 071,
  slupca1957 012); the five Hol. labels of Reymann 1834 and Perthées 1798 to Olęder settlement; the four
  Richter "Osada" labels (005, 008, 014, 050) and this sheet's three Ус. labels (034 Białobrzeg Młyn, which
  was "mill", 042 Imielanka, 060 Dziadolina) to settlement. **Dziadolina is a settlement** in the gazetteer.
  Left for the editor: pelzucki1901 006 "Тромбчинъ Г" (the Г. may be Господскій, a manor), kept as folwark.
- **"G." on the German print** (G. Jmelno, G. Dziadolina) stands where the Russian has Ус.; probably *Gehöft*
  (a farmstead), the translation of усадьба, as Bn. H. translates П.; "Guta" (the gazetteer's earlier
  guess) does not fit, since the Russian sheet writes Хута for a huta (label 078).
