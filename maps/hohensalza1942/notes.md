# Hohensalza 1942 (`hohensalza1942`)

Brought in 2026-12-16 at the editor's word, **not yet published** (`in_project: false`). It replaces the
sheet *Karte des Deutschen Reiches 1:100 000, Großblatt 81* (`karte100k1944`), which the editor removed the same
day ("I have a better one"); the key `hohensalza1942` was the register's placeholder, which the gazetteer already
cited for the wartime names (Trąbczyn = Drommin, Zagórów = Hinterberg, Oleśnica = Erlenbruch).

**The map**: *Karte des Kreises Konin, Regierungsbezirk Hohensalza*, 1:100 000, "Herausgegeben 1942, Katasteramt
Konin" ("Vervielfältigung verboten"); Geheimes Staatsarchiv Preußischer Kulturbesitz, XI. HA, AKS, E, Nr. 51545
(*Konin: Landkreis, Katasteramt*, 1942), https://archive.spk-berlin.de/actaproweb/document/Vz_2e2f7c32-1ea6-4d2f-8fd1-a36c3a72af7e;
stamped "Berliner Hauptarchiv, Allgem. Ka. Nr. 12". The file: `J:/Documents/Archive/Genealogy/References/Secret State
Archives Prussian Cultural Heritage Foundation/XI_HA_AKS_E_Nr_51545_0001.jpg`, 8973 x 8377. North is up (the compass).
The district only, with the Gemeinde boundaries coloured (Stadt- und Großgemeindegrenzen, Kreisgrenzen,
Regierungsbezirksgrenzen: the sheet's Zeichenerklärung). **Its legend says how the names are printed: "Deutscher
Name der Stadt oder Großgemeinde" with the "Polnischer Name" in brackets beneath** (Briesen (BRZEZNO), Peisern
(PYZDRY), Hinterberg (ZAGÓROW), Drommin / (TRĄBCZYN)). The small villages stand in Polish.
Folded and stained (brown marks south-west of Konin); two punch holes at the left edge.

## State (2026-12-16)

- Tiles in the second tile repository (`tiles_repo: triebenfeld-maps-2`, 16 MB, quality 78).
- **No georeference**: not on MapWarper; the editor's marks (places with coordinates) will place it, as for
  `mapadrogi1890` (georef.yml has `gcps: []`).
- The labelling page is made (review/maps/hohensalza1942/). The names the gazetteer already records for this map
  are Drommin, Erlenbruch and Hinterberg; the editor labels the German names and, where useful, the Polish ones in
  brackets.
- **To do:** the editor's marks; the sheet's Zeichenerklärung and title block as "Texts on the sheet" (transcribed
  from the full image, read twice, English and German); the slug and the short form are the register's old placeholder.

## The editor's marks (2026-12-16, labels_hohensalza1942_20261216-1616.json)

- **Imported**: 58 labels (the first for this map): 56 places, one tavern-less cemetery symbol at Tarszewo (point only), and the forester's district office of Zdżary (`Oberförsterei Zdżary`, a new place, no gazetteer entry yet). The forms are the editor's (Polish forms for the villages, the German printed forms for the three wartime names: Hinterberg (Zagorow), Erlenbruch (Olesnica), Drommin (Trąbczyn)); the gazetteer's three items for this map now carry those forms.
- **Fit from the marks alone**: 30 marks of places with coordinates, order 1, RMS 300 m (the sheet is 1:100 000); the largest misfits are Małgorzatów (824 m), Imielno (658 m) and Wrąbczynkowskie Holendry (449 m): possibly marks on another place of the same name or a drawn offset, not corrected. Tiles and georef.json in `triebenfeld-maps-2`.

- **Zdzary and the dispersed Holendry (2026-12-16, the editor)**: Oberforsterei Zdzary is now a gazetteer place (`zdzary`, forester district office, position from this map, about 1.2 km west of Adamierz; the label is tied to it in `links.yml`). The mark for Wrabczynkowskie Holendry is left out of the fit (`exclude_marks`): a dispersed settlement has no centre, so the editor cannot pick one spot, and the 449 m misfit was that. Refit: 29 marks, RMS 291.75 m. The Tarszewo cemetery symbol has form "-" because only the symbol is printed; other maps letter it.

- **MapWarper georeference (2026-12-16, the editor)**: the map is now on MapWarper (number 115719, the .kml beside the JPG on J:). `georef.yml` takes its 7 points (fit RMS 91 m, order 1, inverse 10.8 px); the 29 marks are only measured against it (RMS 304 m) and no longer fit the map. Largest differences from the gazetteer coordinates: Lazinska Kolonja (lazinskie-oledry) 2.3 km, Tarszewo 1.1 km, Malgorzatow 0.77 km, Olchowo 0.74 km, Imielno 0.74 km; the dispersed Wrabczynkowskie Holendry (0.63 km) stays out of the marks (`exclude_marks`). Positions of the earlier note (fit from marks, RMS 292 m) are superseded.
