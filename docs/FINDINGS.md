# Cross-corpus findings: the working ledger (to-do t948)

Findings that appear only when distant documents are read together, for the
editor to select for the era essays (the editor, 2026-12-01). The sweep is
worked one holding at a time (the editor, 2026-12-03): a sub-agent reads the
holding and searches the rest of the corpus, Claude checks every finding
against the files, and it is entered here and committed before the next
holding begins. Nothing here changes the site until the editor selects an
entry.

Each entry gives the finding in one or two sentences, the exact documents that
prove it, where it belongs (era essay, person page, or
`reference/connections.yml`), and anything that is Claude's own inference
rather than the edition's ruling. The four kinds sought (reference/todo.yml,
t948): lags and overlaps across regime or ownership transitions; long-running
threads of people, debts, rights and claims; meaningful discrepancies between
witnesses; and local witnesses of macro events. A discrepancy already recorded
in `reference/discrepancies.yml` keeps its entry there; the ledger does not
repeat it for its own sake.

## Progress

Sweep begun 2026-12-31 at the head of the reading order (era order in
`reference/eras.yml`).

| Era | Holding | Swept | Findings |
|---|---|---|---|
| medieval | `kdw` | 2026-12-31 | f001–f008 |
| medieval | `app5314550221` | 2026-12-31 | f009–f011 |
| prusimski-boundary | `adwl85` | — | next |
| prusimski-boundary | 27 more holdings | — | |
| insurgency | 2 holdings | — | |
| hohenlohe | 17 holdings | — | |
| restitution | 8 holdings | — | |
| wlodzimierz | 4 holdings | — | |
| twentieth-century | 3 holdings | — | |

## medieval

### f001 — The Pyzdry mill and Little Wronczyn (Wrąbczynek): given to Ląd in 1324, exchanged to the king in 1362, declared Ląd's "from of old" in 1377

**Finding.** In 1324 King Władysław gave the abbey of Ląd the site of a water
mill below the castle of Pyzdry and confirmed its villages, Wrąbczyn with the
lake Seborowo among them; in January 1362 Abbot Jan exchanged "Little Wronczyn
near the town of Pyzdry, and the mill below the castle of Pyzdry" to King
Kazimierz for the forest Czirnetz; yet in May 1377 the judges of Kalisz
declared before King Louis that little Wrąbczyn with Adamierz and the mill
below the town of Pyzdry had belonged to Ląd "from of old". No document in the
edition records the mill and Wrąbczynek coming back to the abbey between 1362
and 1377.

**Documents.** `kdw-026` (9 August 1324, Pyzdry): King Władysław gives Ląd
"the site of a water mill below the castle of Pyzdry on the river Warta ... or
to repair anew the old mill that belongs to them", and confirms "Wronchyno
with the lake which is called Seborowo" (dataset/text/kdw-26.txt).
`app5314550221-004` (a copy of KDW vol. 3 no. 1464, 18 January 1362, Pyzdry):
the monastery resigns to the king "Little Wronczyn near the town of Pyzdry,
and the mill below the castle of Pyzdry ... of the said monastery of Ląd",
in exchange for "our forest in the part commonly called Czirnetz, situated in
the district of Konin" (units/app5314550221/corpus.txt; translation in
site/_data/translations/app5314550221-004.yml). `kdw-011` (27 May 1377,
Gniezno): "little Wrąbczyn with the village of Nadamirza adjoining it ...
and also the mill lying below the town of Pyzdry, is of the property of the
monastery of Ląd ... has belonged from of old ... as it does now"
(dataset/text/kdw-11.txt).

**Belongs to.** The `medieval` era essay; a new `reference/connections.yml`
connection `kdw-026` ↔ `app5314550221-004` ↔ `kdw-011` (no connection names a
`kdw` document today); the Wrąbczynek and Wrąbczyn place pages.

