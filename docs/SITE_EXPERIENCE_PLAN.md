# The site as a visitor meets it: plan for a trial

Status: **plan, 2026-12-24. Nothing built.** The editor asked for a plan "for trying something out",
starting from the journey of someone new to the project, with The Long Peal
(https://willh258-stack.github.io/the-long-peal/) as one inspiration and their own photographs as the main
source of imagery.

**The proposal in one paragraph.** Keep the archive as it is and build a way into it. The trial is three
pages: a new home page that opens on the land itself, one guided walk through a single story (the boundary
between Trąbczyn and Łukom, from the lawsuit of 1589 to the mounds the editor photographed in 2025), and one
place page with photographs. If the three work together, their look is carried to the rest of the site.

## 1. What a newcomer meets today

Looked at on the live site, 2026-12-24, in a desktop window 1288 pixels wide, on the dark theme.

1. **The home page shows no picture.** It gives a paragraph, four figures, four boxes holding only a title
   (Browse the documents, Timeline, People, About), then the story as four long paragraphs. Nothing says which
   box to choose or why.
2. **The best thing on the site is out of sight.** The Łukom plan of 1766, the scans, the headstones and the
   family trees are not on the home page. Places, Maps and Genealogy have no box there.
3. **The menu is sorted by kind of record** (Timeline, Sources, People, Places, Genealogy, Glossary, About).
   That suits someone who knows what they want. A newcomer's questions are "what happened here?", "is my family
   in this?" and "where is it?".
4. **Everything has the same weight.** The era pages are good stories set as unbroken text. The boundary page
   speaks of mounds, a flooded wood and an armed raid, and shows none of the map, the decree or the ground.
5. **The right-hand half of a desktop window is empty** on most pages: the text column is held to the left.
6. **The People page is a 2 MB page** of about 219,000 words, counting its folded lists. A phone has to load it all.
7. **The home page has no search box**, so someone with a surname or a village name has to find the search first.

The document page, the search and the map viewer are working tools and are not the problem.

## 2. Four visitors

| Who | Arrives with | Should reach within two clicks |
|---|---|---|
| **The curious reader**, sent a link | nothing | one story, told with pictures, that ends at a real document |
| **The descendant** of a colonist or an owner | a surname, a village | that village's page with its cemetery, photographs and maps; the names on the headstones |
| **The local**, from Zagórów or Trąbczyn | the place itself | their village, then and now |
| **The historian** | a reference, a person, a date | the search and the holdings, as today, with nothing in the way |

The trial is designed for the first and must not slow down the fourth. The site has no Polish interface, which
matters for the third; that is a separate decision and not part of the trial.

**The journey for the first visitor:** see the place → understand in one sentence what this is → be offered one
story → follow it step by step → open the document it rests on → go on to a person, a place or the next story.
At present the first and third steps are missing.

## 3. What to take from The Long Peal, and what to leave

**Take:** it opens on a scene, and the scene is the subject. One sentence says what it is, and one button
starts it. Below, each full-width band has a colour of its own and one idea. One serif typeface is used large.
The visitor always has something to do (choose, drag, go to a date).

**Leave:** the drawn, toy-like picture and the bright red and navy. They suit bells. This site has real
ground, real handwriting and real graves, and should look like them.

**Other angles worth borrowing from:** a museum's exhibition rooms (one object, one label, then the next); the
old plans themselves (hand-coloured washes, lettering, compass lines); the printed local-history book (a wide
margin, captions, a picture facing the text).

## 4. The look

- **Colour from the photographs.** Sampled from the editor's own pictures, so page and picture agree:

  | Name | Hex | Taken from |
  |---|---|---|
  | Sand | `#bca07a` | the ploughed field at Łazińsk Pierwszy, `IMG_5560` |
  | Earth | `#5d5043` | the field near Studzianka, `_MG_7204` |
  | Pine | `#2a2c20` | the wood's edge near Studzianka, `_MG_7193` |
  | Stone | `#7a5b4f` | the wall at Czarnybród, `IMG_5305` |
  | Sky | `#cad3df` | above the same field at Łazińsk Pierwszy, `IMG_5560` |

  The site's present paper and red-brown accent stay for the reading pages. The exact shades are adjusted in
  the trial until text on them passes the WCAG AA contrast ratio (4.5 to 1).
- **Type.** The present serif, used much larger for titles. No web fonts from outside: the site serves
  everything it can itself. A typeface kept in the repository can be tried later.
- **Layout.** Bands across the full width for the home page and the walks; the reading column centred; pictures
  allowed to be wider than the text.
- **Light or dark.** Home and walks look the same for everyone, since the pictures set the tone. The reading
  pages go on following the reader's system.
- **Movement.** Very little: the map moves to the place being told about. Nothing moves for a reader whose
  system asks for reduced motion, and every walk reads as an ordinary page without JavaScript.

## 5. The photographs

The folder holds 482 different pictures (a RAW and its JPEG counted once): **230 of Trąbczyn, Zagórów and
their surroundings**, 248 under "Fengler & Flatt" and 4 of Velyka Gluscha in Volhynia. The last two groups show
other regions and are left out unless the editor says otherwise. They were looked at as thumbnails (most of
Olchowo not yet), and only the tablet at Zagórów at full size.

What stands out:

| Photographs | What they can carry |
|---|---|
| **The corner mounds near Studzianka** (25) **and near Włodzimirów** (5) | The boundary story. The court of 1782 opened at three corner mounds, and the gazetteer places the corner mounds of the 1775 report at Studzianka. |
| `_MG_7193`: ploughed field, a white haze over it, a sandy track along the wood | The opening picture of the home page |
| **Ląd abbey** (5) | The Middle Ages; the monument there with the name Łukomski |
| **The church at Zagórów** (22), with the marble tablet to "Karl Eduard Erdmann", pastor-administrator at Zagórów, born at Godlewo 7 July 1847, died at Grodziec 17 October 1892 (`IMG_5571`, read at full size) | The parish, and very probably the Pastor E. Erdmann who wrote the reports of 1882. What the tablet says could go on his page, if the editor agrees |
| **Łazińsk Pierwszy** (21 with its barn and cemetery), **Czarnybród** (16), **Huta Łazińska** (2) | The Olęder colonies: houses, barns, fields, graves |
| **Cemeteries** at Olchowo (66) and Koszelewska Łąka (17) | The place pages and the headstone tables |
| **The manor and granary at Kopojno** (5) | The life of an estate |

**Rules for bringing one in** (to become `docs/ADDING_A_PHOTO.md` if the trial is kept):

1. The originals on J: are only read, never moved or changed.
2. A script makes web copies (1600 and 800 pixels wide) and **removes the hidden data**: at least one of the
   phone pictures carries its GPS position.
3. Each has a record in `reference/photos.yml`: file, place, date, what it shows, alternative text, credit.
   The date comes from the camera; what it shows comes from the editor, **never from a guess at the picture**.
4. Pictures with a recognisable person are not used without the editor's word. Photographs whose subject is
   someone else's recent work (information boards, the painted wall at Pyzdry, the drawn "Heimat" map in the
   church) wait for a decision on rights.
