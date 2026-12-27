# Plan: the photographs

Status: **three units built 2026-12-27 (53/968/0/-/246, -/249 and -/715); waiting for the editor's look, not published.** The editor: "I want to add a new type of source to the project -
Photographs." The first two units, both from Albert Breyer's papers in the State Archive in Poznań, are in the
editor's Downloads folder (read only: never moved, changed or deleted).

These are archival photographs. The editor's own pictures of the area are another matter
(`SITE_EXPERIENCE_PLAN.md`, section 5).

## 1. What is there

| | 53/968/0/-/246 | 53/968/0/-/249 |
|---|---|---|
| Archive's title | Fotografie ludności niemieckiej z środkowej Polski | Fotografie pomników, nagrobków, epitafiów i zabytków kultury materialnej |
| In English (working) | Photographs of the German population of central Poland | Photographs of monuments, gravestones, epitaphs and objects of material culture |
| Single photographs | 75 | 22 files: 20 prints and 2 close-ups (16b, 26b) |
| Index sheets, front and back | 15 pairs (02-B arrived 2026-12-27) | 2 pairs |

- The single files are colour photographs of the prints, about 3000 by 4200 pixels, on black, most with a white
  border. No file carries a GPS position.
- Four pictures of 246 and 249 are there twice, as two prints: 01-A-02 and 01-B-14; 02-B-13 and 03-A-08; 04-A-14
  and 04-C-12; 08 and 14 of 249. 16b and 26b show the hearts of the same cemetery picture.
- The index sheets show many more prints than were photographed singly. Those extra prints are not part of this
  work, but their backs can caption a photograph that is.

**The backs lie in the same places as the fronts**: each print was turned over where it lay. So a photograph's
caption is found from its place on the front sheet, not from its number.

**The number in the file name cannot be trusted to give that place.** It mostly counts along the rows, but in 02-A
it runs one ahead by number 23. The place is therefore found by comparing the pictures. A trial script did this
for all 97 files: a strong match for nearly all; weak or missing for 01-B-04 and for 13 and 20 of 249, which are
settled by eye.

**Captions seen on a first look** (Claude, from small pictures; every one is still to be read properly):

- 03-B-02, a man with a stick beside a cart: "Dt. Bauer aus Łazińsk, Kr. Konin". **This is the one photograph so
  far that names a place of the Trąbczyn estate.**
- Several others name places in the Konin district (Genowefa, Maślaki), and others the Dobrzyń land, Gostynin,
  Grójec, Koło and Nieszawa.
- 32 of 249: a gravestone at Neusulzfeld (Nowosolna near Łódź).
- Many backs are blank, or carry only a photographer's stamp or a number such as "H 9" or "B.".

## 2. Preparing the pictures

A script does this; no model is needed to run it. The trial over all 97 took seven seconds and most came out right.

1. **Straighten**: the print's outline against the black gives the angle (at most 3 degrees). One small rotation,
   nothing else: curled prints stay curled.
2. **Crop** to the picture inside the white border. A sliver of the picture may go.
3. **Levels**: darkest and lightest half per cent set to black and white, then light sharpening. Brightness only,
   so the brown prints stay brown. Nothing is retouched: scratches, spots and glare stay.
4. **Web copies**: 1600 and 480 pixels on the long side, hidden data removed.

**What the trial got wrong, and the cure:**

- A pale sky was taken for the white border, and heads were cut (01-D-01, 03-B-02). Cure: an edge that comes out much
  deeper than the opposite one is not accepted; the usual border width is used and the picture is flagged.
- Thin strips of border or black were left on a number of pictures, where the print is curled. Cure: a few more
  pixels in, and a check that no edge is still nearly all white or black.
- Prints with no border (01-D-08, 03-A-02, 03-A-03, 27 and 33 of 249) are cropped to the paper.

Then a Sonnet agent looks at the results on contact sheets and lists the bad edges; Claude looks at the listed ones.
The editor gets the project's existing crop page (`pipeline/intake/crop_sheet.py`, `fold_page.py`, box mode), with
the boxes already drawn, to change any they dislike. Their boxes win over the script's for good.

## 3. Captions and inscriptions

**Captions.** A script cuts each photograph's back out of the index sheet and enlarges it, beside its front. Other
prints of the same picture are cut out too: a caption found on one of them is recorded as coming "from another
print of this picture". Two Sonnet agents read the cuttings separately. Claude settles the differences.

**Inscriptions**, read from the full-size originals, not the web copies:

