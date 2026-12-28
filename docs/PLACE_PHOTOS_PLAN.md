# The editor's own photographs of places

Status: **built 2026-12-28; the editor's caption and placement corrections
worked in the same day.** The editor asked for the photographs in
`J:\Documents\Archive\Genealogy\References\Photos` to be added to the project,
excluding the subfolders `Fengler & Flatt`, `Photos` and
`Velyka Gluscha, Volhynia`. They are the editor's own pictures of the area
(mostly 7-8 April 2023 and 17 May 2025, with one of 24 April 2016), not the
archival prints of `docs/PHOTOGRAPHS_PLAN.md` and not the cemetery survey
photographs of `docs/CEMETERY_PHOTOS_PLAN.md`. The originals on J: are only
read; nothing there was moved, changed or deleted.

## 1. The source and the destinations

`reference/photos/photo_folders.yml` maps each folder to its destination:
a place's `Photographs` section (`place_photos/<slug>/photos.yml`, rendered by
`pipeline/places/place_pages.py` on the place's page) or a cemetery section
(`cemeteries/<slug>/photos.yml`, rendered by
`pipeline/cemeteries/cemetery_section.py`). A folder may send one photograph
elsewhere through its `photos:` map (`IMG_5576` of North of Wrąbczyn goes to
Kolonia Wrąbczyn). `extra_photos:` carries photographs from other folders or
paths: `IMG_5564` and the cleaned scan
`J:/Documents/Archive/Genealogy/Justin Book/Images/Heimatkarte Olchowo & Mały Las.jpg`
(the editor's cleaned version, replacing `IMG_5565`) stand on **both** Olchowo
and Mały Las (`ludwigslust`). The folder `_pending` is a holding group for
photographs kept for the later academic texts; its copies are made and shown
in the tool, but no site page renders it.

Excluded folders: `Fengler & Flatt`, `Photos` (the Lightroom catalogue and
previews) and `Velyka Gluscha, Volhynia`. `IMG_5564.CR2` and `IMG_5565.CR2`
are excluded from the Zagórów folder (moved as above).

There are 230 distinct shots in the 21 included folders (the cleaned map
taking the place of IMG_5565); the photograph tool holds 232 entries because
the map and the names list stand on two place pages each. A folder holding
both a `.CR2` and a `.JPG` of one shot (the 2025 trip) is one shot; the
camera's full-size JPEG is used as the source, otherwise the CR2's embedded
JPEG. `reference/photos/curation.yml` gives the first-pass status and captions
plus the `extra_photos` entries; after the first run, the editor's status,
rotation and captions in the `photos.yml` files are kept on every rerun.

**Cemetery entries added 2026-12-28.** At the editor's word Olchowo and
Koszelewska Łąka have cemetery sections of their own
(`cemeteries/olchowo`, `cemeteries/koszelewska-laka`, order 11 and 12), their
photographs moved from `place_photos/` and `triebenfeld-photos/places/` into
the cemetery paths, with redirect stubs and the empty `headstones.yml` waiting
for the editor's names (added with the tool's "Add a new person entry", kept
in `links.yml` `added:`). The editor still has to review these two cemetery
folders; nothing was changed in their photographs beyond moving them.

## 2. How the photographs are prepared

`pipeline/photos/prepare_photos.py` does the work, following the Photographs
section's treatment (`pipeline/photographs/prepare.py`):

