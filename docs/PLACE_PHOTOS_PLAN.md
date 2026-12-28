# The editor's own photographs of places

Status: **built 2026-12-28.** The editor asked for the photographs in
`J:\Documents\Archive\Genealogy\References\Photos` to be added to the project,
excluding the subfolders `Fengler & Flatt`, `Photos` and
`Velyka Gluscha, Volhynia`. They are the editor's own pictures of the area
(mostly 7-8 April 2023 and 17 May 2025, with one of 24 April 2016), not the
archival prints of `docs/PHOTOGRAPHS_PLAN.md` and not the cemetery survey
photographs of `docs/CEMETERY_PHOTOS_PLAN.md`. The originals on J: are only
read; nothing there was moved, changed or deleted.

## 1. The source and the exclusions

`reference/photos/photo_folders.yml` maps each folder to its destination:
a place's `Photographs` section (`place_photos/<slug>/photos.yml`, rendered by
`pipeline/places/place_pages.py` on the place's page) or an existing cemetery
section (`cemeteries/<slug>/photos.yml`, rendered by
`pipeline/cemeteries/cemetery_section.py`). The folder `_pending` is a holding
group for photographs kept for the later academic texts; its copies are made
and shown in the tool, but no site page renders it.

Excluded folders (the editor's instruction of 2026-12-28): `Fengler & Flatt`,
`Photos` (the Lightroom catalogue and previews), and
`Velyka Gluscha, Volhynia`.

There are 230 different shots in the 21 included folders. A folder holding
both a `.CR2` and a `.JPG` of one shot (the 2025 trip) is one shot; the
camera's full-size JPEG is used as the source, otherwise the CR2's embedded
JPEG. `reference/photos/curation.yml` gives the first-pass status and captions;
after the first run, the editor's status, rotation and captions in the
`photos.yml` files are kept on every rerun.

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
   cemetery target). The 230 shots add about 130 MB there.

## 3. Where the photographs are used

| Folder on J: | Destination | Shots | Shown | Not shown | What it shows / why |
|---|---|---:|---:|---:|---|
| `Barn in Łazińsk Pierwszy` | place `lazinsk-pierwszy` | 5 | 3 | 2 | wooden barn; `_MG_7231` and `_MG_7234` are repeats |
| `Czarnybród` | place `czarnybrod` | 16 | 14 | 2 | stone and brick houses, walls, field; `IMG_5297` repeat, `IMG_5308` repeat |
| `Ditch in forest along new Kalisz road` | `_pending` | 5 | 0 | 5 | drainage ditch in the forest, kept for the later texts |
| `Grodziec` | place `grodziec` | 12 | 11 | 1 | ruined church, portals, walls; `IMG_5285` is a modern information board (rights hold) |
| `Huta Łazińska` | place `huta-trabczynska` | 2 | 2 | 0 | stone house and brick gable |
| `Kopoino` | place `kopojno` | 5 | 4 | 1 | ruined estate buildings; `IMG_5417` is a cat in the ruins, not used |
| `Koszelewska Łąka` | cemetery `koszelewska-laka` | 17 | 15 | 2 | cemetery headstones and clearing, road; `_MG_7171` and `_MG_7174` repeats (added to the cemetery survey 2026-12-28) |
| `Koszuty Windmills` | `_pending` | 4 | 0 | 4 | wooden windmill and stone relief; no Koszuty place page yet |
| `Ląd` | place `lad` | 5 | 5 | 0 | abbey church interior, vault, epitaph, monument, organ |
| `North of Wrąbczyn` | place `wrabczyn` | 3 | 3 | 0 | fields and ruined brick house north of Wrąbczyn |
| `Olchowo cemetery` | cemetery `olchowo` | 66 | 66 | 0 | Evangelical cemetery: headstones (Henke, Segert, Rentz and others), clearing (added to the cemetery survey 2026-12-28) |
| `Pyzdry` | place `pyzdry` | 5 | 4 | 1 | brick tower windmill, its door and sail; `IMG_5395` is a painted street wall (rights hold) |
| `Road to Łukom from Studzianka` | place `studzianka` | 4 | 4 | 0 | forest road between Studzianka and Łukom |
| `Stawiszyn` | place `stawiszyn` | 5 | 5 | 0 | church under scaffolding, tower, door, street view |
| `Trąbczyn` | place `trabczyn` | 7 | 4 | 3 | church exterior, interior and 2015 memorial stone; `PXL_20230408_091436573` (2015 plaque), `...091803132` and `...091809250` (modern history boards) are rights holds |
| `Trąbczyn corner mounds near Studzianka` | place `studzianka` | 25 | 5 | 20 | fields, tracks and wood near the corner mounds; 5 general views shown, 20 kept for the boundary text and walk |
| `Trąbczyn corner mounds near Włodzimirów` | place `wlodzimirow` | 5 | 2 | 3 | field and track; `_MG_7188` repeat, `_MG_7189` and `_MG_7190` soil close-ups kept for the boundary text |
| `Wrąbczynkowskie Holendry` | cemetery `wrabczynkowskie-holendry` | 1 | 1 | 0 | `IMG_4033.JPG`: the headstone of Rudolf Celmer, linked to headstone row 5 (`Celmer, Rudolf`, gid `I3246`) |
| `Zagórów` | place `zagorowo` | 22 | 10 | 12 | church exterior and interior, the 1892 Erdmann tablet; repeats and four rights holds (`IMG_5564` and `IMG_5565` are the drawn Heimatkarte of **Olchowo and Mały Las** and its names list, `IMG_5570` the 1992 plaque, `IMG_5573` the 2019 plaque) |
| `Łazińsk Pierwszy` | place `lazinsk-pierwszy` | 8 | 8 | 0 | fields, barns, houses, pine wood |
| `Łazińsk Pierwszy cemetery` | cemetery `lazinsk-pierwszy` | 8 | 8 | 0 | 2025 views: gravestones, memorial stones, road and field beside the cemetery |
| **Total** | | **230** | **174** | **56** | 84 place photographs + 90 cemetery photographs shown |