**Identifications.** "Little Wronczyn / parvum Wronczyno" = Wrąbczynek is the
edition's own ruling (units/app5314550221/notes.md; kdw-011's editors' note).
That the mills of 1324, 1362 and 1377 are one mill is Claude's inference from
the wording (sub castro / sub civitate Pyzdrensi), not a project ruling.

**Status.** Candidate.

### f002 — The forest of 1362 and the site of the new town at Zagórów: Drzewce, "Nowe Zagórowo alias Drzewiec"

**Finding.** The forest Czirnetz that Ląd received in 1362 for Little Wronczyn
and the Pyzdry mill is the ground on which Drzewce was founded (the copyist's
heading: "in qua locata est[?] posthac Villa Drzewce"), and in November 1411
the abbey's charter already deals with "Piotr, schultheiss in Nowe Zagórowo,
also called Drzewiec" (`kdw-015`), where in 1418 it holds a farm (`kdw-018`).
The town permitted at Zagórów in 1407 (`kdw-014`) therefore appears four years
later under the name Nowe Zagórowo alias Drzewiec, on land the abbey had held
since the 1362 exchange.

**Documents.** `app5314550221-004` (heading "Privilegium sive Commutatio Villae
parvum Wronczyno et Molendini in Suburbio Pyzdrensi siti ... pro Sylva
Czernietz, in qua locata est[?] posthac Villa Drzewce"; the forest "in
Distritu Coninen. situatam", units/app5314550221/corpus.txt);
`kdw-015` (30 November 1411, Ląd: "cum prouido viro Petro sculteto in Nouo
Sagorowo, alias Drzewycz nuncupato", dataset/text/kdw-15.txt);
`kdw-018` (3 June 1418, summary in site/_data/summaries.yml: the abbey's farm
in Great Wrąbczyn exchanged for a farm in Drzewce).

**Belongs to.** `reference/connections.yml` (`app5314550221-004` ↔ `kdw-015`
and `kdw-018`); the `medieval` era essay (its 1407 paragraph does not mention
Drzewce or the 1362 forest).

**Identifications.** That "Nowe Zagórowo alias Drzewiec" is the site of the
town of Zagórów is the edition's reading (the editors' note in kdw-15; the
Drzewce gazetteer entry); that the 1407 town stood on the 1362 forest is
Claude's connection of the two documents. Note also that the Wrąbczynek
gazetteer entry says the forest was "near Kazimierz", while the copy places it
"in Districtu Coninen." (the editor's own gazetteer text; recorded here as an
observation for the editor). Part of this is already recorded as agreeing in
units/app5314550221/notes.md, not in the era essay.

**Status.** Candidate.

### f003 — The parish church of Zagórów: incorporated by letters of Gregory XII (1414) or by a bull of Pius II of 1463 (1791)?

**Finding.** The 1414 notarial instrument by which Paweł, rector of Zagórów,
handed the parish church to Abbot Gerard recites that it had been incorporated
into Ląd "by the Apostolic See ... as is set out more fully in the apostolic
letters of the late Gregory the Twelfth" (the editors: Gregory XII, d. 1417,
"his letter concerning Zagórów not otherwise known"), whereas the 1791
visitation of the parish records that the benefice "was incorporated with the
same convent by Pope Pius II in the year 1463", put into effect only in 1473
and confirmed in 1490 by Innocent VIII. The two witnesses disagree about the
pope and the act by which the abbey held the parish church.