- 249: 11, 13, 15, 16 with 16b, 18 to 25, 26b, 31, 32. By eye, 23 (the large letters), 25, 31 and 32 are clear, 16b
  and 26b fair, and 11, 13, 15, 18 to 22 and 24 faint. Faint ones may give only a few words.
- 249, 08 and 14: not a grave but a charter in the name of King August, fixed to a wooden wall. The larger lines can be
  read; the small text perhaps not.
- 246: name plates by house doors (01-B-04, 01-C-03, 01-C-10, 01-D-18).

The project's rules hold: two independent readers, one of them given no hints; a code on each image to prove it was
seen; what cannot be read is `[...]` and never filled in. The verses on graves are often known hymns: a hymn
book may help choose between two readings but never supplies one. The doubtful places go to the editor on a spot
sheet with a picture of each line. The English is Claude's.

**Descriptions.** Each picture gets one plain sentence in English and German saying what can be seen ("Three women in
headscarves before a whitewashed house"). It says nothing of who, where or when unless the caption does.

## 4. Where they live

```
photographs/<slug>/          app539680246, app539680249
  collection.yml             archive, reference, title, account, rights (EN and DE)
  photos.yml                 one entry per photograph: file, place on the index sheet, caption as written,
                             caption source, English, place slug, photographer, stamps, inscription, description,
                             other print, crop box and angle
  notes.md                   how it came in, every ruling
pipeline/photographs/        prepare.py, match_index.py, cut_backs.py, photographs_site.py
```

**The picture files go into their own repository, `triebenfeld-photos`** (the editor, 2026-12-27: "Please make a new
photos repo, don't place it in the maps one, since I'll be adding more photos"), beside this one on the desktop and
published at https://takaji10.github.io/triebenfeld-photos/. The built site itself measures 947 MB on 2026-12-27 and
GitHub Pages allows 1 GB. The 20 pictures of the pilot take 8.7 MB.

**On the site** (the recommendation):

- A section **Photographs** (/photographs/, German /de/fotografien/), in the same menu as Newspapers and Maps. Like
  them it is not counted among the documents.
- A page per archival unit: a short account, then the pictures as a grid. A click opens one large, with its caption
  as written, the English, any inscription, and the archive's reference with the print's number. Each picture has
  its own address, so it can be cited and linked.
- One print of each picture only (section 6).
- A photograph whose caption names a place of the edition also appears on that place's page (first: Łazińsk).
- `verify_site.py` checks that every photograph has its files, both languages and its reference.

## 5. The steps, and who does each

| Step | Who |
|---|---|
| 1. Prepare script, index matching, cutting out the backs (from the trial scripts in `scratch/photographs/`, on the editor's PC only) | **Sonnet** writes it to section 2; Claude checks the result on contact sheets |
| 2. List bad crops from contact sheets | **Sonnet**, one agent |
| 3. Crop page for the editor | **script** (it exists) |
| 4. Read the captions | **two Sonnet** agents, separately, one index sheet at a time |
| 5. Read the inscriptions | **two Sonnet** agents, separately, one of them blind |
| 6. Settle readings, identify places, translate; the spot sheet | **Claude (Opus)** |
| 7. First draft of the descriptions, from what is visible | **one Sonnet**; Claude corrects them and writes the German |
| 8. Site section and checks, on the pattern of the newspapers | **Sonnet**; Claude reviews |
| 9. The accounts of the two units, links to places and documents | **Claude (Opus)** |

Order: 249 first as the pilot (22 files, all the graves), through every step to a page the editor can look at. Then
246. No paid run is needed. Nothing is published before the editor's word.

The agents receive contact sheets and cuttings, not 97 full-size pictures: that is where most of the saving is.

## 6. The editor's rulings (2026-12-27)

1. **No duplicates.** Where the archive has two prints of one picture, or photographed one twice, the better one is kept
   and the other is not brought in. The editor on 08 and 14 of 249: "given to you twice in case one was clearer than
   the other - no need to keep both, so choose the best one to keep. Same with the others". Two photographs of one
   stone from different sides are not duplicates.
2. **Rights are cleared**: the editor has the archive's permission to use all of them. Nothing is held back for a
   photographer's stamp.
3. **Photographs is its own section** of the site.
4. **The pilot is 249**, then 246.

**Kept and left out, 249** (Claude, 2026-12-27): 08 kept, 14 left out (same negative; 08 is the more contrasty and its small
script easier to read). 16 kept as the whole picture, with the close-up 26b, the larger of the two, on the same page;
16b left out. **246**: 01-A-02, 03-A-08 and 04-A-14 kept; 01-B-14, 02-B-13 and 04-C-12 left out.