## 4. Not shown now: tracking and the later texts

Every photograph prepared by the script is in the tool, whether shown or not;
the `hidden` status is reversible by the editor there. The photographs kept
for later academic texts are listed here so that their use can be tracked:

- **`_pending` (9)**: `Ditch in forest along new Kalisz road` `_MG_7217`-`_MG_7221` (5); `Koszuty Windmills` `IMG_5620`-`IMG_5623` (4). To-do `t1021-place-photographs-tracking`.
- **Boundary photographs (23)**: near Studzianka, 20 hidden of `_MG_7192`-`_MG_7216` (the five shown are `_MG_7193`, `_MG_7197`, `_MG_7204`, `_MG_7208`, `_MG_7216`); near Włodzimirów, `_MG_7188`, `_MG_7189`, `_MG_7190`. Kept for the boundary text/walk (the editor decides which show a mound).
- **Rights holds (9)**: `Grodziec` `IMG_5285` (information board); `Pyzdry` `IMG_5395` (painted street wall); `Trąbczyn` `PXL_20230408_091436573`, `...091803132`, `...091809250` (2015 plaque and modern history boards); `Zagórów` `IMG_5564`, `IMG_5565` (the hand-drawn `Heimatkarte von Olchowo + Mały Las` and its names list, photographed in Zagórów), `IMG_5570` (1992 memorial plaque), `IMG_5573` (2019 memorial plaque). Kept off the site until the editor rules on rights; to-do `t1023-place-photographs-rights`.
- **Repeats and non-subject pictures (15)**: `Barn in Łazińsk Pierwszy` `_MG_7231`, `_MG_7234`; `Czarnybród` `IMG_5297`, `IMG_5308`; `Kopoino` `IMG_5417` (cat); `Koszelewska Łąka` `_MG_7171`, `_MG_7174`; `Zagórów` `IMG_5402`-`IMG_5405`, `IMG_5407`, `IMG_5408`, `IMG_5410`, `IMG_5411`. Repeats can be promoted in the tool if wanted.

The full list of unused shots is `docs/TODO.md` items `t1021-place-photographs-tracking` and `t1023-place-photographs-rights`; the per-photo status and caption remain in the data files.

## 5. The tool and the pages

- `pipeline/cemeteries/link_tool.py` (port 4180) now lists the cemeteries and
  the place groups together; the editor rotates, sets the status and writes the
  English and German captions. For a cemetery it still links headstones and
  people as before; for a place group the right-hand pane is hidden and the
  photograph can be shown (`view`), hidden or left unassigned.
- The site renders a place group's `view` entries as a `Photographs` section
  (`/places/<slug>/#photos`, German `/de/orte/<slug>/#photos`), with the same
  `ph-grid` tiles and 1600/480 px pictures as the cemetery galleries; the
  480 px tile opens the 1600 px copy.
- `IMG_4033` is linked to headstone row 5 (Rudolf Celmer, gid `I3246`, the
  Zelmer tree's `Rudolf Zellmer`, born 12 October 1870, died 22 February 1927)
  and shows in the Wrąbczynkowskie Holendry cemetery gallery.
- `verify_site.py` checks both languages, the picture files, the captions and
  that hidden photographs stay off the pages.

## 6. Open questions (also on the to-do page)

1. **Olchowo and Koszelewska Łąka cemeteries (settled 2026-12-28)**: the
   editor ruled that both get cemetery entries: `cemeteries/olchowo` and
   `cemeteries/koszelewska-laka` added, their photographs moved into the
   cemetery sections and the headstone-matching tool; the editor will add
   the names with the tool. Their grave counts and headstone tables wait on
   the editor.
2. **Rights**: the nine held photographs wait on the editor's decision
   (`t1023-place-photographs-rights`); the rules of `SITE_EXPERIENCE_PLAN`,
   section 5, ask for a decision on recent boards, the painted wall and the
   drawn map.
3. **Captions**: the first-pass English and German captions are Claude's
   reading of the visible picture and the folder name; the editor corrects
   them in the tool. The names on the Olchowo and Koszelewska stones are
   captions only, not headstone-table readings.
4. **Unused photographs**: placed on the to-do page for the later texts
   (`t1021-place-photographs-tracking`).