**Documents.** `kdw-016` (13 June 1414, Ląd; dataset/text/kdw-16.txt, text and
translation, editors' note 4: "Grzegorz XII papież rzymski 1406 - 1409 (1415),
zm. 1417. Jego list dot. Zagórowa skądinąd nie znany").
`adwl85-002` (visitation of the parish of Zagórów, 1790–1791;
site/_data/translations/adwl85-002.yml, "was incorporated with the same
convent by Pope Pius II in the year 1463 ... put into effect only in the year
1473 ... confirmed in 1490 by Innocent VIII", and the church's list of
documents: "1463. The bull of the incorporation of this parish church of
Zagórów with the monastery of Ląd ... given by Pope Pius II").

**Belongs to.** `reference/connections.yml` (`kdw-016` ↔ `adwl85-2`); the
`medieval` era essay (where the 1414 handover is now absent); a question for
the editor in `docs/NEEDS_CONFIRMATION.md` if it is to be flagged (no entry
there mentions Pius II, Gregory XII or 1463).

**Status.** Candidate.

### f004 — Archbishop Fulko's tithe grant: 1240 ("sic") in the Kodeks, 1242 in the 1791 visitation, seven villages against two

**Finding.** The 1791 visitation of Zagórów remembers that the abbots of Ląd
had "for their table the tithes at Zagórów and Łukom granted by Fulko,
Archbishop of Gniezno, in 1242"; the Kodeks entry of the same grant names
seven places (Zagórów, Skokum, Kopojno, Trąbczyn, Szetlew, Łukom, Wrąbczyn)
and is dated 30 September 1240, a year its editors mark "sic". The visitation
gives a date two years later and only two of the seven villages.

**Documents.** `kdw-002` (30 September 1240, no place; dataset/text/kdw-2.txt
and editors' "1240 (sic)").
`adwl85-002` (site/_data/translations/adwl85-002.yml: "having for their table
the tithes at Zagórów and Łukom granted by Fulko, Archbishop of Gniezno, in
1242, first gave the church here the tithe at Łukom, which the visitation of
Łaski mentions").

**Belongs to.** `reference/connections.yml` (`kdw-002` ↔ `adwl85-2`); the
`medieval` era essay's tithe paragraph, or the `prusimski-boundary` essay's
parish section.

**Confidence.** High on both readings; the visitation's "1242" is stated as the
visitation's own date, not as a correction of 1240.

**Status.** Candidate.

### f005 — Wrąbczynek and Adamierz: the abbey's "from of old" (1377), royal villages (1440), still crown villages (1791)

**Finding.** The Kalisz judges declared Wrąbczynek and Adamierz the abbey's
"from of old" in 1377 (`kdw-011`), but in August and November 1440 King
Władysław III charges 300 and 200 marks for Stanisław Czarny on "our villages"
Wrąbczynek, Adamierz and Borzykowo in the district of Pyzdry (`kdw-020`,
`kdw-021`), and the 1791 visitation still lists Little Wrąbczyn and Adamierz
as crown villages held in emphyteutic right by voivode Mielżyński, with a
"Wrąbczynek" row in its table of souls. The abbey's medieval claim had given
way to crown title, which held into the 1791 visitation.

**Documents.** `kdw-011` (27 May 1377; dataset/text/kdw-11.txt);
`kdw-020` (10 August 1440, Buda: "our villages of Wrąbczynek², Adamierz³ and
Borzykowo, lying in the district of Pyzdry", dataset/text/kdw-20.txt);
`kdw-021` (22 November 1440, Buda: "in and upon our villages of Adamierz,
Borzykowo and Wrąbczynek, of the district of Pyzdry", dataset/text/kdw-21.txt);
`adwl85-002` (site/_data/translations/adwl85-002.yml: "Little Wrąbczyn with
the Hollanders, the Białobrzeg mill, and Adamierz with its appurtenances, in
the district of Pyzdry, crown villages, belonging by emphyteutic right to the
Most Illustrious Mielżyński, Voivode of Poznań", and the table row
"Wrąbczynek | 40 | 47 | 16 | 14").

**Belongs to.** `reference/connections.yml` (`kdw-011` ↔ `kdw-020`/`kdw-021`
↔ `adwl85-2`); the `medieval` era essay's closing paragraph; the Wrąbczynek
and Adamierz place pages.

**Identifications.** The visitation itself writes the table row "Wrąbczynek"
and the gazetteer already equates "Wrąbczyno małe" with Wrąbczynek; the
Kodeks editors identify "Wraczina" (kdw-020) and "Nadomirz / Niedomirz" with
Wrąbczynek and Adamierz.

**Status.** Candidate.

### f006 — The tithe of Trąbczyn after 1399: the abbey's judgment, the parish priest's measured tithe (1692) and its collection (1791)

**Finding.** Archbishop Dobrogost's judgment of 1399 (`kdw-013`) adjudged the
sheaf tithe of the fields in Trąbczyn to Ląd and imposed perpetual silence on
Jan, the parish priest; the 1791 visitation of Trąbczyn (`adwl85-001`) records
that the parish priest, instituted in 1785 on the presentation of Antoni
Prusimski as lay patron, takes "From the measured tithe from the lord's farms
at Trąbczyn ... 5 kopy of wheat, 33 kopy of rye, 20 kopy of barley, 3 kopy of
oats" awarded by a decree of the Gniezno consistory of 16 December 1692. The
documents name two tithes differently (the 1399 "sheaf tithe", decima
manipularis campestris; the visitation's "measured tithe"), so both stand, and
the thread of the parish's tithe runs from 1399 to 1791.

**Documents.** `kdw-013` (13 October 1399, Ląd; dataset/text/kdw-13.txt);
`adwl85-001` (visitation of the parish of Trąbczyn, 1790–1791;
site/_data/translations/adwl85-001.yml: the 1692 decree of the Gniezno
consistory awarding "the measured tithe from the lords' farms", the 1785
institution on Antoni Prusimski's presentation, and the collection figure).

**Belongs to.** `reference/connections.yml` (`kdw-013` ↔ `adwl85-1`); the
`medieval` era essay's 1399 sentence; the `prusimski-boundary` essay's parish
section (which mentions the priest presented by the heir, not the tithe).

**Status.** Candidate.

### f007 — The town of Zagórów's own history contradicts the 1407 and 1411 charters: "Bernard" for Gerhard, and a location "only in 1445"

**Finding.** The town's own presentation (zagorow.pl, captured by the Wayback
Machine on 14 June 2022, shown whole on /places/zagorowo/) quotes the 1407
location act as issued at the prayer of "the reverend father Bernard the
abbot", where the Kodeks text has "Gerhard, abbot" (`kdw-014`), and says the
actual location of the town took place only in 1445; yet the abbey's charter
of 30 November 1411 already names "Piotr, schultheiss in Nowe Zagórowo, also
called Drzewiec" (`kdw-015`), and the parish church is handed over in 1414
(`kdw-016`).

**Documents.** places/zagorowo/zagorowpl20220614/english.md and original.md
("the reverend father Bernard the abbot"; "Yet the actual location of the town
took place only in 1445"; "The location privilege of Zagórów was issued on
3 IX 1445"); `kdw-014` (19 November 1407, Niepołomice: "religiosi viri
Gerhardi abbatis vnacum fratribus suis conuentus in Landa", dataset/text/kdw-14.txt);
`kdw-015` (30 November 1411; dataset/text/kdw-15.txt); `kdw-016` (1414).

**Belongs to.** places/zagorowo/zagorowpl20220614/notes.md, beside the three
dates already corrected there (the place page is the editor's source shown
whole); possibly the `medieval` era essay or the Zagórów place page. Not a
`reference/connections.yml` entry (the place source is not a document uid).

**Confidence.** High on the quoted words; the identification of "Nowe Zagórowo
alias Drzewiec" with the town of Zagórów is the Kodeks editors' (kdw-15,
note 1).

**Status.** Candidate.

### f008 — The fabric of the Zagórów church: built in 1720 (1791 visitation) or 1740–60 (the town's own presentation)?

**Finding.** The 1791 visitation of Zagórów records that the brick church was
built from the foundations (except the old south chapel) in 1720 by the late
Abbot of Ląd Antoni Łukomski and was "blessed, not consecrated"; the town's
own presentation says the present late-Baroque building was raised in the
years 1740–60, with a chapel of 1686 remaining from the earlier wooden church.
Both describe the church of St Peter and St Paul on /places/zagorowo/. Neither
date is confirmed by another document opened in the sweep.

**Documents.** `adwl85-002` (site/_data/translations/adwl85-002.yml: "This
church was built from the foundations (except the old chapel to the south) in
the year 1720 by the late Reverend Antoni Łukomski, Abbot of Ląd, of the
Cistercian Order; blessed, not consecrated"); the town's presentation
(places/zagorowo/zagorowpl20220614/english.md: "The present late-Baroque
building was raised in the years 1740-60 ... Of the previous wooden church a
chapel of 1686 remains, on the south").

**Belongs to.** places/zagorowo/zagorowpl20220614/notes.md (a discrepancy for
the editor's information); possibly the `prusimski-boundary` essay's
visitation section or the Zagórów place page.

**Confidence.** The two texts differ; which date is right is not settled here.

**Status.** Candidate.

### From `app5314550221` (the Ląd copy-book; document 6 is assigned to the `prusimski-boundary` era)

#### f009 — The 1761 compromise between Łukomia and the Ląd convent: the copy-book's decree and the 1775 commission's citation are one act, and the root of the 1781 collusion charge

**Finding.** The compromissory decree whose p. 66 is document 6 of the
Ląd copy-book is the same 1761 compromise between Stanisław Chełmski of
Łukomia and the Ląd convent that the royal boundary commission of 1775
(`app53170koningr145-1`) repeatedly cites: both put its filing at Kalisz on
the Monday after Cantate 1761 and its ground by Drzewce, and the 1775 record
adds that the compromise gave the convent "three łany of land" of pine forest
by Drzewce, was made "without his [Prusimski's] court appearance", and had
the convent "voluntarily ceded" boundary ground to Chełmski. That is the
background to Prusimski's charge that the Ląd convent had colluded with
Chełmski over its estate of Drzewce, which the convent's administrator
answered in November 1781 (`app53170koningr118-008`) and its citation of
January 1782 repeats (`app53170koningr118-010`).

**Documents.** `app5314550221-006` (translation
site/_data/translations/app5314550221-006.yml: the court "on the next day,
namely the Friday next after the same Sunday Misericordia" renewed the mounds
"between the estate of Łukom on the one part, the town of Zagórów on the
other, and Drzewce on the third"; rulings.yml dates the page 10 April 1761,
the heading of no. 46 on p. 63, not included, gives 1761 and entry at Kalisz
castle on the Monday after Cantate 1761, units/app5314550221/notes.md lines
44–48). `app53170koningr145-1` (dataset/text/app53170koningr145-1.txt:
line 600 "the compromise decree between the present Honourable Chełmski,
heir of Łukomia ... and the Ląd Convent, of 1761, on Thursday after the
Sunday called Misericordiae ... filed in the Kalisz municipal court on the
Monday after the Sunday Cantate"; line 696 "made without his court appearance
and that of other corner neighbours" and the convent "voluntarily ceded that
boundary and that ground ... through that compromise"; line 886 and line 904
"to the Ląd Convent for three łany of land by the compromise decree of
1761"). `app53170koningr118-008` (22 November 1781, Father Tesselin
Malechowski denies the charge of collusion over Drzewce);
`app53170koningr118-010` (January 1782, the convent's citation before the
Crown Tribunal).

**Belongs to.** `reference/connections.yml` (`app5314550221-6` ↔
`app53170koningr145-1`, optionally with `app53170koningr118-8` and `-10`);
the `prusimski-boundary` era essay (its 1775 paragraph does not mention the
1761 compromise or the convent); the Huta Łukomska gazetteer entry, which
already cites the 1761 decree.

**Identifications.** That the 1775 record's 1761 "compromise decree" is the
same act as `app5314550221-006` is Claude's identification, resting on the
identical parties, the identical Kalisz filing date and the same ground by
Drzewce. Reading the 1775 record's Thursday (the decree) and the copy's
Friday (the next day's mound renewal) as one proceeding is Claude's
inference. Not to be confused with the "condemnation of 1761" in
`app53150kaliszgr414-001`.

**Status.** Candidate.

#### f010 — Grądzyń: sold to Ląd in 1461, recalled in 1775 as "sold off and separated to the Ląd Convent by Bochneta", and still the abbey's in 1791

**Finding.** The 1461 sale in the copy-book (`app5314550221-002`, confirmed
in `app5314550221-003` of 1447) of three mansi in Łukom with the forest
Grądzyń to Abbot Cornelius for 400 marks is remembered by name in the 1775
boundary record, which says "Grądzyń is a portion of the Łukomia or Łomowo
ground ... sold off and separated to the Ląd Convent by Bochneta, heir of
Łukomia and Łomowo"; in 1791 the visitation of Zagórów still lists "Drzewce
and the clearing of Grądzyń, belonging to the cloistral abbacy and the
monastery of Ląd", while Łukom, Łomów and Myszaków are the hereditary
property of Stanisław Chełmski. The thread runs from 1447 and 1461 through
the abbey's Grądzyń boundary disputes (a manifest of 1733 in the Konin court)
to 1775 and 1791.

**Documents.** `app5314550221-002` (21 September 1461, Pyzdry;
dataset/text/app5314550221-2.txt and
site/_data/translations/app5314550221-002.yml: the Wochneth brothers and
their nephews Marcin, Jan and Maciej Bochneth resign "three whole mansi with
gardens in the village and heritage of Łukom ... the forest Grądzyń"; "for
four hundred marks of good broad middle groschen of the coin and count
customary in Poland, reckoning forty-eight groschen to each mark");
`app5314550221-003` (the 1447 confirmation); `app53170koningr145-1` (line
696, the quotation above; line 560, the 1733 manifest "concerning the damage
to one mound and the private removal of another in the Grądzyń boundary with
the Ląd Convent"; line 886); `adwl85-002`
(site/_data/translations/adwl85-002.yml lines 52–58: "Drzewce and the
clearing of Grądzyń, belonging to the cloistral abbacy and the monastery of
Ląd" against Łukom, Łomów and Myszaków, "the hereditary property of the noble
Lord Stanisław Chełmski, Treasurer of Wschowa").

**Belongs to.** `reference/connections.yml` (`app5314550221-2` and `-3` ↔
`app53170koningr145-1` ↔ `adwl85-2`); the `prusimski-boundary` era essay;
the Grądzeń place page; possibly the `medieval` essay's account of the
abbey's purchases.

**Identifications.** That the 1775 record's "Bochneta, heir of Łukomia and
Łomowo" is the Bochneth family of 1461 is Claude's identification of the
name; the 1775 record itself states the older transaction. The 1461 copy
spells the uncles "Wochneth" and the nephews "Bochneth", and 1775 has the
single seller "Bochneta".

**Status.** Candidate.

#### f011 — The Grądzeń place page against the 1461 document it cites: "the German Bochneth family" and "400 Cologne marks"

**Finding.** The Grądzeń place page and its gazetteer source (the editor's
own "Place Names" text) describe Grądzyń as *Pustkowie Grądziem* "sold by the
German Bochneth family to the monastery for the sum of 400 Cologne marks",
with the 1461 copy-book document as its footnote; but that document says the
sellers were the Wochneth brothers (Jan, parish priest at Koscielec, Mikołaj
of Bartodzieje, and the third of Osiecza) with their nephews Marcin, Jan and
Maciej Bochneth, calls each group "brothers german" (full brothers, not
"German"), calls the land "the forest Grądzyń" (*Gradziem Sylvam*) with three
whole mansi, and gives the price as "four hundred marks of good broad middle
groschen of the coin and count customary in Poland, reckoning forty-eight
groschen to each mark", with no Cologne marks. Under the "documents first"
rule the place page text stays as the editor's; the difference is flagged
for the editor.

**Documents.** `site/_places/gradzyn.md` line 27 and
`reference/gazetteer/gradzyn.yml` line 15 (from
`reference/gazetteer/source/place_names_2026-10-23.md` line 57);
`app5314550221-002` (dataset/text/app5314550221-2.txt, the Latin "tres
germani" and "quadringentis marcis bonorum latorum mediorum grossorum ...
quadraginta octo grossos marcam quamlibet computando"; translation
site/_data/translations/app5314550221-002.yml lines 12–33; summary in
site/_data/summaries.yml).

**Belongs to.** The Grądzeń place page and reference/gazetteer/gradzyn.yml (a
note for the editor, since the text is the editor's own and kept as written);
docs/NEEDS_CONFIRMATION.md (the gazetteer section); units/app5314550221/notes.md
under "Against the documents".

**Confidence.** High on the readings of both texts. "German" from *germani*
(full brothers) and the absence of any "Cologne" are Claude's reading; no
source for "Cologne marks" was found in the copy or its files.

**Status.** Candidate.

## Holdings swept

### medieval — `kdw` (swept 2026-12-31)

31 documents, 1173–1440. The whole notes.md, unit.yml, rulings.yml and
about.md were read, all 31 English summaries, and the full texts of `kdw-002`,
`011`, `013`, `014`, `015`, `016`, `020`, `021` and `026`; checked against
`adwl85`, `app5314550221`, the Zagórów place source, the timeline, the
connections, the gazetteer and the place pages. Findings f001–f008.

Checked without a finding: Imielno (kdw-003 against app5314550221-002,
Konin Gr.117 and the 1791 table: already on the place page); Szetlew (kdw-002,
004, 006 against app534062, app536017 and the 1791 visitation: shared place
name only); Wrąbczyn's two location privileges of 1291 and 1298 (kdw-024,
kdw-025; no later document cites them); the 1346 judgments and the Trąbczyn
men of 1415 and 1434 (already in the essay and genealogy); the 1241–1292
exchanges and confirmations (in about.md and place pages); Przybysław the
church servant of 1414 (named nowhere else); the 1368 town date in Pinkas
Hakehillot and the gazetteer's Wrąbczynek wording (already in
NEEDS_CONFIRMATION); the 1775 boundary decree and the 1761 Łukom decree
(nothing medieval cited in the parts read).

Not read: the German medieval era essay; the transcriptions beyond those named
(the English summaries were read for all 31); other holdings beyond the search
of all English summaries for the kdw place and person names; the literature
works beyond their summary-term hits; scan images (the Kodeks has none).

### medieval — `app5314550221` (swept 2026-12-31)

Six documents on six pages of the Ląd copy-book of privileges (1362–1761;
document 6 is assigned to the `prusimski-boundary` era). The whole notes.md,
unit.yml, rulings.yml and about.md were read, all six summaries and all six
translations, the Latin of all six documents; checked against `kdw`,
`app53170koningr145` (the 1775 boundary decree), `app53170koningr118`, the
1791 visitation, the gazetteer and Grądzeń's place page. Findings f009–f011.

Checked without a finding: document 1 (1399, Makownica: the only witness in
the corpus, and no shared person, land or act with kdw-013's same-day judgment
— a shared year and place alone is not a finding); documents 4 and 5 (the
1362 exchange and the twenty years' freedom, already f001/f002 and linked in
rulings.yml); document 3 (the 1447 confirmation: the year settled at the
editor's word; the stale NEEDS_CONFIRMATION entry is administrative); the
1443 Trąbczyn–Ląd compromise cited in the 1775 record (no document of this
holding refers to it); the 1592 judicial inspection (a separate older
process); Drzewce's later history to 1797 and 1806 (already on the hohenlohe
essay and literature links); no timeline entry cites the holding (an
administrative note, not a finding).

Not read: the scan photographs (no image was opened; the Latin audit of
2026-11-27 is recorded in notes.md); the German era essays; the full texts of
other holdings beyond the summaries and the named passages; the map images
and literature works beyond term searches.