1. **Read** the camera JPEG when present, else the CR2 embedded JPEG, else the
   phone JPEG. EXIF orientation is applied for camera and phone JPEGs. For the
   2023 CR2-only folders the CR2 IFD0 orientation tag is applied (those
   previews are stored sideways); the earlier cemetery archive keeps its own
   rule, its previews being upright as stored (WORKING_NOTES, "Cemetery
   photographs").
2. **Levels**: darkest and lightest half per cent to black and white, then a
   light sharpening. Colour is left alone; nothing is retouched, cropped or
   straightened. (The Lightroom XMP sidecars in some 2023 folders were not
   applied; the levels are the project's own.)
3. **Web copies**: `<id>.jpg` at 1600 px and `<id>-480.jpg` at 480 px on the
   long side, EXIF stripped, written to the sibling repository
   `triebenfeld-photos` under `places/<slug>/` (or `cemeteries/<slug>/` for a
   cemetery target).

## 3. Where the photographs are used (after the editor's pass, 2026-12-28)

| Folder on J: | Destination | Shots | Shown | Hidden | What it shows / notes |
|---|---|---:|---:|---:|---|
| `Barn in Łazińsk Pierwszy` | place `lazinsk-pierwszy` | 5 | 2 | 3 | bog iron barn (`_MG_7230`, `_MG_7233`); `_MG_7231`, `_MG_7232`, `_MG_7234` hidden |
| `Czarnybród` | place `czarnybrod` | 16 | 9 | 7 | bog iron houses and walls, also bog iron with brick; `IMG_5311` the editor's "Piece of a millstone" |
| `Ditch in forest along new Kalisz road` | `_pending` | 5 | 0 | 5 | drainage ditch, kept for the later texts |
| `Grodziec` | place `grodziec` | 12 | 8 | 4 | former Lutheran church; the information board `IMG_5285` is shown and its main details are on the place page; 4 hides |
| `Huta Łazińska` | place `huta-trabczynska` | 2 | 1 | 1 | bog iron house; `IMG_5541` hidden |
| `Kopoino` | place `kopojno` | 5 | 4 | 1 | the former manor house (ed. 2026-12-28); `IMG_5417` hidden |
| `Koszelewska Łąka` | cemetery `koszelewska-laka` | 17 | 8 | 9 | cemetery entry; linked: Pauline Schulz (`_MG_7171`, `_MG_7172`), August Filbrich (`_MG_7173`); `_MG_7172` straightened 4.5° clockwise (ed. 2026-12-28); 5 views; 9 hidden |
| `Koszuty Windmills` | `_pending` | 4 | 0 | 4 | wooden windmill and stone relief; no Koszuty place page yet |
| `Ląd` | place `lad` | 5 | 5 | 0 | abbey church interior, vault, epitaph, monument, organ |
| `North of Wrąbczyn` | place `wrabczyn` (2), place `kolonia-wrabczyn` (1) | 3 | 2 | 1 | `IMG_5574` shown at Wrąbczyn, `IMG_5575` hidden; `IMG_5576` on Kolonia Wrąbczyn (ed. 2026-12-28) |
| `Olchowo cemetery` | cemetery `olchowo` | 66 | 28 | 38 | cemetery entry; 9 added headstones (Henke, August and Adolf; Nowak; Segert, Wilhelm; Drewlo, Hugo Otto; Rentz, Friedrich Wilhelm; Krüger, Albert; Wolter, Paul Johann and Wilhelm), 11 linked photographs, 17 views, 38 hidden |
| `extra: Heimatkarte & list (on Olchowo)` | place `olchowo` | 2 | 2 | 0 | `IMG_5564` names list and the cleaned map scan |
| `extra: Heimatkarte & list (on Mały Las)` | place `ludwigslust` | 2 | 2 | 0 | the same two photographs on the Mały Las page |
| `Pyzdry` | place `pyzdry` | 5 | 4 | 1 | brick tower windmill; `IMG_5392` hidden; `IMG_5395` painted street wall shown (ed. 2026-12-28), described in its caption |
| `Road to Łukom from Studzianka` | place `studzianka` | 4 | 2 | 2 | forest road; `IMG_5388`, `IMG_5389` hidden |
| `Stawiszyn` | place `stawiszyn` | 5 | 3 | 2 | former Lutheran church; `IMG_5259`, `IMG_5262` hidden |
| `Trąbczyn` | place `trabczyn` | 7 | 6 | 1 | church exterior, interior and 2015 memorial stone; the 2015 plaque (`PXL_20230408_091436573`) and two history boards (`...091803132`, `...091809250`) shown, with Polish text and English translation in the place page's Inscriptions section (tabs; ed. 2026-12-28); `IMG_5427` hidden (ed. 2026-12-28) |
| `Trąbczyn corner mounds near Studzianka` | place `studzianka` | 25 | 11 | 14 | boundary photographs; captions now name the border wall and corner-mound spots |
| `Trąbczyn corner mounds near Włodzimirów` | place `wlodzimirow` | 5 | 3 | 2 | corner-mound views, soil with glass slag; `_MG_7188`, `_MG_7189` hidden |
| `Wrąbczynkowskie Holendry` | cemetery `wrabczynkowskie-holendry` | 1 | 1 | 0 | `IMG_4033.JPG`: Rudolf Celmer's headstone, headstone row 5 (`I3246`) |
| `Zagórów` | place `zagorowo` | 20 | 10 | 10 | Lutheran church exterior and interior, the 1892 Erdmann tablet, the 1992 and 2019 plaques (transcribed in their captions); 8 duplicates and 2 duplicate interiors hidden; `IMG_5564`/`IMG_5565` removed to Olchowo and Mały Las |
| `Łazińsk Pierwszy` | place `lazinsk-pierwszy` | 8 | 7 | 1 | sandy ploughed fields, barns, free-range chickens by the roadside (`IMG_5562`); `IMG_5558` hidden |
| `Łazińsk Pierwszy cemetery` | cemetery `lazinsk-pierwszy` | 8 | 8 | 0 | 2025 views: gravestones, memorial stones, road and field |
| **Total** | | **230 distinct** | **126 entries (124 distinct)** | **106** | 81 place entries + 45 cemetery entries shown |

## 4. Not shown now: tracking and the later texts

Every prepared photograph is in the tool whether shown or not; the `hidden`
status is reversible by the editor there. The 106 hidden shots:

- **`_pending` (9)**: `Ditch in forest along new Kalisz road` `_MG_7217`-`_MG_7221`
  (5); `Koszuty Windmills` `IMG_5620`-`IMG_5623` (4). To-do
  `t1021-place-photographs-tracking`.
- **Boundary (16)**: near Studzianka, 14 hidden of `_MG_7192`-`_MG_7216`
  (`_MG_7192`, `_MG_7195`, `_MG_7196`, `_MG_7198`, `_MG_7200`, `_MG_7201`,
  `_MG_7205`, `_MG_7206`, `_MG_7207`, `_MG_7208`, `_MG_7210`, `_MG_7211`,
  `_MG_7212`, `_MG_7213`; 11 shown); near Włodzimirów, `_MG_7188`, `_MG_7189`
  (3 shown). Kept for the boundary text/walk.
- **Other hidden (81)**: repeats, alternative shots, non-subject pictures and
  the editor's hides of 2026-12-28:
  `Barn in Łazińsk Pierwszy` `_MG_7231`, `_MG_7232`, `_MG_7234`;
  `Czarnybród` `IMG_5297`, `IMG_5300`, `IMG_5301`, `IMG_5304`, `IMG_5306`,
  `IMG_5308`, `IMG_5309`; `Grodziec` `IMG_5286`, `IMG_5287`, `IMG_5292`,
  `IMG_5295`; `Huta Łazińska` `IMG_5541`; `Kopojno` `IMG_5417` (cat);
  `Koszelewska Łąka` `_MG_7170`, `_MG_7174`, `_MG_7176`, `_MG_7177`,
  `_MG_7179`, `_MG_7181`, `_MG_7183`, `_MG_7184`, `_MG_7186`; `Łazińsk
  Pierwszy` `IMG_5558`; `Olchowo` `_MG_7235`, `_MG_7236`, `_MG_7240`,
  `_MG_7241`, `_MG_7242`, `_MG_7243`, `_MG_7244`, `_MG_7245`, `_MG_7246`,
  `_MG_7247`, `_MG_7249`, `_MG_7250`, `_MG_7251`,
  `_MG_7252`, `_MG_7254`, `_MG_7255`, `_MG_7256`, `_MG_7257`, `_MG_7263`,
  `_MG_7265`, `_MG_7266`, `_MG_7274`, `_MG_7278`, `_MG_7281`, `_MG_7282`,
  `_MG_7283`, `_MG_7284`, `_MG_7285`, `_MG_7286`, `_MG_7287`, `_MG_7290`,
  `_MG_7291`, `_MG_7292`, `_MG_7293`, `_MG_7294`, `_MG_7295`, `_MG_7298`,
  `_MG_7299`; `Pyzdry` `IMG_5392`; `Road to Łukom` `IMG_5388`, `IMG_5389`;
  `Stawiszyn` `IMG_5259`, `IMG_5262`; `Trąbczyn` `IMG_5427`; `Wrąbczyn`
  `IMG_5575`; `Zagórów` `IMG_5402`-`IMG_5405`, `IMG_5407`, `IMG_5408`,
  `IMG_5410`, `IMG_5411`, `IMG_5567`, `IMG_5568`.

## 5. The tool, the pages and the corrections of 2026-12-28

- `pipeline/cemeteries/link_tool.py` (port 4180) lists the cemeteries and the
  place groups together; the editor rotates, sets the status and writes the
  English and German captions. For a cemetery it links headstones and people;
  for a place group the right-hand pane is hidden. The left thumbnail column
  was given `min-width:0` and text wrapping so long ids (`PXL_...`) cannot
  widen its columns (the Trąbczyn thumbnails).
- The site renders a place group's `view` entries as a `Photographs` section
  (`/places/<slug>/#photos`), and a cemetery's as `#cemetery`. The photo tiles
  now size the image to the square (`object-fit:contain`).
- **Grodziec**: the place page is authored (`places/grodziec/place.yml`) with
  the main details of the information board on `IMG_5285`: the first Lutheran
  settlers invited by Józef Wężyk in the early 1770s; the parish established
  January 1797; the church of SS Peter and Paul completed 1803; the new church
  begun 9 August 1846 and completed September 1866; Karl Köhler of Kalisz and
  the 1883 organ by Schlag und Söhne of Świdnica; pastors Orive, Karl Eduard
  Erdmann, Rudolf Busse and Adolf Gustav Ulbrich; nearly 8,000 members in 1937;
  the Neo-Gothic church destroyed by fire in 2000; the cemetery on the dune
  and the 2020 tidying under "Pamiętamy o wielokulturowym Grodźcu". The church
  is captioned as former Lutheran throughout.
- The editor's English caption edits were carried into the German (Raseneisenerz
  for every bog iron building; the former Lutheran church at Stawiszyn and
  Zagórów; of the former manor house at Kopojno; highly sandy soil at Łazińsk
  Pierwszy and on `_MG_7204`; free-range chickens at `IMG_5562`; the former
  manor house; the Grodziec board; the Heimatkarte; the 1992, 1892 and 2019
  plaques transcribed in full in their captions).
- `IMG_5576` moved to the Kolonia Wrąbczyn place page; `IMG_5564` and the
  cleaned map scan placed on both Olchowo and Mały Las (`ludwigslust`).
- **Rights cleared 2026-12-28**: the painted street wall at Pyzdry (`IMG_5395`), the
  2015 memorial plaque (`PXL_20230408_091436573`) and the two modern history boards at
  Trąbczyn (`PXL_20230408_091803132` "Kalendarium 1240-2015"; `PXL_20230408_091809250`
  "Trąbczyn i jego dziedzice") were released by the editor and are shown. The plaque and
  both boards carry `text_pl` (the Polish text as printed, read from the full-size
  originals on J:) and `text_en` (the English translation) in `place_photos/trabczyn/photos.yml`;
  `pipeline/places/place_pages.py` renders them in an **Inscriptions** section of the place
  page with tabs for the Polish original and the English translation
  (`site/assets/place-inscriptions.js`, `.inscr-tabbar`); the tile captions are short
  descriptions. The painted wall carries no written text and its caption describes the
  mural. To-do `t1023-place-photographs-rights` closed.
- `verify_site.py` checks both languages, picture files, captions, the inscription blocks
  and their Polish and English texts, and hidden photographs staying off.

## 6. Waiting on the editor

1. **Olchowo and Koszelewska Łąka cemeteries** (done 2026-12-28): the headstones
   are added and the grave counts recorded; nothing waits.
2. **Rights** (settled 2026-12-28): the four held photographs were released, shown,
   transcribed and translated; nothing waits.
3. **Heimatkarte transcription table** (done 2026-12-28): the editor's table
   of the names and map numbers is in `reference/photos/heimatkarte_names.yml`,
   rendered on both place pages; to-do `t1024-heimatkarte-transcription-table`,
   closed.
4. **Unused photographs**: to-do `t1021-place-photographs-tracking`.