5. **Space.** The built site is about 890 MB and GitHub Pages allows 1 GB. The trial's dozen or so pictures
   fit. The full set goes into `triebenfeld-maps-2` (222 MB used), as the map tiles do, not into this repository.

## 6. The trial: three pages

### A. The home page

1. **The opening.** `_MG_7193` across the whole window. The title, one sentence, and one button: *Walk the
   boundary*. A second, quieter link: *Search the archive*.
2. **Three ways in**, each with a picture: *The story* (the walk, later the eras), *A place* (the map of
   villages), *A name* (a search box for people and places, working on the page).
3. **Seven centuries in seven bands**, one for each era: its name, its years, two sentences, one picture (a
   photograph, a plan or a scan), a link. These replace the four long paragraphs, whose text is not lost: it
   moves to the About page.
4. **The archive**, for those who know what they want: documents, maps, newspapers, literature, family trees,
   with the counts.

Two versions of the opening are made, so there is something to choose between: **the photograph**, and **the
Łukom plan of 1766** drawn large with the title over its margin.

### B. The walk: "The boundary"

About eight steps. Text on one side; on the other a picture that changes with the step: a map, a page of a
document, a photograph. On a phone the picture stands above its text.

| Step | What is told | What is shown |
|---|---|---|
| 1 | Two estates whose boundary was never fixed with care | the Łukom plan of 1766 |
| 2 | 1589: a pond at Łukom floods woodland and meadow of Trąbczyn | the order for an inspection |
| 3 | 1644: some eighty boundary marks cut into the trees | the judgments of 1644 |
| 4 | 1728: burning shingles, a hut, four oxen | the decree of 1728 |
| 5 | 1771: the Lusnia wood and its twelve settlers are handed over | the delivery, and Lusnia on the map if its place is known |
| 6 | 28 November 1782: the court opens at the three corner mounds | the first page of the decree |
| 7 | Forty-one mounds are raised along the line; the quarrels go on | the line on the map, only as far as it is known |
| 8 | 2025: the ground at Studzianka | the editor's photographs |

Every step links to its document, and the last offers the next story, the two owners and the place. All facts
come from the era page and are checked again against the documents. **Whether the mounds in the photographs are
those of 1775 or 1782 is for the editor to say**; until then step 8 calls them what the folder does.

### C. A place page: Łazińsk Pierwszy

It already has a text, a map, a cemetery and headstones, and there are photographs of its fields, barns and
graves. Trial: a wide picture at the top, the facts beside a smaller map, a strip of photographs with captions
that open large, the pictures beside the cemetery's account.

### How it is judged

The editor opens the three pages on their own computer; Claude runs the server and gives the address. Then one
or two people who do not know the project are given the home page, with no explanation, and asked three things
after a few minutes: What is this site about? What did you look at? What would you open next? If they can answer
the first and have reached a document, the approach works.

The trial lives on its own branch, `site-experience`. The live site does not change until the editor says so.

## 7. If the trial is kept

In this order, each step publishable by itself: (1) the home page and the new look of header, colours and type;
(2) the photographs on the place pages; (3) the menu regrouped as *Story, Places, People, Archive, About*, with
every old address still working; (4) the People page made light, its lists loaded when opened; (5) the other era
pages set as walks, one at a time, starting with the colonists; (6) German, when the language switch comes back.

## 8. Which model does what

The dear part of design work is judgement and looking at pictures; the cheap part is repeating a settled
pattern. So Opus settles each pattern once, and Sonnet repeats it.

| Work | Who | Why |
|---|---|---|
| Design of the three trial pages, the walk's text, choice of pictures | **Opus**, in the main session | Every step depends on the last, and readers see each word. Handing out three pages would cost more in explaining than it saves. |
| Web copies, removing hidden data, contact sheets, contrast check | **A script** | No model needed after it is written |
| `photos.yml` first draft from folder names and camera dates | **A script**; the editor supplies what is shown | A model would guess |
| Carrying the settled look to the other page types | **Sonnet**, one page type at a time, from the finished trial as the pattern | Much code, little judgement |
| Checking the walk against the documents | **Sonnet** reader; Opus settles what it finds | As with the summaries |
| Screenshots of every page type, phone and desktop, light and dark | **A script**, tiled into one sheet; Opus looks once | A sheet costs one image instead of dozens |
| Building the site and running `verify_site.py` | **A script** | Pass or fail |

Two habits save the most. **Switch the session itself to Sonnet** (`/model sonnet`) for the carrying-out in
section 7, in a fresh session that reads only this plan and the trial pages: this avoids both Opus prices and
the start-up cost of sub-agents. **And look at pictures small**: thumbnails on sheets first, full size only for
the few that are chosen.

## 9. What the editor decides

The trial can begin on these defaults:

1. **The first story:** the boundary. (The other candidate is the colonists of Łazińsk, 1746 to 1945, which
   would speak more to descendants.)
2. **The opening:** both versions made, the editor chooses on seeing them.
3. **Fengler & Flatt and Volhynia photographs:** left out.
4. **Credit under the photographs:** "Photograph: J. Lacko", as in the site's footer, with the year.

One thing only the editor can supply, needed before step 8 of the walk is final: what the photographs near
Studzianka and Włodzimirów show, and which of them show a mound.
