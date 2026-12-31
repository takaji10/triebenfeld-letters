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
| prusimski-boundary | `adwl85` | 2026-12-31 | f012–f017 |
| prusimski-boundary | `app53150kaliszgr414` | 2026-12-31 | f018–f022 |
| prusimski-boundary | `app53150kaliszgr424` | 2026-12-31 | f023–f028 |
| prusimski-boundary | `app53150kaliszgr425` | 2026-12-31 | f029–f032 |
| prusimski-boundary | `app53170koningr114` | 2026-12-31 | f033–f036 |
| prusimski-boundary | `app53170koningr115` | 2026-12-31 | f037–f043 |
| prusimski-boundary | `app53170koningr116` | 2026-12-31 | f044–f049 |
| prusimski-boundary | `app53170koningr117` | 2026-12-31 | f075–f078 |
| prusimski-boundary | `app53170koningr118` | 2026-12-31 | f070–f074 |
| prusimski-boundary | `app53170koningr119` | 2026-12-31 | f087–f091 |
| prusimski-boundary | `app53170koningr120` | 2026-12-31 | f058–f060 |
| prusimski-boundary | `app53170koningr121` | 2026-12-31 | f065–f069 |
| prusimski-boundary | `app53170koningr136` | 2026-12-31 | f054–f057 |
| prusimski-boundary | `app53170koningr142` | 2026-12-31 | f050–f053 |
| prusimski-boundary | `app53170koningr145` | 2026-12-31 | f061–f064 |
| prusimski-boundary | `app53170koningr150` | 2026-12-31 | f084–f086 |
| prusimski-boundary | `app53170koningr153` | 2026-12-31 | f079–f083 |
| prusimski-boundary | `app5320pozgr1181` | — | next |
| prusimski-boundary | 10 more holdings | — | |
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

## prusimski-boundary

### From `adwl85` (the visitation of the Konin deanery, 1790–1791)

#### f012 — Paweł Wybieralski, prior of Ląd in 1782 and 1784, is the parish priest of Zagórów of the 1791 visitation

**Finding.** The prior of Ląd who appeared in person for Abbot Benedykt
Lubstowski and the convent at the raising of the boundary mounds on 30
November 1782, and who is named with the abbot in the 1784 condescensio, is
Paweł Wybieralski — the same prior of Ląd whom the 1791 visitation names as
parish priest of Zagórów, instituted in 1779 on the presentation of the then
abbot Lubstowski. The edition's `reference/people.yml` says "A Wybieralski in
Konin Gr.153 is not known to be he"; the visitation supplies the
identification.

**Documents.** `adwl85-002` (site/_data/translations/adwl85-002.yml:
"The rector, that is the parish priest, of this parish church is the Reverend
Paweł Wybieralski, Doctor of Sacred Theology, professed monk and prior of the
monastery of Ląd ... born in the year 1742 ... presented to this benefice ...
by the late Most Illustrious Reverend Benedykt Lubstowski, cloistral abbot,
and the whole community of Ląd, and instituted by a decree of the Consistory
General of Gniezno in the year 1779"; corpus.txt line 122).
`app53170koningr153-1` (dataset/text/app53170koningr153-1.txt line 68 and
translation line 272: "Paweł Wybieralski, Prior, in his own name and in the
name of the Most Honourable Abbot and the Reverend Convent", 30 November
1782). `app5320pozgr1181-1` (dataset/text/app5320pozgr1181-1.txt line 45 and
translation line 142: "Paweł Wybieralski, prior of the same convent, and the
whole convent"). `reference/people.yml` line 3499 (the note to retire).

**Belongs to.** `reference/people.yml` (drop the "not known" note; record the
1782 and 1784 appearances and the 1791 visitation); a connection
`adwl85-2` ↔ `app53170koningr153-1` ↔ `app5320pozgr1181-1` in
`reference/connections.yml`; the `prusimski-boundary` essay.

**Confidence.** High: same name, same office (prior of Ląd), same convent,
same abbot Lubstowski, within nine years. The visitation's "of blessed
memory" for Lubstowski puts his death between 29 March 1784 and 1791 (from
the words "the late").

**Status.** Candidate.

#### f013 — The 2,000 złoty of Andrzej Bienicki on Szetlew Mniejszy: a 1647 origin the 1791 visitation no longer names, and interest withheld for ten years

**Finding.** The 1791 visitation of Zagórów lists one of the parish priest's
two founded sums as 2,000 złoty by Andrzej Bienicki, parish priest of
Zagórów, "from his patrimony", on Szetlew Mniejszy, in the Pyzdry court, at 7
per cent, 1661, adding that the interest "has been withheld and not paid for
10 years" and that under Primate Ostrowski's reduction of 1783 the two weekly
masses were said as 35 a year. The 1784 condescensio (Poznań Gr.1181)
recites the same 2,000 from its earlier step: in 1647 Marcin Strzałkowski
inscribed it on "Szetlewo minus" to Andrzej Bienicki, and Bienicki by his own
separate inscription of 1661 gave it to the parish church of Zagórów in
perpetuum. The visitation's own two references differ in the place name:
"Szetlewo Mnieysze" in the sum, "Szetlewku" in the list of documents.

**Documents.** `adwl85-002`
(site/_data/translations/adwl85-002.yml: "The second, 2,000 złoty, by the
Reverend Andrzej Bienicki, parish priest of Zagórów, from his patrimony, on
the village of Szetlew Mniejszy, in the municipal court of Pyzdry, at 7 per
cent, 1661 ... This interest has been withheld and not paid for 10 years,
and ... the burden of two holy masses every week was reduced to 35 masses in
the year 1783 by the late Prince Primate Ostrowski"; corpus.txt lines 198,
223; the decree's order of recovery at lines 267 and translation 589–591).
`app5320pozgr1181-1` (translation lines 714–724: "a fifth, of two thousand
florins Polish, in the castellany acts of Kalisz, on Monday after the feast
of St Lawrence the martyr, in the year 1647, by the Generous Marcin
Strzałkowski, over the estates Szetlewo minus, to ... Andrzej Bienicki,
parish priest of Zagórów ... by an inscription before the castellany acts of
Pyzdry ... in the year 1661, to the parish church of Zagórów given and
donated in perpetuum"). `reference/people.yml` line 3517 already records both
inscriptions from the 1784 decree.

**Belongs to.** `reference/connections.yml` (`adwl85-2` ↔
`app5320pozgr1181-1`); the `prusimski-boundary` essay's parish section.

**Identifications.** That the visitation's 2,000 (ex patrimonio, 1661,
Szetlew Mniejszy) and the 1784 decree's fifth inscription (2,000, 1647 to
Bienicki, 1661 by Bienicki to the church, Szetlewo minus) are the same sum is
Claude's identification (same sum, founder, village, year 1661, court of
Pyzdry). The visitation's omission of the 1647 Strzałkowski step is recorded,
not corrected.

**Status.** Candidate.

#### f014 — The 1,000 złoty of 1646 moved onto the synagogue of Pyzdry in 1722: an earlier dated witness than Pinkas Hakehillot, and unpaid in 1791

**Finding.** The visitation of Zagórów records that the first of the parish
priest's two founded sums, 1,000 złoty left by Walenty Zagorowiusz in 1646 on
Kasper Niemiatek's house in Kalisz, was moved at Pyzdry on 6 May 1722 "onto
the synagogue of Pyzdry" ("na Synagoge Pyzdrską przeniesiona"), was at 3½ per
cent by 1791, was then three years in arrears, and that the decree of
reformation orders its recovery. Pinkas Hakehillot (Pyzdry entry) says only
that "Even before the middle of the 18th century the community ran its own
institutions: a synagogue, a Bet Midrash, and a cemetery": the visitation is
a dated 1722 reference to the synagogue of Pyzdry.

**Documents.** `adwl85-002`
(site/_data/translations/adwl85-002.yml: "The first, 1,000 złoty, by the
Reverend Walenty Zagorowiusz, parish priest of Pamięcin, on the property and
the house formerly of Kasper Niemiatek, burgher of Kalisz, entered in the
municipal court of Kalisz ... 1646, at 7 per cent ... later, on 6 May 1722,
at Pyzdry, moved onto the synagogue of Pyzdry; now at three and a half per
cent, paying the interest with difficulty, and for 3 years now they withhold
it"; the list of documents at lines 399–401 and the decree at 589–591;
corpus.txt lines 198, 223, 267). `literature/dabrowska1976/original.md` line
56 (the Pyzdry entry: "Even before the middle of the 18th century the
community ran its own institutions: a synagogue, a Bet Midrash, and a
cemetery").

**Belongs to.** the Pyzdry place page or its gazetteer entry; the
`prusimski-boundary` essay's parish section; a line in
`literature/dabrowska1976/notes.md`. Not a `reference/connections.yml` entry
(no document on the other side).

**Confidence.** High on the quoted words. The exact legal sense of
"przeniesiona na Synagogę" (the synagogue or community as security) is
Claude's reading, not a project ruling.

**Status.** Candidate.

#### f015 — The tithe of Łukom in 1754–1756: a Chełmski undertaking, a Konin decree never carried out, and the dispute still open in 1791

**Finding.** The visitation of Zagórów lists among the church's documents a
written undertaking of 20 June 1754 by the Chełmskis, heirs of Łukom,
promising satisfaction for the tithe of Łukom due to the church of Zagórów,
and a decree of the Konin land court of 1756 ordering the Gniezno prelates to
arrange a composition for the Łukom tithe; in its own account the visitation
says the tithe "has been in dispute for some decades" and the 1756 decree
"has not been carried out to this day". The 1791 decree of reformation orders
the recovery of the tithe from Adamierz but names no recovery at Łukom.

**Documents.** `adwl85-002`
(site/_data/translations/adwl85-002.yml: the 1754 undertaking and 1756 decree
at lines 404–408; "But this having been in dispute for some decades ... a
decree came out in the land court at Konin in 1756 ... to arrange a
composition according to the bull of Urban VIII; but it has not been carried
out to this day" at lines 468–472; "except Łukom, by some compounding" at
lines 486–488; the decree of reformation at lines 591–592: "the recovery of
the tithe from Adamierz, a crown village, is strongly recommended";
corpus.txt lines 223, 236, 239, 267).

**Belongs to.** the `prusimski-boundary` essay's parish section;
`reference/connections.yml` (`adwl85-2` ↔ `app53170koningr145-1`, or added to
the Ląd–Chełmski chain of f009); the Łukom place page and gazetteer entry.

**Confidence.** High on the readings. The visitation names only "the noble
Chełmskis, heirs of Łukom", not a person, so none is identified here. The
thread links to f004 (Fulko's tithes at Zagórów and Łukom) and f009/f010 (the
Chełmski–Ląd boundary).

**Status.** Candidate.

#### f016 — The town of Zagórów in 1791: 679 Catholic souls in the visitation against "544 inhabitants" in 1793 in the town's own presentation, after the great fire of 1790

**Finding.** The visitation's table of the souls of the parish of Zagórów
enters for the town itself 275 men, 298 women, 58 boys and 48 girls, no
dissidents (679 Catholic souls by the row's own sum); the town's own
presentation says that after "the great fire of 1790" the town in 1793
"counted 544 inhabitants and 100 rebuilt houses". The visitation does not
mention the fire of 1790, though its notes on the buildings describe a town
in need of repair (the tower roof and leaning cross, the hospital "old,
needing repair from the ground up"). The two figures are not of one kind,
and the difference is recorded as an observation.

**Documents.** `adwl85-002` (site/_data/translations/adwl85-002.yml line 79:
"The town of Zagórów | 275 | 298 | 58 | 48 | — | — | — | —"; the parish total
2,734 souls at line 62; the building notes at lines 171–175 and 454–455);
`places/zagorowo/zagorowpl20220614/english.md` line 63 ("in 1793 ... it then
counted 544 inhabitants and 100 rebuilt houses") and notes.md lines 88–91
(the page's 1790 and 1793 dates listed as "spoken to by none").

**Belongs to.** places/zagorowo/zagorowpl20220614/notes.md (beside the
"spoken to by none" list, the place text itself staying as printed);
possibly the `prusimski-boundary` essay's visitation paragraph or the Zagórów
place page.

**Confidence.** High on the quoted figures and on the visitation's silence
about the fire. The difference of counting base or date is Claude's
observation, not a ruling.

**Status.** Candidate.

#### f017 — The Trąbczyn information board's "1740 — a new church" against the 1791 visitation's "enlarged ... when, it cannot be known"

**Finding.** The Trąbczyn information board "Historia Trąbczyna: Kalendarium
1240–2015" (transcribed as the caption of the editor's photograph and shown
on the Trąbczyn place page) says "1740 – erection of a new church founded by
Katarzyna Prusimska née Rozrażewski (the previous one probably burned down)".
The 1791 visitation of Trąbczyn describes the church of St Martin as built in
part by the Trąmpczyński family and later enlarged by Katarzyna Prusimska,
née Rozdrażewska, "when, it cannot be known", consecrated in 1546, and
mentions no fire. The board's 1662 entry also says Władysław Trąbczyński was
chosen prior of the confraternity the board names, whereas the visitation
has the Confraternity of the Holy Scapular brought in on 14 February 1662 at
the expense of Władysław Trąmbczyński and Anna his wife and of Jan and Anna
Poliński, and joined by the present visitation of 1791.

**Documents.** `site/_places/trabczyn.md` lines 132–135 and
`place_photos/trabczyn/photos.yml` lines 73–75 and 103–105 (the board's text
as transcribed); `adwl85-001`
(site/_data/translations/adwl85-001.yml: "This church was built in part by
the noble Trąmpczyński family, once heirs of the place, and later enlarged by
the noble Lady Prusimska, née Rozdrażewska, the Chamberlain's wife, heiress
(when, it cannot be known) ... It was consecrated in the year 1546, on 26
September"; the 1662 confraternity at lines 210–215; corpus.txt lines 40,
56).

**Belongs to.** a note in `place_photos/trabczyn/photos.yml` or
`site/_places/trabczyn.md` beside the board's caption (the caption is the
board transcribed and stays as printed), and/or `docs/NEEDS_CONFIRMATION.md`
("The places" section). Not a connection or era-essay entry.

**Confidence.** High on the two texts. The board is a modern information
board; its 1740 date and "probably burned down" are spoken to by no edition
document opened in the sweep.

**Status.** Candidate.

### From `app53150kaliszgr414` (Kalisz Gr.414, the delivery of Lusnia, 1771)

#### f018 — The 1775 commission's 6,169 złoty 14 grosze for the twelve Olęders' rent and the inn is the "sum already adjudged" the Crown Tribunal orders paid in January 1783; the stated total is five złoty short of its two parts

**Finding.** The commission of 1775 adjudged Chełmski to pay Prusimski 6,169
złoty 14 grosze — the four years' rent the twelve Olęders of the Lusnia wood
paid him after the delivery of 4 November 1771 (2,688 zł 14 gr) together with
3,486 złoty of the inn's income and the goods taken from the inn — and the
Crown Tribunal's decree of 17 October 1782 still orders Chełmski to pay the
identical sum, "the sum of six thousand one hundred and sixty-nine Polish
florins and fourteen grosze", as "a sum from the revenue received from the
olędry", by 20 January 1783 at the Poznań court. The 1782 order thus carries
the 1775 award for the Lusnia delivery's rents and inn unchanged across seven
years. As the edition prints the 1775 figures, the two parts do not add up to
the total: 2,688 zł 14 gr + 3,486 zł = 6,174 zł 14 gr, five złoty more than
the stated 6,169 zł 14 gr; and the annual rent the decree gives as "six
hundred and seventy Polish złoty and twenty-six grosze" does not itself make
2,688 zł 14 gr over four years (670.26 × 4 = 2,681 zł 4 gr). Whether these
are slips of the document or of the reading of Konin Gr.145 was not tested
against its scans.

**Documents.** `app53150kaliszgr414-001` (units/app53150kaliszgr414/corpus.txt
line 7: the Lusnia wood and its twelve Olęders, and "chałupa ... dla szynku
trunków wystawiona z stajnią nową bez gospodarza").
`app53170koningr145-1` (units/app53170koningr145/corpus.txt lines 410–415;
site/_data/translations/app53170koningr145-001.yml: "the rent from the twelve
olędry received in 1771 through the delivery of possession made in the Lusnia
woodland ... collected for four years the sum of two thousand six hundred and
eighty-eight Polish złoty and fourteen grosze ... the second sum of three
thousand four hundred and eighty-six Polish złoty ... both sums into one total
sum of six thousand one hundred and sixty-nine Polish złoty and fourteen
grosze"; the annual rent "six hundred and seventy Polish złoty and twenty-six
grosze"). `app53170koningr153-1` (dataset/text/app53170koningr153-1.txt line
44; site/_data/translations/app53170koningr153-001.yml: "That the same Right
Honourable Chełmski, Treasurer of Wschowa, shall pay — without interest, as a
sum from the revenue received from the olędry — the sum of six thousand one
hundred and sixty-nine Polish florins and fourteen grosze; and also the
discharged penalty of fourteen Polish marks ... on and for the 20th of January
of the coming year 1783, before the office and records of the Poznań Municipal
Court"; summary: decree of 17 October 1782). `reference/connections.yml`
`lusnia-delivery-1771` (the existing connection names Gr.414, the Konin copies
and Gr.145, not Gr.153).

**Belongs to.** `reference/connections.yml` (extend `lusnia-delivery-1771`
with `app53170koningr153-1`, or a new connection `app53150kaliszgr414-1` ↔
`app53170koningr145-1` ↔ `app53170koningr153-1`); the `prusimski-boundary`
era essay (its 1782 paragraph has no sum); a note in
`units/app53170koningr153/notes.md` and `units/app53150kaliszgr414/about.md`
(which gives the repayment without the sum); the `lusnie-oledry` place page
and gazetteer entry. The arithmetic slip is for the editor; the 1775 decree
of Konin Gr.145 (a later holding) is its home.

**Identifications.** That the 1782 "sum ... from the revenue received from the
olędry" is the 1775 total is Claude's identification: the 1782 decree calls it
"decreto eodem anteacti judicii sui" (the Tribunal's own prior decree of 23
January 1782, not in the edition), and the identification rests on the
identical figure to the grosz and the matching description. The arithmetic is
computed from the edition's printed numbers.

**Status.** Candidate.

#### f019 — The 1761 condemnation recited in the 1771 delivery was against the Starost's uncle Antoni, not the Starost, and the 1775 commission quashed it as unlawfully obtained

**Finding.** The 1771 delivery rests first on a condemnation of 1761 given "on
the disputed ground" on the Monday after St Bartholomew and entered at Konin
on the Wednesday after St Matthew (the act names no party in that clause);
the commission of 1775 identifies that same condemnation (same weekday and
Konin entry date) as obtained at the instance of both Chełmski brothers
against the late Antoni Prusimski, the uncle of the present plaintiff, the
Starost, after his court appearance and withdrawal at Trąbczyn on 22 April
1761, and declares it unlawfully obtained without the nephew and co-heir,
overturns it and quashes it without penalty. The delivery's first ground was
therefore one the boundary commission later voided, and its 1761 party was
the elder Antoni (Krzysztof's son), not the Starost; the delivery's own 1766
clause does name the Starost ("Antonium Prusimski Capitaneum Niszczeviensem").

**Documents.** `app53150kaliszgr414-001` (units/app53150kaliszgr414/corpus.txt
line 4: "paenarum Banitionum ... 1mae quidem Feria 2da post Festum Sancti
Bartholomei Apostoli in fundo Controverso Anno Domini 1761 et ad Acta
Castrensia Coninensia Feria 4ta post Festum Sancti Mathaei Apostoli ...";
the 1766 clause: "inter Eundem Magnificum Chełmski ab una et Magnificum
Antonium Prusimski Capitaneum Niszczeviensem"). `app53170koningr145-1`
(units/app53170koningr145/corpus.txt lines 419 and 422;
site/_data/translations/app53170koningr145-001.yml: "the first default
judgement of 1761 on Monday after Saint Bartholomew the Apostle, in the
field, [obtained] on the late Honourable Antoni Prusimski, uncle of the
present plaintiff ... the twenty-second April in Trąbczyn ... 1761 ... filed
in the Konin municipal court on Wednesday after Saint Matthew the Apostle ...
finds ... that default judgement unlawfully obtained and issued against the
late Honourable Antoni Prusimski, uncle of the present plaintiff — overturns
it and quashes it without penalty"). units/app53170koningr142/notes.md
(lines 28–38, the 1775 decree's reading) and reference/people.yml (the
`prusimski-krzysztof` entry, the elder Antoni the Starost's uncle).

**Belongs to.** the `prusimski-boundary` era essay (the 1771 delivery sentence
and the 1775 paragraph); `units/app53150kaliszgr414/about.md` and
`units/app53170koningr142/about.md` (which say "one given on the disputed
ground in 1761" without a party); the existing `lusnia-delivery-1771`
connection's sentence.

**Identifications.** The identification of the delivery's unnamed 1761
condemnation with the 1775 record's one is Claude's, resting on the identical
weekday, place and entry date; it is already implied by the Gr.142 notes.
Dates otherwise match exactly.

**Status.** Candidate.

#### f020 — Chełmski's citation of 10 March 1783 still pleads the one Oléder "hereditarily reserved and left" to Łukom as in his possession, after the Tribunal gave Martin Hunt to Prusimski and Hunt was delivered on 28 November 1782

**Finding.** Chełmski's citation of 10 March 1783 (served and reported at
Konin in March 1783) has Leon Maszewski breaking into "the pine forest line,
assigned by the post-commissorial decree ... as marked on the map, together
with the Hollandry, hereditarily reserved and left as belonging to the
estates of Łukom as the plaintiff's property, and held in the plaintiff's
continuous peaceful possession up to the present act now of the erection of
the boundary mounds carried out under the Tribunal decree"; yet the Crown
Tribunal's decree of 17 October 1782 had found that "the Freeborn olęder
Martin Hunt in no way stands on the right side of the line ... and cannot
belong to the Right Honourable Chełmski, yet that the Right Honourable
Chełmski has possessed that same olęder until now", and ordered him restored
to Prusimski, which commissioner Józef Łukaszewicz carried out at Hunt's
house in the Trąbczyn Olędry settlement on 28 November 1782. That the
"Hollander" of the March 1783 citation is Hunt is Claude's identification;
the citation names no one.

**Documents.** `app53170koningr119-1` (dataset/text/app53170koningr119-1.txt
line 6; site/_data/translations/app53170koningr119-001.yml lines 20–31: the
quotation above; summary line 13, "with one Oléder settler").
`app53170koningr153-1` (dataset/text/app53170koningr153-1.txt lines 14, 39;
site/_data/translations/app53170koningr153-001.yml: "except for one freeborn
olęder, the Freeborn Martin Hunt, who had been as if adjudicated to the Right
Honourable Chełmski by the resolution of that prior court"; "Since it is clear
from the acts of the field offices that the Freeborn olęder Martin Hunt in no
way stands on the right side of the line determined by the Tribunal court, and
cannot belong to the Right Honourable Chełmski, yet that the Right Honourable
Chełmski has possessed that same olęder until now ... it ordains that the
said Right Honourable Chełmski shall return and restore that same Freeborn
olęder Martin Hunt to the possession of the Most Honourable Prusimski").
`app53170koningr153-2` (done at the Trąbczyn Olędry settlement and the house of
Martin Hunt, 28 November 1782; translation lines 7–43 and the signature of
"Józef Łukaszewicz, General Commissioner of the Greater Poland Voivodeship,
by his own hand", line 46).

**Belongs to.** the `prusimski-boundary` era essay at its 1782 paragraph and
following quarrels; `units/app53170koningr119/about.md` and notes; a
connection `app53170koningr119-1` ↔ `app53170koningr153-1` ↔
`app53170koningr153-2` (or a note on the `chodyla2015-hunt-1782` chain in
`literature/links.yml`); `docs/NEEDS_CONFIRMATION.md` or
`reference/discrepancies.yml` if the editor wants it flagged; the
`lusnie-oledry` place page.

**Confidence.** High on the words of the three documents. That the March 1783
citation's "Hollander" is Martin Hunt is Claude's identification (the same
"one" Oléder exception runs through the January decree, the October decree
and the delivery of 28 November 1782). The citation is Chełmski's own
pleading, not a court finding.

**Status.** Candidate.

#### f021 — The date of the 1766 Crown Tribunal decree: "the day before St Giles" in all three copies of the delivery, "the day after" in the 1775 decree, and 1 September 1766 was a Monday

**Finding.** All three copies of the 1771 delivery make the first Tribunal
decree one of the "ordinary general sessions of the Crown Tribunal" on
"Feria 3tia pridie festi Sancti Aegidii Abbatis anno Domini 1766" — Tuesday,
the day before St Giles (31 August 1766); the commission of 1775 recites the
same decree as "we wtorek postridie Festi Sancti Egidij" — the Tuesday after
St Giles. St Giles (1 September 1766) was a Monday, so 31 August was a Sunday
and not a Tuesday, whereas the Tuesday after is 2 September 1766; the reading
"pridie" is one week out, and the 1775 decree has "postridie".

**Documents.** `app53150kaliszgr414-001`
(units/app53150kaliszgr414/corpus.txt line 4: "Decreti Condescensionis
Tribunalitii in Judiciis Ordinariis Generalibus Tribunalis Regni Feria 3tia
pridie festi Sancti Aegidii Abbatis anno Domini 1766 ... Bidgostiae";
site/_data/translations/app53150kaliszgr414-001.yml lines 55–58: "on the
Tuesday before the Feast of Saint Giles, Abbot, in the year of the Lord
1766"). units/app53170koningr142/notes.md lines 31–34 (all three copies have
"pridie"; 1 September 1766 was a Monday). `app53170koningr145-1`
(units/app53170koningr145/corpus.txt line 426: "we wtorek postridie Festi
Sancti Egidij"; site/_data/translations/app53170koningr145-001.yml lines
3287–3288: "the Tribunal decree of Tuesday on the day after the Feast of Saint
Aegidius of 1766").

**Belongs to.** a note in `units/app53170koningr145/notes.md` (corpus line
426) or the `prusimski-boundary` era essay; `docs/NEEDS_CONFIRMATION.md`
under the Konin Gr.142 heading if the editor wants it flagged; the
`units/app53170koningr142/notes.md` sentence where it now stands. Not a
`reference/connections.yml` entry (the copies and recital are already in
`lusnia-delivery-1771`).

**Confidence.** High on all three readings. That "pridie" is a slip for
"postridie" is Claude's inference from the weekday; the edition does not
correct it and the copies stand as transcribed.

**Status.** Candidate.

#### f022 — The 1775 commission treated the commissioner Wawrzyniec Wstowski, who made the 1771 delivery, as having acted unlawfully, and fined Chełmski 1,000 grzywny "both for himself and standing for his official"

**Finding.** The 1775 commission, quashing the 1771 delivery as unlawful, found
that "the Honourable Chełmski and likewise the Honourable Wstowski,
Commissioner of the Poznań and Kalisz voivodeships, unheard-of and not
practised in a boundary cause — conducted such a delivery of possession in a
woodland and rather violently than officially; and thereby transgressed and
violated the law both on boundaries and on writs of execution", held Chełmski
"subject to penalty — both for himself and for his official", and ordered him
to pay 1,000 grzywny "both for himself and standing for his official". The
officer who signed the 1771 delivery in Kalisz Gr.414 is thus named in the
1775 decree as a party to the unlawful act, and the fine for the delivery
falls on Chełmski for himself and for that official.

**Documents.** `app53170koningr145-1`
(units/app53170koningr145/corpus.txt lines 434 and 436;
site/_data/translations/app53170koningr145-001.yml lines 3337–3347: the
quotations above, "shall pay ... one thousand grzywny pursuant to the new law
on boundaries"). `app53150kaliszgr414-001`
(units/app53150kaliszgr414/corpus.txt line 8: "Laurentius Wstowski
Commissarius Palatinatuum Posnaniensis et Calisiensis Generalis Juratus
manupropria"; the summary names him Wawrzyniec Wstowski).
units/app53150kaliszgr414/notes.md lines 24–27 (the delivery set aside);
units/app53170koningr145/about.md (the penalties, without this 1,000 grzywny
or Wstowski).

**Belongs to.** the `prusimski-boundary` era essay's 1775 paragraph;
`units/app53150kaliszgr414/about.md` and `units/app53170koningr145/about.md`;
a note in the `lusnia-delivery-1771` connection (which says Wstowski made the
delivery and the commission set it aside, not the finding against him or the
fine). Wawrzyniec Wstowski has no `reference/people.yml` entry.

**Confidence.** High on the quotation; "the official" of the fine is Wstowski
by the decree's own association of him with Chełmski ("the Honourable Chełmski
and likewise the Honourable Wstowski, Commissioner ... for himself and
standing for his official").

**Status.** Candidate.

### From `app53150kaliszgr424` (Kalisz Gr.424, the search of the Kalisz records, 23 November 1776)

#### f023 — The 1777 land court's recital is the only place that says the Kalisz search was made in Chełmski's name, and it spells the searcher "Antoni Mierzejewski" where the certificate has "Antonius Leszczyc Mierzewski"

**Finding.** The certificate of 23 November 1776 (`app53150kaliszgr424-1`)
is the first of the three searches by which, at the land court's sitting that
opened at Konin on 20 October 1777, Stanisław Chełmski proved that the
commission's boundary act was not in the records of its own province; the
1777 decree (`app536046-001`) recites it by the same feast-day date and adds
what the certificate itself never says — that the searcher, there "Magnificum
Antonium Mierzejewski", acted "nomine Magnifici Chełmski" — while the
certificate's own text and signature have "Antonius Leszczyc Mierzewski" /
"A. L. Mierzewski". The same pair of spellings runs in Konin Gr.145 itself,
where the sitting list has "Maciejem Mierzewskim" and the recited commission
of 1774 has "Macieja Mierzejewskiego".

**Documents.** `app53150kaliszgr424-1` (units/app53150kaliszgr424/corpus.txt
lines 3, 5, 6; site/_data/translations/app53150kaliszgr424-001.yml, the
editor's English with the bracketed gloss "[on behalf of Chełmski]"; the
Latin does not say for whom Mierzewski asked, units/app53150kaliszgr424/notes.md).
`app536046-001` (units/app536046/corpus.txt line 3;
site/_data/translations/app536046-001.yml: "the first made before the records
of the Kalisz Municipal Court on the Saturday after the Feast of the
Presentation of the Most Glorious Virgin Mary in the year 1776, through the
Right Honourable Antoni Mierzejewski in the name of the Right Honourable
Chełmski"). `app53170koningr145-1` (units/app53170koningr145/corpus.txt line
13: "Maciejem Mierzewskim"; line 19: "Macieja Mierzejewskiego" in the recited
commission of 1774). `units/app53150kaliszgr424/about.md` (Antoni Leszczyc
Mierzewski bears the same name and arms as Maciej Leszczyc Mierzewski);
`docs/archive/PRUSIMSKI_QUESTIONS.md` (the gloss kept; the land court's decree
does say the search was made in Chełmski's name).

**Belongs to.** notes in `units/app53150kaliszgr424/notes.md` and
`units/app536046/notes.md`; the `prusimski-boundary` era essay (its 1775–1782
stretch has no 1776–77 searches); optionally `reference/connections.yml`
(`app53150kaliszgr424-1` ↔ `app536046-001`); `reference/discrepancies.yml` or
`docs/NEEDS_CONFIRMATION.md` if the editor wants the spelling difference
(Mierzewski / Mierzejewski) flagged.

**Identifications.** That the 1777 recital's "Antoni Mierzejewski" is the
"Antonius Leszczyc Mierzewski" of the certificate is Claude's identification,
resting on the identical date formula (Saturday after the Presentation of the
Virgin 1776 = 23 November 1776), the same court and the same object. The 1777
entry is read from a microfilm and marked rough; the name is not among the
words its notes list as doubtful. Another "Antoni Mierzejewski" signs as a
commissioner in the 1790–91 visitation (units/adwl85/corpus.txt), not
identified with this man.

**Status.** Candidate.

#### f024 — The Kalisz certificate covers only 17 October to 23 November 1776, while the 1777 court takes it as proof that the act was not in its own palatinate

**Finding.** The Kalisz office searched its "Prothocolla Relationum" only
"ab Actu Feriae Quintae post Festum Sanctae Hedvigis ... Diei Decimae
Septimae Mensis Octobris Anni praesen[tis] ad Actum Diei hodiernae" — from
the act of Thursday 17 October 1776 to 23 November 1776 — and yet the land
court at Konin in October 1777 treated that search, with two others, as
proving the commission's decree "not in the records of its proper
palatinate". The same Kalisz court office had entries earlier that autumn
(the adjournment in Kalisz Gr.425 was entered at Kalisz on 30 September
1776), and the decree sought had been entered at Brześć Kujawski on 23
September 1776, three weeks before the window the Kalisz office searched.

**Documents.** `app53150kaliszgr424-1` (units/app53150kaliszgr424/corpus.txt
line 5: the range quoted above; site/_data/translations/app53150kaliszgr424-001.yml:
"from the act of Thursday next after the feast of Saint Hedwig the Widow,
Elect, namely the seventeenth day of the month of October of the present
year, to the act of this present day"; units/app53150kaliszgr424/about.md:
"The office searched what had been brought in since 17 October 1776").
`app53150kaliszgr425-1` (units/app53150kaliszgr425/corpus.txt line 12;
site/_data/translations/app53150kaliszgr425-001.yml: "In the Kalisz Municipal
Court, on the Monday after the Feast of Saint Michael the Archangel, namely
on the 30th Day of the Month of September in the Year of the Lord 1776";
both volumes are `Relationes [protocollon] 1776` in their unit.yml).
`app53170koningr145-1` (units/app53170koningr145/corpus.txt line 7 and
translation: "Done at the Brest Kuyavia Municipal Court on the Monday next
after the Feast of Saint Matthew ... namely on 23 September 1776").
`app536046-001` (translation: "proves that the said field act ... was not in
the records of its proper palatinate"; the order to enter at Konin "within
the space of four weeks").

**Belongs to.** the `prusimski-boundary` era essay (the 1776–77 searches
belong between the 1775 split and the 1776 law sentence);
`units/app53150kaliszgr424/about.md`; possibly `docs/NEEDS_CONFIRMATION.md`
or `reference/discrepancies.yml`.

**Identifications.** High on the quoted range and dates (weekdays checked: St
Hedwig 15 October 1776 was a Tuesday, Thursday after = 17 October; 30 September
1776 Monday; 23 September 1776 Monday). That the search could not catch an
entry made before 17 October is Claude's inference from the wording; the
edition nowhere says why the clerk began at 17 October. No claim is made that
Gr.424 and Gr.425 are the same physical volume.

**Status.** Candidate.

#### f025 — Two of Chełmski's three searches named in the 1777 decree survive as documents, not one: Kalisz Gr.424 and the Konin search of 20 October 1777 (Konin Gr.116-012)

**Finding.** The land court at Konin on 20 October 1777 recited three searches
by Chełmski (Kalisz, Saturday after the Presentation of the Virgin 1776;
Kościan, 2 January, through Antoni Smoliński; Konin, 20 October 1777, "by the
Right Honourable Chełmski alone"); the Kalisz search survives as Kalisz Gr.424
and the third is the entry Chełmski made in person at the Konin court office
that same 20 October 1777 (Konin Gr.116-012, "M Chełmski Decretum Commissoriale
Campestre Requisivit"). `units/app536046/about.md` says "One of his searches
survives" — two do; only the Kościan search of 2 January 1777 is known only
from the recital.

**Documents.** `app536046-001` (units/app536046/corpus.txt line 3;
site/_data/translations/app536046-001.yml: the three searches as quoted).
`app53170koningr116-012` (units/app53170koningr116/corpus.txt lines 70–72;
site/_data/translations/app53170koningr116-012.yml: Chełmski came in person
before the Konin office and asked for the field commission decree; "since
within the required period it is not found in the Records, it therefore
cannot issue it"; units/app53170koningr116/notes.md on the date 20 October
1777). `units/app536046/about.md` line 5 ("One of his searches survives") and
line 13 (the three searches listed).

**Belongs to.** `units/app536046/about.md` and `about_de.md` (correct "One of
his searches survives" to two); the `prusimski-boundary` era essay; a
connection `app53150kaliszgr424-1` ↔ `app53170koningr116-012` ↔
`app536046-001`.

**Identifications.** High on the texts. That 116-012 is the third search of
the 1777 recital is Claude's identification (same day, same court, same
description, Chełmski in person); it is already implied by
units/app53170koningr116/notes.md.

**Status.** Candidate.

#### f026 — The 1777 land court puts the Brześć entry on "Tuesday after St Matthew" (24 September 1776) where the Konin copy of the decree has Monday 23 September 1776

**Finding.** The land court's decree of 20 October 1777 recites that the
commission's decree was entered at Brześć Kujawski "sub actu Feriae Tertiae
post festum Sancti Matthaei Apostoli et Evangelistae anno praeterlapso 1776"
— the Tuesday after St Matthew, which was 24 September 1776 — whereas the
copy of the decree as entered at Konin (Konin Gr.145) is headed "Feria Secunda
post Festum Sancti Mathei Apostoli et Evangelistae ... die Vigesima Tertia
Mensis Septembris" — the Monday after, 23 September 1776 (St Matthew's day, 21
September 1776, was a Saturday, so the Monday after is the 23rd and the
Tuesday after the 24th).

**Documents.** `app536046-001` (units/app536046/corpus.txt line 6;
site/_data/translations/app536046-001.yml: "was entered as an oblata under the
act of Tuesday after the Feast of Saint Matthew, Apostle and Evangelist, in
the past year 1776, before the records of the Municipal Court of Brest in
Kuyavia"; units/app536046/notes.md: this is "Not resolved", and the text is
from a microfilm, marked rough, with a word before "erronee extraditam"
unread). `app53170koningr145-1` (units/app53170koningr145/corpus.txt line 7;
site/_data/translations/app53170koningr145-001.yml: 23 September 1776).
`app53150kaliszgr424-1` (corpus line 5: the search opens 17 October 1776,
after either date).

**Belongs to.** `reference/discrepancies.yml` (the smaller date slips, or a
new entry) or `docs/NEEDS_CONFIRMATION.md` under `app536046`;
`units/app536046/about.md` (a sentence beside the Brześć entry date).

**Confidence.** High on both readings as transcribed. The discrepancy may be
the 1777 clerk's slip or a reading; which date is right is not settled.
Recorded in `units/app536046/notes.md` as "Not resolved"; it was not in
`reference/discrepancies.yml`.

**Status.** Candidate.

#### f027 — Chełmski's April 1778 protest pleads the very point the 1776–77 searches were made to prove

**Finding.** In his April 1778 protest at Konin Stanisław Chełmski relies on
his own rival decree of 1775 as "submitted for oblata to the records of the
proper palatinate in due time" and calls Prusimski's decree one of which
Prusimski "had neither caused it to be submitted to the records of his own
palatinate, nor had observed the rigours prescribed by the same illegal act" —
the same proof Chełmski's searches of Kalisz (23 November 1776), Kościan (2
January 1777) and Konin (20 October 1777) were made for. The Kalisz land
court's decree of 20 October 1777 then ordered Prusimski to enter the decree
at Konin within four weeks; the copy that survives in the Konin book (Gr.145)
is likely there under that order, which the edition already marks as an
inference.

**Documents.** `app53170koningr117-004`
(site/_data/translations/app53170koningr117-004.yml: "submitted for oblata to
the records of the proper palatinate in due time"; "had neither caused it to
be submitted to the records of his own palatinate, nor had observed the
rigours prescribed by the same illegal act"). `app536046-001`
(site/_data/translations/app536046-001.yml: the order to enter at Konin
"within the space of four weeks ... under penalty of outlawry";
units/app536046/notes.md: "That the Konin entry of Gr.145 was made under
this order is an inference"). `app53150kaliszgr424-1`;
`app53170koningr145-1` (`units/app53170koningr145/about.md`: "The decree was
registered at the court of Brześć Kujawski on 23 September 1776, and from
there copied into the book of the court of Konin").

**Belongs to.** the `prusimski-boundary` era essay at its 1777–78 part;
`units/app53170koningr117/about.md` and `units/app536046/about.md`; a
connection `app53150kaliszgr424-1` ↔ `app536046-001` ↔
`app53170koningr117-004` ↔ `app53170koningr145-1`.

**Identifications.** High on the quoted words. That the 1778 protest's plea
rests on the 1776–77 searches (and Gr.424 in particular) is Claude's inference
— the 1778 protest names no search. Whether Chełmski's own 1775 decree was
really entered at Kalisz is shown by no document in the edition. The likely
dependence of Gr.145's Konin copy on the 1777 order is the edition's existing
inference.

**Status.** Candidate.

#### f028 (weaker) — Maciej Leszczyc Mierzewski, one of the five commissioners of 1776, is already among the sitting commissioners of the 1775 opening in Konin Gr.145, and bears the same name and arms as the searcher of 1776

**Finding.** Maciej Leszczyc Mierzewski, one of the five commissioners who
adjourned the cause on 28 September 1776 (Kalisz Gr.425) and none of whom
signed the commission's decree, is already named among those sitting at the
opening of the commission on 13 September 1775 in the Konin Gr.145 record as
"Maciejem Mierzewskim ... z strony obojej" (with Stanisław Trąpczynski and
Xawery Szczaniecki); the same name, with the arms-name Leszczyc, is borne by
Antoni Leszczyc Mierzewski, who asked the Kalisz office for the search of 23
November 1776.

**Documents.** `app53170koningr145-1` (units/app53170koningr145/corpus.txt
line 13: "Stanisławem Jabkowskim starościcem Zgierskim, Maciejem Mierzewskim,
Stanisławem Trąpczynskim, Xawerem Szczanieckiem z strony obojej ... wraz
zasiadającymi komisarzami"; line 19: "Macieja Mierzejewskiego" in the recited
commission of 1 June 1774). `app53150kaliszgr425-1`
(units/app53150kaliszgr425/corpus.txt: the five commissioners and the
signature "Maci Leszczyc Mierzewski Kommissarz manu propria";
site/_data/translations/app53150kaliszgr425-001.yml: the five named, with
"Maciej Leszczyc Mierzewski, Commissioner, by his own hand";
units/app53150kaliszgr425/about.md: "The five commissioners of this
adjournment are not among those six"). `app53150kaliszgr424-1`
(units/app53150kaliszgr424/corpus.txt lines 5–6: "Antonius Leszczyc
Mierzewski"; units/app53150kaliszgr424/about.md: the same name and arms as
Maciej).

**Belongs to.** the `prusimski-boundary` era essay's 1775–76 narrative;
`units/app53150kaliszgr425/about.md`; optionally `reference/connections.yml`
(`app53150kaliszgr425-1` ↔ `app53170koningr145-1` ↔ `app53150kaliszgr424-1`).
No `reference/people.yml` entry exists for either Mierzewski.

**Confidence.** High on the quoted texts. That the "Maciejem Mierzewskim" of
the 13 September 1775 sitting list is the "Maciej Leszczyc Mierzewski" who
signs Gr.425 is Claude's identification (same rare surname, same commission);
no document joins the two records explicitly. The kinship between Antoni and
Maciej is stated by no source; the Gr.424 about page says only "bears the same
name and arms". Lower priority than f023–f027.

**Status.** Candidate.

### From `app53150kaliszgr425` (Kalisz Gr.425, the five commissioners' adjournment, 28 September 1776)

#### f029 — Stefan Leszczyc Zielonacki, first of the five commissioners of 28 September 1776, is the Kalisz land court's deputy judge of 1777, its judge of 1780–82, and (on name and office) the "Chamberlain of Kalisz, Commissioner President" of the 1789 tenth-groschen commission in the 1790–91 visitation

**Finding.** Stefan Leszczyc Zielonacki, deputy judge of the Kalisz land
court, who signs first the adjournment of 28 September 1776, is the
same-named Kalisz land-court officer through the next fifteen years: the
deputy judge who with the judge Franciszek Wierusz Walknowski and the notary
Franciszek Ksawery Mikorski held the Kalisz land court's sitting at Konin on
20 October 1777 (already the project's own link, `app536046`); the "Stefan
Zielonacki, Deputy Judge" of the Kalisz Land Court cited in Prusimski's royal
citation before the Crown Tribunal at Piotrków (dated there on the Saturday
after Reminiscere Sunday 1778, reported at Konin on 30 March 1778); the
"Stefan Zielonacki, judge of the Kalisz land court" who in 1780 with Stanisław
Chełmski obtained a Tribunal citation against the Prusimskis and Bogdańskis,
and who in 1781 himself cited Antoni Prusimski before the Tribunal for 21,000
złoty and the goods taken at Trąbczyn; and a "Stefan Leszczyc Zielonacki,
Land Judge" addressed in a royal citation given at Piotrków on the Monday
after St Bartholomew 1782 and entered at Konin on 21 September 1782. After the
visitation's income tables given in 1789 (30 July Trąbczyn, 31 July Zagórów)
stand the signatures "Stefan Zielonacki, Commissioner President" (Trąbczyn)
and "Stefan Zielonacki, Chamberlain of Kalisz, Commissioner President, in his
own hand" (Zagórów) — a name and Kalisz office that no other holding before
this sweep had connected with the court's judge.

**Documents.** `app53150kaliszgr425-1` (units/app53150kaliszgr425/corpus.txt
line 6: "Stefan Leszczyc Zielonacki Podsędek Ziemski Kaliski Kommissarz manu
propria"; translation line 26). `app536046-001` and notes (the 20 October 1777
bench: "Franciszek Wierusz Walknowski, judge, Stefan Leszczyc Zielonacki,
deputy judge, and Franciszek Ksawery Mikorski, notary, of the land of Kalisz";
notes line 52; about line 21). `app53170koningr117-002`
(units/app53170koningr117/corpus.txt line 10; translation: "Franciszek Wierusz
Walknowski, Judge; Stefan Zielonacki, Deputy Judge; and Xawery Mikorski,
Notary of the Kalisz Land Court"; summary, 30 March 1778).
`app53170koningr118-001`, `-002`, `-009` (units/app53170koningr118/corpus.txt
lines 3–4, 7–8; summaries: 1780–81, Stefan Zielonacki, judge of the Kalisz
land court, with Chełmski and alone). `app53170koningr150-001`
(units/app53170koningr150/corpus.txt lines 11–12; translation line 12: "at
Piotrków on 9 April 1781, Stefan Zielonacki, judge of the land court at
Kalisz, cites Antoni Prusimski ... 21,000 złoty"). `app53170koningr118-023`
(units/app53170koningr118/corpus.txt line 128: "Magnificis Stephano Leszczyć
Zielonacki Judici, Andreae Bogdański Subjudici, Xaverio Mikorski Notario nec
non Ignatio Rapacki Camerario ... Terrestribus Calissien[sibus]"; the Konin
entry of 21 September 1782 in intake/translation/doc23.yml; the citation's
Piotrków date of Monday after St Bartholomew 1782 at its end). `adwl85-001`
(units/adwl85/corpus.txt line 112: "Stefan Zielonacki, Kom. Prezyd:"; the
Trąbczyn table given 30 July 1789; site/_data/translations/adwl85-001.yml:
"Stefan Zielonacki, Commissioner President"). `adwl85-002`
(units/adwl85/corpus.txt line 262: "Stefan Zielonacki Podkomorzy Kaliski Kom:
Prez: mpp."; the Zagórów table of 31 July 1789;
site/_data/translations/adwl85-002.yml: "Stefan Zielonacki, Chamberlain of
Kalisz, Commissioner President, in his own hand").

**Belongs to.** a new `reference/connections.yml` connection running from
`app53150kaliszgr425-1` through `app536046-001`, `app53170koningr117-002`,
`app53170koningr118-001`/`-002`/`-009`/`-023`, `app53170koningr150-001` to
`adwl85-001`/`-002` (or an extension of the existing `zielonacki-grab-1781`
connection, which names only Gr.150 and Gr.118); an entry in
`reference/people.yml` for Stefan Leszczyc Zielonacki (none exists today); the
`prusimski-boundary` era essay (which names no Zielonacki); notes in the about
pages of Gr.117, Gr.118, Gr.150 and in `units/adwl85/notes.md`.

**Identifications.** High for the 1776–1782 chain: identical name and Kalisz
land court office, the offices rising in order (podsędek / deputy judge
1776–78, judge 1780–82), "Leszczyc" in the 1776 signature and the 1782
citation, and the same cause; the 20 October 1777 link is already the
project's own. The 1789 appointment ("Chamberlain of Kalisz, Commissioner
President") is Claude's inference from the name and the Kalisz office alone;
no document joins 1781/82 to 1789. Caution: the 1775 record's sitting list
names a "Zielonacki komornik ziemski kaliski" who is "a Land Court Surveyor
and not a Boundary Surveyor of Kalisz, not being named in the commission
instrument" (units/app53170koningr145, translation note), not Stefan; the
boundary surveyor "Zielonacki" of the 1774 list is the editor's "[uncertain:
Stefan] Zielonacki"; a "Fr Zielonacki" in Konin Gr.116 and the Zielonacki
family of Helena Zielonacka, Chełmski's wife, are tied to Stefan by no source.

**Status.** Candidate.

#### f030 — Four of the five commissioners of 28 September 1776 sat at the 1775 opening, and all five are named in the act of parliament of 1 June 1774 recited in the 1775 decree

**Finding.** Beyond the Maciej Mierzewski of f028, three more of the five who
adjourned the cause on 28 September 1776 stand in the 1775 record among the
commissioners sitting at the opening on 13 September 1775: Tomasz Radoński
(boundary surveyor of Kalisz), Stanisław Jabkowski ("Starost's son of Zgierz")
and Stanisław Trąbczyński (the genealogy's Stanisław Otto-Trąmpczyński); and
all five — Stefan Zielonacki of Kalisz as Deputy Judge included, with
Radoński of Kalisz as Boundary Surveyor — are named in the act of parliament
of 1 June 1774 recited in the 1775 decree among the commissioners appointed.
The 28 September 1776 adjournment was therefore made by men of the 1774/75
commission, not by a new panel.

**Documents.** `app53150kaliszgr425-1` (units/app53150kaliszgr425/corpus.txt
lines 6–10: the five signatures). `app53170koningr145-1` (the sitting list of
13 September 1775, units/app53170koningr145/corpus.txt line 13: "Tomaszem
Radońskiem, Ludwikiem Chmielewskiem komornikami granicznemi kaliskiemi,
Zielonackim komornikiem ziemskiem kaliskiem ... Stanisławem Jabkowskim
starościcem Zgierskim, Maciejem Mierzewskim, Stanisławem Trąpczynskim,
Xawerem Szczanieckiem z strony obojej ... wraz z zasiadającymi komisarzami";
the act of parliament recited at line 19: "Stefana Zielonackiego kaliskiego
Macieja Dąmbskiego ... podsędków ... Radońskiego kaliskiego, Zielonackiego
kaliskiego ... komorników granicznych ... Stanisława Jabkowskiego starościca
Zgierskiego, Xawerego Mikorskiego, Macieja Mierzejewskiego, Stanisława
Trąbczyńskiego, Xawerego Szczanieckiego Pawła Skórzewskiego, naznaczamy";
translation lines 112, 115, 121, 124–125, 192–202, 208;
units/app53170koningr145/about.md: the act entered in the Warsaw court's books
on 1 June 1774). `reference/genealogy.yml` ("a Stanisław Otto-Trąmpczyński
sat on the boundary commission of 1775 and 1776") and
`reference/people_bios.yml` (a Stanisław Otto-Trąmpczyński in 1776 among the
commissioners). `units/app53150kaliszgr425/about.md` ("The five commissioners
of this adjournment are not among those six. One of them, Tomasz Radoński, is
the boundary surveyor whom the other group had made its clerk in 1775").

**Belongs to.** the `prusimski-boundary` era essay's 1775 paragraph (and its
1776–77 narrative, which it lacks); `units/app53150kaliszgr425/about.md` and
notes; a `reference/connections.yml` entry `app53150kaliszgr425-1` ↔
`app53170koningr145-1` (neither uid appears in any connection today).

**Identifications.** High on the names and titles as transcribed and
translated. "Stanisław Trąbczyński" (1775) = "Stanisław Otto-Trąmpczyński"
(1776) is the genealogy's own statement; "Maciej Mierzewski" = "Maciej
Leszczyc Mierzewski" is f028's; "Stanisław Jabkowski, Starost's son of Zgierz"
= "Stanisław Jabłkowski" rests on the same rare name and the same commission
(Claude's identification, high); "Stefan Zielonacki of Kalisz, Deputy Judge"
in the 1774 list matches the 1776 signer's own "Podsędek Ziemski Kaliski".
Caution: the sitting list's "Zielonacki, komornik ziemski kaliski" is not
Stefan (translation note, "not being named in the commission instrument");
do not count him among the 1775 sitters on the surname alone.

**Status.** Candidate.

#### f031 — The "term now falling ... by the decree of 13 September of the year before": the only 1775 decree in the edition adjourns to 21 May 1776, not to any September 1776 term

**Finding.** The five commissioners declare on 28 September 1776 that the
cause stands at "the present term falling from the adjournment made, for the
reasons expressed therein, by the Decree issued between those same Parties on
the Thirteenth Day of the Month of September of the preceding year"; the only
1775 decree the edition holds (Konin Gr.145, the Dąmbski bench's) instead
adjourns "the resolution and conclusion of that boundary to the twenty-first
day of May of the coming year 1776" (and leaves the costs to the same term), a
date already past when the five sat; and the 1775 record's date is 13
September 1775, the opening day of a sitting that went on to Friday 15
September, with no separate date at the decree's signatures. Either the five
refer to the other 1775 decree (the commissioners on Chełmski's side, known in
the edition only by report, with no text), or an adjournment after 21 May 1776
is missing from the edition.

**Documents.** `app53150kaliszgr425-1` (units/app53150kaliszgr425/corpus.txt
line 3: "na teraźnieyszym Terminie z Limity przypadaiącym, przez Dekret
między temiz Stronami Dnia Trzynastego Miesiąca Września Roku przeszłego
Zapadłym ..."; site/_data/translations/app53150kaliszgr425-001.yml: the
quotation above; units/app53150kaliszgr425/about.md). `app53170koningr145-1`
(units/app53170koningr145/corpus.txt line 391: "na dzień dwudziesty pierwszy
maja w roku przyszłym tysiącznym siedemsetnym siedemdziesiątym szóstym
przypadający sąd swój odkłada ..."; site/_data/translations/app53170koningr145-001.yml:
"the resolution and conclusion of that boundary to the twenty-first day of
May of the coming year 1776"; line 442: the costs left to the same term;
units/app53170koningr145/about.md: "The rest of the boundary with Biskupice,
and the question of costs, were adjourned to 21 May 1776"; corpus lines 13
and 29: the sitting opened 13 September 1775 and was adjourned to Friday 15
September). The other 1775 decree: units/app53170koningr117/about.md and
site/_data/translations/app53170koningr117-004.yml ("the field decree that
the commissioners brought in on his side gave in 1775");
units/app53170koningr145/about.md ("the court went on sitting in two parts;
the decree is the work of one of them"). No document records a sitting on 21
May 1776 or in September 1776: the Konin entries of 1776 are 16 February
(app53170koningr116-008), 1 July (`-009`) and 5 September (`-010`).

**Belongs to.** `docs/NEEDS_CONFIRMATION.md` (a new entry in the Konin Gr.145
/ Kalisz Gr.425 section); `units/app53150kaliszgr425/about.md`;
`units/app53170koningr145/about.md` or notes; the `prusimski-boundary` era
essay's 1775–77 narrative.

**Confidence.** High on both quoted texts (weekdays: 13 September 1775 was a
Wednesday, 21 May 1776 a Tuesday, 28 September 1776 a Saturday, 30 September
1776 a Monday, 6 January 1777 a Monday; the text names no weekday for 13
September or 21 May). That the missing term is the Chełmski-side decree's, or
a lost further adjournment, is Claude's inference; the edition nowhere says
which of the two 1775 decrees the five cite.

**Status.** Candidate.

#### f032 (weaker) — The one dated witness in the edition of the 1776 Sejm sitting at Warsaw and the Crown Tribunal sitting at Piotrków

**Finding.** The 28 September 1776 adjournment is the one document of the
edition that shows the Ordinary General Sejm in session at Warsaw and the
Crown Tribunal in session at Piotrków in 1776 — "both on account of the
currently sitting Ordinary General Sejm in Warsaw and likewise on account of
the sitting Crown Tribunal in Piotrków, some of us having obligations in
Warsaw and others finding themselves at the said Tribunal with obligations" —
the reason the five could not give final judgment. The era essay names "a law
of 1776" with no date or place, and the timeline has no entry between 13
September 1775 and 30 March 1778 (a gap of two and a half years in this
cause); the act's date (28 September 1776) gives the Sejm's sitting a date.

**Documents.** `app53150kaliszgr425-1` (units/app53150kaliszgr425/corpus.txt
line 3: "Ponieważ tak dla Agituiącego, się Aktualnie Seymu Ordynaryinego
Walnego w Warszawie Jako też dla Sądzącego się Trybunału Koronnego Głównego,
w Piotrkowie ..."; site/_data/translations/app53150kaliszgr425-001.yml: the
quotation above); `site/eras/prusimski-boundary.md` ("A law of 1776 sent
disputes left with two contradictory decrees to the Crown Tribunal");
`site/_data/timeline.yml` (the entry of 13 September 1775, then the next of
30 March 1778); `units/app53170koningr153/about.md` (the law of 1776).

**Belongs to.** the `prusimski-boundary` era essay's 1775–77 paragraph beside
"A law of 1776"; optionally a timeline entry for 1776 (the editor's to-do
list); `units/app53150kaliszgr425/about.md` already says the commissioners
were "kept away by the parliament at Warsaw and the Tribunal at Piotrków",
but the essay and timeline do not.

**Confidence.** High on the words of the act. That the era essay's "law of
1776" was passed at this Sejm is Claude's ordinary-chronology note; neither
the act nor any other edition document says so, nor gives the Sejm's opening
date. Lower priority than f029–f031.

**Status.** Candidate.

### From `app53170koningr114` (Konin Gr.114, the embankment reports of 1767)

#### f033 — The 1767 embankment reports are the messenger's own sight of the flooding the 1775 commission later inspects on the ground and prices at 8,000 złoty

**Finding.** On 22 April and 6 August 1767 the Trąbczyn court messenger Bartłomiej
Szepczyński reported for Antoni Prusimski an embankment at the stawisko that
flooded the Olędry of the Trąbczyn woods ("the meadows of the four ... cannot
be mowed"); in September 1775 the boundary commission, walking Prusimski's
line, came in person "to a dam, not very long, about one hundred łokci, not
very high, and likewise to the stawisko ... upon which is a sluice in the
manner of a small weir" (the stawisko "now dry"), laid the flooding to
Chełmski's "new pond and so great a dam" below the stawisko and to a dam built
on the stawisko (by Chełmski's father or grandfather, "on another's ground",
repeatedly broken by Trąbczyn's predecessors), found the stawisko Trąbczyn's,
and awarded Prusimski "eight thousand Polish złoty" for the flooding damages.
Yet the 1775 court's four sealed inquiries were those of 1728 (stawisko), 1760
(corner), the whole line, and its own of 1775: the 1767 reports were not among
them. (The 1589 suit and the 1728 decree show earlier flooding; the 1767
reports are the messenger's own sight of it.)

**Documents.** `app53170koningr114-001` (units/app53170koningr114/corpus.txt
line 7: "Groblą niedawno w końcu Stawiska Usypaną przez której usypanie Woda
z Stawiska tego płynąca przez Dziedziny Trąmpczyńskie Wstecz Się cofnęła y
Olendrów w Lesiech Trąmpczyńskich Osiadłych z Rolmi Ku Uprawienim
Wymierzwionemi y Łąkamy zalała"; translation: "an embankment recently raised
at the end of the stawisko ... had flooded the olędry settled in the Trąbczyn
woodlands, together with their fields manured for cultivation and their
meadows"). `app53170koningr114-002` (6 August 1767; corpus
line 12: "Groblą w lesie na Stawisku zwanym pod Granicę Dziedzin Łukomskich na
Gruncie Trąmpczyńskim Usypaną ... Iz Łąki Czterach Olęndrów Wspomnionych
Zatopione Kosić Się niedadzą"; translation: "an embankment [grobla] raised in
the woodland at the stawisko known near the boundary of the Łukomia estates,
on Trąbczyn ground ... the meadows of the four aforementioned Olędry, being
flooded, cannot be mowed"). `app53170koningr145-001` (13 September 1775;
units/app53170koningr145/corpus.txt line 92 and translation: "he came to a
dam, not very long, about one hundred łokci, not very high ... upon which is a
sluice in the manner of a small weir ... now dry"; corpus line 93, the "new
pond" and its dam; line 94 and translation: the flooding of "the said stawisko
belonging to Trąbczyn"; line 231 and translation: "the father or grandfather
of the Honourable Chełmski ... first built a dam of clay and then of timber in
the manner of a small weir or sluice in the very middle of the dam ... But the
heirs of Trąbczyn ... resisted and disputed this"; line 397 and translation:
"ordered a weir or rather a dam — on another's ground, in the manner of a
small weir — to be made on that stawisko, several times when it was broken by
Trąbczyn"; corpus lines 406–407 and translation: "the court, fixing no larger
sum than eight thousand Polish złoty for the Honourable Prusimski"; corpus
lines 442–444 and translation: "the court, having sealed four sworn inquiries:
one of 1728 concerning the stawisko, a second of 1760 concerning the corner
mound, a third concerning the entire boundary line ... and a fourth concerning
the transgressions and claims, all conducted in the present year by its
court"; units/app53170koningr145/about.md: "8,000 Polish złoty for timber
felled and ground flooded").

**Belongs to.** the `prusimski-boundary` era essay (its 1767 sentence and its
1775 paragraph, which stop at "the tower" without the stawisko, the dam or the
8,000 złoty); `units/app53170koningr114/about.md` (gives neither the ground
sight of the dam nor the sum); `units/app53170koningr145/about.md` (the 8,000
without the 1767 reports); a `reference/connections.yml` entry
`app53170koningr114-1`/`-2` ↔ `app53170koningr145-1` (no connection names
Gr.114 today); optionally the 1775 timeline entry. Distinct from f018's 6,169
złoty (rent and inn) and f022's 1,000 grzywny (fine for the 1771 delivery).

**Identifications.** High on all quoted words. That the 1775 dam seen "about
one hundred łokci" long with a "sluice in the manner of a small weir" is the
same embankment the 1767 reports describe is Claude's identification, resting
on the same stawisko, the same parties and the 1775 court's own description;
the 1775 record nowhere cites the 1767 reports, and the 1767 "heir of Łukom"
is unnamed (the 1775 decree speaks of Chełmski's "father or grandfather").

**Status.** Candidate.

#### f034 — The same messenger's two 1767 reports disagree on the embankment's age and builders: "lately raised ... in these times" (April) against "raised some years ago ... and now repaired" (August)

**Finding.** Both reports were made by Bartłomiej Szepczyński on Antoni
Prusimski's requisition; in April he stated that an embankment "recently
raised at the end of the stawisko" had been made "in these times by the people
of the neighbouring hereditary estate of the village of Łukom, on the mandate
of the heir of those estates", while in August he and his two noblemen
"received that the said embankment, raised some years ago by the heirs of
Łukomia and now repaired", was at the stawisko on Trąbczyn ground. The 1775
decree sides with the August account's long history — the dam was first built
"of clay and then of timber in the manner of a small weir or sluice in the
very middle of the dam" by Chełmski's father or grandfather and was several
times broken by Trąbczyn's predecessors (the 1728 decree among the acts cited)
— so the April report's "lately raised ... in these times" is the one left
unsupported.

**Documents.** `app53170koningr114-001` (units/app53170koningr114/corpus.txt
line 7: "Groblą niedawno w końcu Stawiska Usypaną ... per Homines Vicinae
Haereditatis Villae Łukom ex Mandato Eorum Bonorum Haeredis his temporibus
facta esse Asseruit"; translation: "an embankment recently raised at the end
of the stawisko"; "done in these times by the people of the neighbouring
hereditary estate of the village of Łukom, on the mandate of the heir of
those estates"). `app53170koningr114-002` (corpus line 14: "aggeremque
praefatum ab annis aliquot per Haeredes Łukomia Sippatum nunc vero reparatum
esse Recepit[?] relationis praesentis virtute"; translation: "received that
the said embankment, raised some years ago by the heirs of Łukomia and now
repaired, by virtue of the present report"). `app53170koningr145-001`
(corpus line 231 and translation: "the father or grandfather of the Honourable
Chełmski ... first built a dam of clay and then of timber in the manner of a
small weir or sluice in the very middle of the dam ... But the heirs of
Trąbczyn ... resisted and disputed this"; corpus line 397 and translation:
"several times when it was broken by Trąbczyn"; units/app536040/notes.md: the
1728 decree cited by the 1775 decree "concerning that same stawisko").

**Belongs to.** `units/app53170koningr114/notes.md` and `about.md` (the about
page sets both versions side by side without a note); the
`prusimski-boundary` era essay's 1767 sentence (which now follows the April
report alone; the timeline's April entry too); `reference/discrepancies.yml`
or `docs/NEEDS_CONFIRMATION.md` if the editor wants it flagged.

**Confidence.** High on the quoted words. Whether "lately raised" (April) is a
slip, a second raising, or the messenger's first information before the August
inspection is not settled by any document; the 1775 account is the court's own
finding, not a ruling on the 1767 reports.

**Status.** Candidate.

#### f035 — Each side's messenger places the stawisko on his own patron's ground: "on Trąbczyn ground" (1767) against "the stawisko lying in the Łukomia pine forest" (1771)

**Finding.** In August 1767 Prusimski's messenger reported the embankment "in
the woodland at the stawisko ... by the boundary of the Łukomia estates, on
Trąbczyn ground"; in December 1771 Chełmski's messenger Nicolaus Krzepczyński
reported arriving "at the fishpond [stawisko] lying in the Łukomia pine
forest" after going "to the estate of Łukomia and the Lusnia pine forest", and
found the embankment dug through with "fourteen [elements] cut with axes —
enclosure elements, posts, sluice gates, and channels — demolished completely,
and the water let out with the fish". The 1775 commission found the stawisko
Trąbczyn's, rejected Chełmski's line "straight through the centre of the
stawisko", and called the dam built "on another's ground"; the 1782 boundary
line was then driven across "the marsh called Stawisko" with thirty-one
stakes.

**Documents.** `app53170koningr114-002` (units/app53170koningr114/corpus.txt
line 12: "na Gruncie Trąmpczyńskim Usypaną"; translation: "on Trąbczyn
ground"). `app53170koningr115-006` (20 December 1771;
units/app53170koningr115/corpus.txt line 29: "Feria Secunda Immediate
praeterita Fundum Bonorum Łukomia et Borrae Lusnie ... Przybywszy do Stawiska
w Boru Łukomskim Leżącego Widzieli Groblą rozkopaną i w niej Szarpali
Czternaście Siekierami przyciętych Pogrodki z Słupami Stawidłami i rynami, do
Szczętu Zniesione i Wodę z rybą wypuszczoną";
site/_data/translations/app53170koningr115-006.yml: "Having arrived at the
fishpond [stawisko] lying in the Łukomia pine forest, they saw an embankment
dug up, and in it, fourteen [elements] cut with axes — enclosure elements,
posts, sluice gates, and channels — demolished completely, and the water let
out with the fish"; summary: "At the pond-ground in the Łukom wood").
`app53170koningr145-001` (corpus line 397 and translation: "on another's
ground"; corpus line 264 and translation: "straight through the centre of the
stawisko ... rejects and sets it aside entirely"; translation: "the said
stawisko belonging to Trąbczyn"). `units/app53170koningr153/about.md`: the
1782 line "drove thirty-one stakes of alder and oak where the line crosses the
marsh called Stawisko".

**Belongs to.** the `prusimski-boundary` era essay (the 1771 sentence says
"the dam of a pond on the disputed ground"; the 1767 sentence says only "an
embankment raised by the people of Łukom"); `units/app53170koningr115/about.md`
and notes (the 1771 report's own placing of the stawisko in the Łukom wood is
not flagged); `units/app53170koningr114/about.md` or notes; a connection
`app53170koningr114-2` ↔ `app53170koningr115-6` ↔ `app53170koningr145-1`.

**Confidence.** High on the quoted words (each is the messenger's own
statement, made at one party's request). No document says which messenger's
placing is right; the 1775 commission's finding and the 1782 line are the
edition's evidence for Trąbczyn, and the discrepancy itself stands recorded.

**Status.** Candidate.

#### f036 (weaker) — A Lipiński in Prusimski's service from 1767 to 1776: witness at the 1767 inspection, the Trąbczyn steward of 1772–73, and Antoni Lipiński among Prusimski's six oath-witnesses of 1775 and his man at Konin in 1776

**Finding.** Stanisław Lipiński is one of the two noble witnesses whom
Szepczyński took with him to the embankment on 18 April 1767; a "noble
Lipiński, steward of Trąbczyn" is named by Chełmski in 1772–73 as the man who
stripped and wrecked the Lusnia inn at Prusimski's order; Antoni Lipiński is
one of Prusimski's six witnesses at the oath on the last Trąbczyn mound in the
1775 decree and, on 16 February 1776, appears before the Konin office with
Mikołaj Ostrowski and the messenger Szepczyński to ask for a copy of a decree
against Prusimski. No document joins these names; the steward's first name is
not given, and that Antoni Lipiński of 1775 is the Antoni Lipiński of 1776 is
Claude's identification (same full name, same party, ten months apart).

**Documents.** `app53170koningr114-001` (units/app53170koningr114/corpus.txt
line 5: "Generosis Stanislao Lipiński et Josepho Rudkowski"; translation
line 13). `app53170koningr115-007` (units/app53170koningr115/corpus.txt line
34: "per Nobilem Lipinski Economum Trąmpczyniensem ... de Mandato Magnifici
Antonii de Kolno Prusimski"; site/_data/translations/app53170koningr115-007.yml:
"by the Honourable Lipiński, steward of Trąbczyn ... by the mandate of the
Right Honourable Antoni Prusimski of Kolno"). `app53170koningr145-001`
(units/app53170koningr145/corpus.txt line 334: "tę przysięgę z sześcioma
świadkami ... Józefem Pawłowskim, Antoniem Lipińskim, Stefanem Waliszewskim,
Janem Zdanowskim, Janem Bagińskiem, Piotrem Makowieckiem"; translation:
"Józef Pawłowski, Antoni Lipiński, Stefan Waliszewski, Jan Zdanowski, Jan
Bagiński, and Piotr Makowiecki"). `app53170koningr116-008` (16 February 1776;
units/app53170koningr116/corpus.txt line 47: "Generosi Antonius Lipiński et
Nicolaus Ostrowski habito penes se Provido Bartholomaeo Szepczyński";
translation: "the Right Honourables Antonius Lipiński and Nicolaus Ostrowski,
having with them the Honest Bartholomaeus Szepczyński").

**Belongs to.** `units/app53170koningr114/notes.md` (People) and/or a
`reference/people.yml` note or entry for the Lipińskis (none exists today);
the `prusimski-boundary` era essay only if the editor wants the retainer
thread.

**Confidence.** High on the quoted names; the identification of Antoni
Lipiński across 1775–1776 is Claude's (same name, same party, same court
circle); that the unnamed Trąbczyn steward of 1772–73 is the same man as
either is nowhere stated, and a family relation among the three is not
claimed. Lower priority than f033–f035.

**Status.** Candidate.

### From `app53170koningr115` (Konin Gr.115, the Lusnia register, 1768–1773)

#### f037 — The Lusnia tavern in two opposite accounts: Chełmski's messengers (1771–1773) lay the shooting and the stripping to Prusimski's men, while the 1775 commission found that Chełmski himself rode on the inn, had shots fired through its window and had it set on fire, and sentenced him to the tower for it

**Finding.** In the Konin register of 20 December 1771 Chełmski's court
messenger lays the eight loopholes cut in the innkeeper's cottage and the
three windows "cut down to a single pane and shot through" to Prusimski's
"licentious subordinate men, by the mandate and command of" Prusimski, and in
1772–1773 Chełmski's messenger twice reports the Lusnia inn stripped and
wrecked by Prusimski's steward Lipiński and others; yet the boundary
commission of 1775, sitting on the same tavern, found that Chełmski himself
"having received the olędry and the inn through the delivery of possession",
when "Prusimski ... had settled his own people in that inn", rode upon it in
person "with several dozen men armed with firearms", "at once ordered shooting
through the window into the inn" (a nobleman Krzeczkowski "had his heel shot
off") "and moreover the inn was set on fire", and sentenced Chełmski to two
weeks in the tower of the Konin municipal court and 300 grzywny for "the
unlawful use of firearms". The same tavern — the "cottage erected for the
dispensing of drinks, with a new stable, without a master" that the 1771
delivery handed to Chełmski — thus stands in two opposing accounts, and the
commission's tower sentence rests on the account opposite to that of
Chełmski's own messengers.

**Documents.** `app53170koningr115-006` (20 December 1771;
units/app53170koningr115/corpus.txt line 29: "w Chałupie Kaczmarskiej w
Ścianach na Okół budowia wyciętych Dziur Osm w blochach do przykładnego
Strzelania Okna trzy do jednej Szyby wycięte y wystrzelane ... in Trajectione
vero Gazae per Subordinatos Homines Licentiosos Mandato et jussu Magnifici
Prusimski Capitanei Nieszczevensis Die eadem Facta et Illata esse asseruit";
site/_data/translations/app53170koningr115-006.yml: "in the pine forest called
Lusnia, among the olędry, in the innkeeper's cottage, in the walls all around
— eight holes cut in the structural timber for aimed shooting; three windows
cut down to a single pane and shot through"; "concerning the shooting through
of the house, [carried out] by licentious subordinate men, by the mandate and
command of the Right Honourable Prusimski"). `app53170koningr115-005` (same
day; corpus.txt line 25; translation: "during the violent incursion of ...
Prusimski ... and the besieging of the innkeeper's house by armed and lawless
men, on the immediately preceding Monday — the same weapons having been seized
by ... Chełmski"). `app53170koningr115-007` (1 December 1772; corpus.txt line
34: "per Nobilem Lipinski Economum Trąmpczyniensem Radzewski Notatorem
Proventualem Vladarium Custodem Borrarum et Wąchnicki Dictum Famulum Curialem
profunda Nocte de Mandato Magnifici Antonii de Kolno Prusimski ... Violento
modo una cum Mensa et Dolio Cerevisiae Intercepta extracta et ad Bona
Trąmpczyn ... evecta"; translation: "three windows [and] four doors with iron
hinges removed from that same building ... by the Honourable Lipiński, steward
of Trąbczyn; Radzewski, revenue clerk; Władarz, keeper of the pine forests;
and the one called Wąchnicki, manorial servant — deep in the night, by the
mandate of ... Antoni Prusimski ... together with a table and a barrel of
beer"). `app53170koningr115-010` (12 March 1773; corpus.txt line 50: "Karczmie
na Lusniach Piec Okna trzy Drzwi Czworo Nowo przez Wielmożnego Jegomości Pana
Chełmskiego Oporządzone Porąbane Wycięte Komin zrujnowany ... per Nobiles
Lipinski Marzęcki et Alios Sera Nocte Die Vigessima Nona Mensis Januarij";
translation: "At the tavern among the Lusnia [olędry]: the stove, three
windows, four doors — newly repaired and fitted out by ... Lord Chełmski — now
chopped and cut out; the chimney demolished ... by the Honourables Lipiński,
Marzęcki, and others, late at night, on 29 January of the current year").
`app53170koningr145-001` (units/app53170koningr145/corpus.txt line 401;
site/_data/translations/app53170koningr145-001.yml: "the Honourable Chełmski —
having received the olędry and the inn through the delivery of possession ...
when the Honourable Prusimski ... had settled his own people in that inn, the
Honourable Chełmski ... by force, in person, with several dozen men armed with
firearms of various kinds, having ridden upon that inn — at once ordered
shooting through the window into the inn; and a nobleman, the Honourable
Krzeczkowski, was very nearly killed, and had his heel shot off; and moreover
the inn was set on fire"; "shall take his seat in the tower of the Konin
municipal court twelve weeks from the time of the present decree ... for the
unlawful use of firearms three hundred grzywny — to the Honourable
Prusimski"). `app53150kaliszgr414-001` (delivery of 4 November 1771;
translation: "a cottage erected for the dispensing of drinks, with a new
stable, without a master"); `app53170koningr145/corpus.txt` line 243: the inn
with its stable built by the Trąbczyn heirs and belonging to Trąbczyn from of
old.

**Belongs to.** the `prusimski-boundary` era essay (it tells the December 1771
report and the tower sentence without saying they concern the same tavern and
are opposite accounts); `units/app53170koningr115/about.md` and `notes.md`;
`units/app53170koningr145/about.md` (its tower paragraph gives the 300 grzywny
without the 1771 reports); a connection `app53170koningr115-5`/`-6`/`-7`/`-10`
↔ `app53170koningr145-1`; `reference/discrepancies.yml` or
`docs/NEEDS_CONFIRMATION.md` if the editor wants the discrepancy flagged;
`site/_places/lusnie-oledry.md`.

**Identifications.** High on every quoted word. That the 1775 "inn on the
highway" is the Lusnia tavern received with the olędry in the delivery of 4
November 1771 is Claude's identification, resting on the 1775 record's "having
received the olędry and the inn through the delivery of possession", the
delivery's "cottage erected for the dispensing of drinks", and the 1775
record's "karczmą z stajnią wjezdną ... do Trąpczyna z dawna ... należące"
(corpus.txt line 243). That the 1775 raid is the same event as the clash of
Monday 16 December 1771 (the 1771 report's "Feria Secunda Immediate
praeterita") is also Claude's inference: the 1775 decree gives no date for the
raid, and the 1771 delivery says the tavern had "no master" while the 1775
finding says Prusimski "had settled his own people in that inn". The 1775 text
is the court's finding on its own sworn inquiries, not a ruling on the 1771
reports. Two separate later strippings are reported from Chełmski's side (28
November 1772 and the night of 29 January 1773), after Chełmski had "newly
repaired" the inn.

**Status.** Candidate.

#### f038 — Podbiele's men on Trąbczyn's meadows in February 1773, and the "Lady Zakrzewska" of Podbiele identified with Franciszka Zakrzewska, wife of the Kalisz land judge, and her son Jan Nepomucen of the 1775 decree

**Finding.** On 25 February 1773 Szepczyński counted on Trąbczyn's meadows
called Kąty "thirty-two alder trunks left [there], from a tree cut down",
which he laid to "men of the Podbiele estate of the Right Honourable
Zakrzewska" (the estate's lady); in the boundary commission of 1775 Prusimski
cited "Franciszka Zakrzewska, wife of the Land Judge of Kalisz, as mother, and
Jan Nepomucen Zakrzewski, her son, heirs of the estates of Podbiel and part of
Szetlew", and his 16 August 1775 citation had been served on "the heirs and
possessors of Łukom, Podbiele and Szetlew". Podbiele is therefore a third
estate cutting on Trąbczyn's ground in the quarrel, two years before the 1775
decree, and its holder is (on estate and title) Franciszka Zakrzewska — whom
the Podbiel place page and gazetteer entry mention only under 1775.

**Documents.** `app53170koningr115-008` (26 February 1773;
units/app53170koningr115/corpus.txt line 41: "Item in Pratis ad haereditatem
Trąmpczyn Spectantibus Kąty vocitatis Truncos Alneos ab arbore Succisso in
Numero Triginta Duos relictos ... tum Homines de Bonis Podbiele Magnificae
Zakrzewska ex Pratis Succissa et Intercepta asserendo se debite vidisse
conspexisse et connumerasse officio praesen~ attestatus est";
site/_data/translations/app53170koningr115-008.yml: "in the meadows pertaining
to the estate of Trąbczyn, called Kąty, thirty-two alder trunks left [there],
from a tree cut down ... [by] men of the Podbiele estate of the Right
Honourable Zakrzewska, cut down and intercepted from the meadows").
`app53170koningr145-001` (units/app53170koningr145/corpus.txt line 35;
site/_data/translations/app53170koningr145-001.yml: "Franciszka Zakrzewska,
wife of the Land Judge of Kalisz, as mother, and Jan Nepomucen Zakrzewski, her
son, heirs of the estates of Podbiel and part of Szetlew"; the 16 August 1775
citation). `app53170koningr116-002` (summary: the citations Prusimski served
on the heirs and possessors of Łukom, Podbiele and Szetlew and on the abbot
and convent of Ląd). `reference/gazetteer/podbiel.yml` and
`site/_places/podbiel.md` (the editor's text: "In 1775, the boundary decree
mentioned Jan Nepomucen Zakrzewski and his mother Franciszka, wife of the land
judge of Kalisz, as holding Podbiel and part of the nearby village of
Szetlew").

**Belongs to.** `units/app53170koningr115/notes.md` (People); a note on
`reference/gazetteer/podbiel.yml` / `site/_places/podbiel.md` beside the
editor's text; the `prusimski-boundary` era essay only if the editor wants the
neighbouring estates' part; optionally `reference/connections.yml`
(`app53170koningr115-008` ↔ `app53170koningr145-001`; 115-8 appears in no
connection today).

**Identifications.** High on both texts. That the unnamed "Magnifica
Zakrzewska" of Podbiele in 1773 is Franciszka Zakrzewska of 1775 is Claude's
identification (same estate Podbiel, a lady holding it, two years apart; the
1773 document gives no first name). Caution: not to be conflated with Kazimierz
Zakrzewski, land judge of Brześć Kujawski, and his sons Nepomucen, Ignacy and
Ludwik by the late Marianna Prusimska, who claimed a share of the Prusimski
uncles' estate in 1781–82 — a different land judge's court and a different
wife (Franciszka against Marianna); no source joins the two households.

**Status.** Candidate.

#### f039 — The Crown Tribunal's Bydgoszcz term of 1768: Chełmski's citation before the Kalisz land court (2 January 1768), the two sides' citations before the Crown Tribunal at Bydgoszcz (17 May 1768), Prusimski's term to quash a condemnation (25 May 1768), and the Tribunal's decree of 4 July 1768

**Finding.** The Konin register opens the boundary cause in 1768 with three
entries now dated: Chełmski's citation of Antoni Prusimski and the successors
of the late Katarzyna Prusimska, born Rozdrażewska, for the Kalisz land court
held at Konin, 2 January 1768; on 17 May 1768 (Tuesday after Exaudi) both
sides cited each other, with the same third parties (the Ląd abbey and Ignacy
Gałecki), before the Crown Tribunal at Bydgoszcz "for the fixing of the
boundary"; on 25 May 1768 Prusimski brought an extract from the Bydgoszcz
municipal court of "the approbation of the term for quashing the condemnation".
The 1775 decree recites the Tribunal's next decree as "the Bydgoszcz Tribunal
decree of Monday after the Feast of the Visitation of the Blessed Virgin Mary
of 1768" (4 July 1768), which overturned the 1767 Poznań default judgment
against Prusimski — so the 1768 Bydgoszcz term, which the era essay and
timeline pass over (the timeline's 1768 entry is the Tracholz transfer of 7
September 1768), has its opening step and its date.

**Documents.** `app53170koningr115-001` (units/app53170koningr115/corpus.txt
line 4; site/_data/translations/app53170koningr115-001.yml: "the report of the
citation issued on the part of ... Stanisław Chełmski against ... Antoni
Prusimski and the successors of the late ... Prusimska, born Rozdrażewska, for
the Kalisz land courts to be held here"; units/app53170koningr115/rulings.yml:
the sitting heading Saturday 2 January 1768). `app53170koningr115-002`
(corpus.txt lines 7–11; translation: "the report of the citation issued on the
part of ... Antoni Prusimski of Kolno, Starost of Niszczewice, against ...
Chełmski, the Żychliński successors, Ignacy Gałecki, Starost of Bydgoszcz,
[...] the Illustrious and Most Reverend Abbot and the venerable Convent of
Ląd, for the courts of the Crown Tribunal at Bydgoszcz, for the fixing of the
boundary"; "the citation on the part of ... Stanisław Chełmski against the Most
Reverend Słowiecki, Abbot, and the Convent of Ląd, the Right Honourables
Prusimski, Gałecki"). `app53170koningr115-003` (corpus.txt lines 14–15;
translation: "an authentic extract drawn from the records of the municipal
court of Bydgoszcz, containing the approbation of the term for quashing the
condemnation, acknowledged by ... Antoni Prusimski ... before the municipal
court records of Bydgoszcz"; rulings.yml: sitting 25 May 1768).
`app53170koningr145-001` (translation: "the second default judgement —
obtained in the Poznań Tribunal on Thursday after the Exaltation of the Holy
Cross of 1767 ... — since that was overturned by the Bydgoszcz Tribunal decree
of Monday after the Feast of the Visitation of the Blessed Virgin Mary of
1768"; "the last Bydgoszcz Tribunal decree of 1768").
`app53150kaliszgr414-001` (translation: "the Tribunal condescension decree ...
on the Monday after the Feast of the Visitation of the Most Glorious Virgin
Mary, in the year of the Lord 1768 ... issued at Bydgoszcz").

**Belongs to.** the `prusimski-boundary` era essay (its 1768 paragraph is the
Tracholz transfer only; the 1775 paragraph says "had won before the Crown
Tribunal" without the 1768 term); a timeline entry for 1768 if the editor
wants one; `reference/connections.yml` (`app53170koningr115-002`/`-003` ↔
`app53150kaliszgr414-001` ↔ `app53170koningr145-001`); `units/app53170koningr115/about.md`
(gives the days without the years of the 1767–1768 Tribunal decrees).

**Identifications.** High on the dates and words (weekdays checked: 2 January
1768 Saturday; Exaudi Sunday 15 May 1768, Tuesday 17 May; 25 May 1768
Wednesday; Visitation 2 July 1768 Saturday, Monday after 4 July 1768). That
the "condemnation" of `app53170koningr115-003` is the 1767 Poznań Tribunal
default judgment which the 1768 Bydgoszcz decree overturned is Claude's
inference (the document names no court or date of the condemnation); the 1775
decree's account is the only one in the edition that joins a 1768 Bydgoszcz
decree to a 1767 default judgment. That the 1768 decree is the "second decree
of the Tribunal of 1768" recited in the 1771 delivery is the delivery's own
phrase.

**Status.** Candidate.

#### f040 (weaker) — Ignacy Gałecki, Starost of Bydgoszcz and heir of Biskupice and Bystrzyca, a party to the boundary cause from 1768 to 1781

**Finding.** Ignacy Gałecki, Starost of Bydgoszcz, is one of the third parties
both Chełmski and Prusimski cited before the Crown Tribunal at Bydgoszcz on 17
May 1768 for the fixing of the boundary; the boundary commission of 1775 names
him "heir of the estates of Biskupice and Bystrzyce deserted lands" and
Prusimski's 1775 citations were served on him; and in 1781 "the former and the
present owner of Biskupice" — Gałecki and Michał Drogosław Skórzewski —
obtained a Tribunal citation at Piotrków against Prusimski. The thread of the
Biskupice neighbour runs from the May 1768 citations through the 1775
commission to the 1781 Tribunal; no `people.yml` entry exists for Gałecki.

**Documents.** `app53170koningr115-002`
(site/_data/translations/app53170koningr115-002.yml: "against the Right
Honourables Chełmski, the Żychliński successors, Ignacy Gałecki, Starost of
Bydgoszcz ... for the courts of the Crown Tribunal at Bydgoszcz, for the
fixing of the boundary"; "against ... Prusimski, Gałecki …"; corpus.txt lines
9, 11). `app53170koningr145-001`
(site/_data/translations/app53170koningr145-001.yml: "Ignacy Gałecki, Starost
of Bydgoszcz, heir of the estates of Biskupice and the deserted lands of
Bystrzyce"; units/app53170koningr145/corpus.txt line 35: "urodzonemu
Ignacemu Gałeckiemu staroście bydgoskiemu dóbr Biskupic i dezerty Bystrzyc").
`app53170koningr118-006` (summary: "In 1781 Ignacy Gałecki, Starost of
Bydgoszcz, and Michał Drogosław Skórzewski, sub-chamberlain of Poznań, the
former and the present owner of Biskupice, an estate bordering Trąbczyn,
obtained a citation before the Crown Tribunal at Piotrków against Antoni
Prusimski").

**Belongs to.** the `prusimski-boundary` era essay (a sentence on the
neighbouring estates); a `reference/people.yml` entry or note for Ignacy
Gałecki (none today); optionally `reference/connections.yml`
(`app53170koningr115-002` ↔ `app53170koningr145-001` ↔ `app53170koningr118-006`).

**Identifications.** High on the quoted words: same name, same office (Starost
of Bydgoszcz), same estate (Biskupice). The 1768 citation calls him "Starost
of Bydgoszcz", the 1775 record "heir of the estates of Biskupice", and the
1781 summary "the former owner of Biskupice"; no document gives his death or
the date he sold Biskupice. Lower priority than f037–f039.

**Status.** Candidate.

#### f041 (weaker) — The Ląd abbey cited by both sides in 1768, and its abbot Słowiecki

**Finding.** In the citations of 17 May 1768 both Prusimski and Chełmski cited
"the Abbot and Convent of Ląd" before the Crown Tribunal at Bydgoszcz —
Prusimski "the Illustrious and Most Reverend Abbot and the venerable Convent
of Ląd", Chełmski "the Most Reverend Słowiecki, Abbot, and the Convent of
Ląd". The Ląd abbey was therefore a party to the boundary cause from 1768,
thirteen years before the collusion charge over Drzewce (1781) and seven years
before the 1775 commission named its abbot "Konstanty Jełowiecki"; the 1768
abbot's name, Słowiecki, is otherwise absent from the edition's texts.

**Documents.** `app53170koningr115-002` (units/app53170koningr115/corpus.txt
lines 9 and 11; site/_data/translations/app53170koningr115-002.yml: "the
Illustrious and Most Reverend Abbot and the venerable Convent of Ląd, for the
courts of the Crown Tribunal at Bydgoszcz"; "the Most Reverend Słowiecki,
Abbot, and the Convent of Ląd"). `app53170koningr145-001`
(site/_data/translations/app53170koningr145-001.yml: "the Most Reverend
Konstanty Jełowiecki, Abbot, and his entire Ląd Convent, heirs of the estates
of Drzewce and of the town of Zagórów"). `app53170koningr118-008`, `-010`
(the 1781 collusion charge and the convent's answer, already f009).

**Belongs to.** a note in `units/app53170koningr115/notes.md`; the
`prusimski-boundary` era essay or the Ląd place material if the editor wants
the abbey's party status in 1768; not a connection on its own (the Ląd chain
is f009's).

**Confidence.** High on the name and the words: the citation calls him "the
Most Reverend Słowiecki, Abbot" with "the Convent of Ląd". No other Słowiecki
occurs in the edition. Lower priority.

**Status.** Candidate.

#### f042 (weaker; extends f036) — Piotr Makowiecki, Szepczyński's noble witness at the felled-tree inspection of 25 February 1773, is one of Prusimski's six oath-witnesses at the last Trąbczyn mound in 1775

**Finding.** In `app53170koningr115-008` (26 February 1773) Szepczyński has
with him "the Honourables Piotr Makowski [Makowiecki] and Świętosław
Bogusławski"; "Piotr Makowiecki" is one of the six witnesses named at
Prusimski's oath on the last mound in the 1775 decree (the list f036 quotes
for Antoni Lipiński: "Józef Pawłowski, Antoni Lipiński, Stefan Waliszewski,
Jan Zdanowski, Jan Bagiński, and Piotr Makowiecki"). The same court circle
around Prusimski's inspections thus spans 1773 to 1775, as f036 showed for the
Lipińskis.

**Documents.** `app53170koningr115-008` (units/app53170koningr115/corpus.txt
line 39: "Generosis Petro Makowiecki et Sventoslao Bogusławski";
site/_data/translations/app53170koningr115-008.yml: "the Honourables Piotr
Makowski and Świętosław Bogusławski"). `app53170koningr145-001`
(units/app53170koningr145/corpus.txt line 334: "z sześcioma świadkami ...
Józefem Pawłowskim, Antoniem Lipińskim, Stefanem Waliszewskim, Janem
Zdanowskim, Janem Bagińskiem, Piotrem Makowieckiem"; the translation as quoted
in f036).

**Belongs to.** `units/app53170koningr114/notes.md` or a note under f036 and
`units/app53170koningr115/notes.md` (People), not the era essay.

**Confidence.** High on the quoted names (same full name, same party, within
two years; the Latin writes "Makowiecki" in 1773 and the Polish "Makowieckiem"
in 1775, the English of 1773 "Makowski" being one letter short). No source says
anything further of him; Świętosław Bogusławski is not identified with the "Mr
Bogusławski, heir of a part of Kurów" of `app53170koningr117-006` (1778).

**Status.** Candidate.

#### f043 (weak) — A working miller at Drzęzgi in March 1773, where the gazetteer's Drzęzgi is a water mill of 1630 and Reymann 1834, and the 1775 decree calls "Trąbczyn Wielki or the deserted [lands] Drzęzgi"

**Finding.** Chełmski's protest of 12 March 1773 names among Prusimski's
alleged raiders "Kazimierz, farm servant of the miller of Drzęzgi" ("Casimiro
Famulo agresti Molendinatoris de Drzęzgi"), so the mill of Drzęzgi was still
worked in 1773; the gazetteer's Drzęzgi entry (the editor's own text) says
only "Water mill which existed south of Maryantów. First mentioned in a 1630
marriage record ... Only one map noted this feature (Reymann 1834)", and the
1775 commission calls the boundary between "Trąbczyn Wielki or the deserted
[lands] Drzęzgi and Biskupice". The document dates the mill's use to 1773; the
difference between a working miller (1773) and "the deserted Drzęzgi" (1775)
is an observation only.

**Documents.** `app53170koningr115-009` (units/app53170koningr115/corpus.txt
line 45: "Cum adscitis eis Casimiro Famulo agresti Molendinatoris de Drzęzgi
Filip Wąchnicki et aliis"; site/_data/translations/app53170koningr115-009.yml:
"together with those recruited to them — Kazimierz, farm servant of the miller
of Drzęzgi, Filip Wąchnicki, and others";
`units/app53170koningr115/notes.md` on "Filip Wąchnicki" possibly "Filio
Wąchnik"). `reference/gazetteer/drzezgi.yml` and `site/_places/drzezgi.md`
(the entry quoted above). `app53170koningr145-001`
(site/_data/translations/app53170koningr145-001.yml: "Trąbczyn Wielki or the
deserted [lands] Drzęzgi"; units/app53170koningr145/corpus.txt line 184:
"Trąpczynem wielkiem sive Drzęzgami dezertą").

**Belongs to.** `reference/gazetteer/drzezgi.yml` / `site/_places/drzezgi.md`
(a note for the editor; the gazetteer text stays as written) and
`units/app53170koningr115/notes.md`.

**Confidence.** Medium: the Latin "Molendinatoris de Drzęzgi" stands in the
editor's transcription and was not flagged as doubtful, but the neighbouring
phrase "Filip Wąchnicki" may be the scan's "Filio Wąchnik", and the case of
"Casimiro Famulo agresti Molendinatoris" permits "the miller's farm servant" as
well as "farm servant of the miller of Drzęzgi". The 1775 "deserta" may
describe the village lands, not the mill.

**Status.** Candidate.

### From `app53170koningr116` (Konin Gr.116, the boundary commission register, 1775–1777)

#### f044 — The extract of the constitution entered at Konin on 14 August 1775 (116-001) is the very filing the 1775 decree recites, which confirms the editor's supplied date for the document

**Finding.** Document 1 of the Konin register, the extract of the constitution
for the commission on Trąbczyn and Łukom "drawn from the Acts of the
Commission and of the Royal Court of Warsaw", entered under the sitting of
Monday 14 August 1775 (p. 77 heading, supplied by the editor on 2026-11-28), is
the same paper the 1775 boundary decree recites in its account of the
proceedings: "Authentically extracted from the Warsaw municipal court records
by extract, and thereafter filed in the Konin municipal court records on
Monday, on the eve of the Feast of the Assumption of the Blessed Virgin Mary in
the present year" (i.e. 14 August 1775). The decree's recital therefore
corroborates the reading of the heading from which the document was dated, and
joins the register's first entry to the decree's own narrative.

**Documents.** `app53170koningr116-001` (units/app53170koningr116/corpus.txt
lines 3–4; site/_data/translations/app53170koningr116-001.yml: "Let there be
seen here the Extract of the enacted Constitution, ordered in respect of the
estate of the goods of Trąbczyn for the purpose of the re-delimitation of the
same goods with the goods of Łukom by the Estates of the Republic — drawn from
the Acts of the Commission and of the Royal Court of Warsaw — enrolled among
the Produced Documents"). Date: units/app53170koningr116/sitting_headings.yml
("Done at Konin on the Monday, on the eve of the feast of the Assumption of the
Most Glorious Virgin Mary into Heaven, namely 14 August 1775");
units/app53170koningr116/notes.md (document 1's heading supplied 2026-11-28).
`app53170koningr145-001` (units/app53170koningr145/corpus.txt line 26;
site/_data/translations/app53170koningr145-001.yml: "Authentically extracted
from the Warsaw municipal court records by extract, and thereafter filed in
the Konin municipal court records on Monday, on the eve of the Feast of the
Assumption of the Blessed Virgin Mary in the present year"; "Read by
Grzegorzewski"; "Done in the Royal Court of Warsaw on Wednesday, the day
before the Feast of the Most Sacred Body of Christ the Lord, namely on 1 June
1774").

**Belongs to.** `reference/connections.yml` (`app53170koningr116-001` ↔
`app53170koningr145-001`; no connection names any uid of this holding today);
a note in `units/app53170koningr116/notes.md` under the dating of document 1;
optionally the `prusimski-boundary` era essay's 1775 paragraph.

**Identifications.** High on the quotation. That the filing recited in the
decree is `app53170koningr116-001` is Claude's identification, resting on the
identical description (extract from the Warsaw court acts of the constitution),
the same court of entry (Konin) and the same day (Monday, the eve of the
Assumption = 14 August 1775; the Assumption fell on a Tuesday that year).
"Read by Grzegorzewski" is the editor's rendering of the decree's "Lectum pro
Grzegorzewski".

**Status.** Candidate.

#### f045 — Piotr Rajewicz, named in the 1775 decree as present at the act and as "advocate for the cause" of Prusimski, protested at Konin on 22 September 1775 that he "in no way had involved himself in the Boundary Act"

**Finding.** On 22 September 1775 Piotr Rajewicz (doc 5) protested at Konin,
declaring "that he in no way had involved himself in the Boundary Act being
conducted between the goods of Łukom and Trąbczyn — yet things were done with
his consent [?]"; yet the 1775 decree's own record names "Piotr Raiewicz"
among those "present at this same act" on 13 September 1775, and says the
president sent "the Honourable Piotr Rajewicz, advocate for the cause of the
Honourable Starost of Niszczewice, with two commissioners" to the disputed
ground on Saturday 16 September 1775. The same man thus stands as the court's
advocate for Prusimski in the decree and as the maker of a protest denying any
part in the act six days later; he is otherwise unknown to the edition.

**Documents.** `app53170koningr116-005` (units/app53170koningr116/corpus.txt
lines 31–33: "N Rajewicz in Vim Diligentiae Manifestatur"; "Videatur hoc Loco
Manifestatio Certa ex re et personali Comparitione N Petri Rajewicz prout se
de nullo modo in Actum Granitialem Inter Bona i Łukom et Trąmpczyn Agitatum
Involverat Cumque Ejus Assensum res Sunt gestae [de?] Diligenter Facta in
Productis"; "Petrus Rajewicz mp";
site/_data/translations/app53170koningr116-005.yml: the quotation above; date:
sitting_headings.yml, "Done at Konin on the Friday, the day after the feast of
Saint Matthew the Apostle and Evangelist, namely 22 September 1775").
`app53170koningr145-001` (units/app53170koningr145/corpus.txt line 15: "Piotra
Raiewicza, Jozefa Pawłowskiego i innych wielu temuż aktowi przytomnych";
site/_data/translations/app53170koningr145-001.yml: "Jan Zdanowski, Piotr
Raiewicz, Józef Pawłowski, and many others present at this same act"; corpus
line 29: "do odwołania tej jurysdykcji urodzonego Piotra Rajewicza defensora
sprawy urodzonego starosty nieszczewickiego z dwiema komisarzami na miejsce
kontrowersji już po południu posłał"; translation: "to adjourn this
jurisdiction he sent the Honourable Piotr Rajewicz, advocate for the cause of
the Honourable Starost of Niszczewice, with two commissioners to the place of
the dispute that afternoon"). units/app53170koningr116/notes.md (the "Cumque"
reading; the editor's reading with its mark of doubt, the check having read
"Citraque Ejus Assensum", without his consent).

**Belongs to.** the `prusimski-boundary` era essay's 1775 paragraph (its "Each
side protested against the other's decree" has no names or dates); a new
`reference/connections.yml` connection `app53170koningr116-005` ↔
`app53170koningr145-001`; `units/app53170koningr116/notes.md` (People), where
Rajewicz is recorded as not indexed; a `reference/people.yml` entry if the
editor wants one (none exists today).

**Identifications.** High on each quoted reading (the spelling varies in the
same decree: "Piotra Raiewicza" in the list of those present and "Piotra
Rajewicza" in the Saturday account, corpus.txt lines 15 and 29). That the
"Piotr Raiewicz"/"Piotr Rajewicz" of the 1775 decree and the "Petrus Rajewicz"
of 116-005 are one man is Claude's identification (same rare name, same
boundary cause, 13–22 September 1775, same court at Konin). The last clause of
the protest is the editor's English with a mark of doubt ("yet things were done
with his consent [?]"), so the extent of his disclaimer is not a settled
reading.

**Status.** Candidate.

#### f046 — The five commissioners who protested at Konin on 22 September 1775 are five of the six signers of the 1775 decree (all but Kazimierz Gurczyński), and their protest dates the rival Chełmski-side act on the ground to on or before 22 September 1775

**Finding.** The protest entered at Konin on 22 September 1775
(`app53170koningr116-003`) is made by Dąmbski "Palatine of Brest-Kuyavia",
Brzeziński "Starost of [Inowrocław]", Dąmbski "Standard-Bearer of
Brest-Kuyavia", Kwilecki and Umiński against Chełmski and "the Most
Illustrious Commissioners engaged on his behalf" "by reason of the Act
performed unilaterally by them on the contested estate of the goods of Łukom
and Trąbczyn"; these are five of the six commissioners who signed the 1775
decree (Ludwik Dąmbski, Brzeziński, Stanisław Dąmbski, Jan Kwilecki, Kajetan
Umiński; the sixth, Kazimierz Gurczyński, does not join). The protest gives a
date on or before 22 September 1775 for the rival Chełmski-side act: the 1775
decree says only that the court sat in two parts, and Chełmski's 1778 protest
dates his own side's decree only to "1775". Chełmski's counter-protest
follows on 9 October 1775 (`app53170koningr116-007`).

**Documents.** `app53170koningr116-003` (units/app53170koningr116/corpus.txt
lines 18–23: "Dąmbski Palatini Bresto Cujavia Brzezinski Capitanei
Junivladislaviensi[?] Dąmbski Vexilliferi Bresto Cujaviae Kwilecki Dapiferi
Vschoven[sis] Umiński Dapiferi Kovale[nsis] contra M Chełmski tum Illustres ex
Parte Ejus Conductos Commissarios Idque ratione Actus Unilateraliter per Eos
in Fundo Controverso Bonorum Łukom et Trąmpczyn Confecti";
site/_data/translations/app53170koningr116-003.yml: the quotation above and
the signatures; sitting_headings.yml: 22 September 1775).
`app53170koningr145-001` (signatures: units/app53170koningr145/corpus.txt
lines 446–451; site/_data/translations/app53170koningr145-001.yml: "Ludwik
Dąmbski, Voivode of Brest Kuyavia, President of the commission ...";
"Brzeziński, Starost of Inowłocław, commissioner ..."; "Stanisław Dąmbski,
Standard-bearer of Brest Kuyavia, commissioner holding the scribal pen ...";
"Jan Kwilecki of Kwilcz, Cup-bearer of Wschów, commissioner ..."; "Kajetan
Umiński, Cup-bearer of Kowal, Deputy Voivode of Brest Kuyavia, commissioner
..."; "Kazimierz Gurczyński, commissioner ..."; about.md: "Six commissioners
signed the decree"). `app53170koningr116-007` (units/app53170koningr116/corpus.txt
lines 40–42; site/_data/translations/app53170koningr116-007.yml: "the Boundary
Commission Act issued between Trąbczyn and Łukom"; sitting_headings.yml: 9
October 1775).

**Belongs to.** the `prusimski-boundary` era essay's 1775 paragraph (add the
dates 22 September and 9 October 1775 and the names), and/or
`units/app53170koningr145/about.md` (the "divided court" account);
`reference/connections.yml` (`app53170koningr116-003` ↔
`app53170koningr145-001`, optionally with `app53170koningr116-007`);
`units/app53170koningr116/notes.md`.

**Identifications.** High on the names, offices and signatures (identical
forenames and offices in the protest's signatures and the decree's signatory
block). That the five protesters are the decree's own signers is Claude's
identification by name; that the "Act performed unilaterally" of 116-003 is the
rival Chełmski-side decision is the holding's own reading. Note the heading of
116-003 itself names no president, while Ludwik Dąmbski signs "as commissioner
and president". The five are NOT the five commissioners of Kalisz Gr.425
(Zielonacki, Radoński, Jabkowski, Trąbczyński, Mierzewski — f030); a caution
against conflation.

**Status.** Candidate.

#### f047 — Prusimski's protest of 22 September 1775 against "the Gliszczyński, possessors of Tomice" names a neighbour party the 1775 decree names: Ignacy Gliszczyński, Starost of Pasierby, heir of Tomice, and his son

**Finding.** Prusimski's protest at Konin of 22 September 1775 is against "the
Right Honourables Gliszczyński, [possessors] of the goods of Tomic, and
Stanisław Chełmski, heir of the goods of Łukomia" "by reason of the boundary
field act, its entanglement, and other circumstances"; the 1775 decree names
the Tomice holder for the same cause — "Ignacy Gliszczyński, Starost of
Pasierby, heir of the estates of Tomice with appurtenances", served with the
citations issued at Żerków on 12 August 1775 — and the citation "against the
aforementioned Honourable Gliszczyński, father and son, heirs of the estates of
Tomice", followed by one against "the surviving [heir] and successors of the
late Honourable Ignacy Gliszczyński". The Tomice/Gliszczyński neighbour thus
runs from Chełmski's citation of 17 May 1768 (against "the heirs and
possessors of Tomice, Drzewce, Trąbczyn, Nowa Wieś") through the 1775
commission, beside the Biskupice/Gałecki thread of f040; no people entry exists
for the Gliszczyńskis.

**Documents.** `app53170koningr116-004` (units/app53170koningr116/corpus.txt
lines 26–28: "M Prusimski contra P P Tomic et Alios Manifestatur"; "... In et
Contra Magnificos Gliszczyński Bonorum Tomic Possessores[?] Stanislaus
Chełmski Bonorum Łukomia Haeredes &c. Idque ratione Actus Campestris
Granitialis Involutionis Aliarumque Circumstantiarum Facta et in Originali
Porrecta in Productis"; "Antoni na Kolnie Prusimski Sta: Nieszczew: mp";
site/_data/translations/app53170koningr116-004.yml; sitting_headings.yml: 22
September 1775). `app53170koningr145-001`
(units/app53170koningr145/corpus.txt line 26: "Ignacemu Gliszczyńskiemu
staroście pasierbowskiemu dóbr Tomic z przyległościami dziedzicom";
site/_data/translations/app53170koningr145-001.yml: "on Ignacy Gliszczyński,
Starost of Pasierby, heir of the estates of Tomice with appurtenances";
"the third, against the aforementioned Honourable Gliszczyński, father and
son, heirs of the estates of Tomice — issued in the Pyzdry municipal court on
the Wednesday following the same feast, that is likewise on 16 August of the
present year ..."; "the fourth, against the surviving [heir] and successors of
the late Honourable Ignacy Gliszczyński, Starost of Pasierby, reviving a lapsed
cause after his death ..."). `app53170koningr115-002`
(units/app53170koningr115/corpus.txt lines 8 and 10;
site/_data/translations/app53170koningr115-002.yml: "On the part of the Right
Honourable Prusimski against the heirs and possessors of Łukom, Drzewce,
Biskupice, Tomice"; "On the part of the Right Honourable Chełmski against the
heirs and possessors of Tomice, Drzewce, Trąbczyn, Nowa Wieś"; 17 May 1768).

**Belongs to.** `units/app53170koningr116/notes.md` (People: the Gliszczyńskis
recorded as not indexed); a `reference/connections.yml` connection
`app53170koningr116-004` ↔ `app53170koningr145-001` ↔ `app53170koningr115-002`;
possibly a `reference/people.yml` note for Ignacy Gliszczyński (none exists);
the `prusimski-boundary` essay only if the editor wants the neighbouring
parties listed.

**Identifications.** High on the quoted words. 116-004 gives no forename
("Gliszczyński Bonorum Tomic Possessores"); identifying him with the decree's
Ignacy Gliszczyński, Starost of Pasierby, heir of Tomice, is Claude's
identification, resting on the surname, the estate (Tomice) and the cause; the
decree's plural "Gliszczyński, father and son" matches the plural of 116-004.
Whether the fourth citation's "late Honourable Ignacy Gliszczyński ... reviving
a lapsed cause after his death" implies Ignacy had died between the 12 August
citation and the later filing is not stated and is not pressed here.

**Status.** Candidate.

#### f048 — 116-002 (16 August 1775) is the register-side record of the same citations the 1775 decree recites in full (five of Prusimski and one of Chełmski, filed at Konin "under one act, that is on 16 August")

**Finding.** On 16 August 1775 the Konin register noted (doc 2) Prusimski's
citations "in and against the [Heirs] and Possessors of the goods of Łukom,
Podbiele, Szetlew, and also the Most Illustrious Most Reverend Abbot and
Convent of Ląd" and Chełmski's citations "against the [Heirs] of Trąbczyn,
Drzewce, Biskupice, for the term of the Boundary Commission"; the 1775 decree
recites the same papers at length: "by the Honourable Prusimski, Starost of
Niszczewice, five [citations]" (the Chełmski brothers; the Ląd convent,
Gałecki, Wężyk, Stadniccy, Skorzewscy, the Zakrzewskis of Podbiel and part of
Szetlew, Jaroszewski, Fulwarski; the Gliszczyńskis of Tomice; the late Ignacy
Gliszczyński's successors; Kurowo and Kurówek) and one "on the side of the
Honourable Stanisław Chełmski ... against the Honourable Antoni Prusimski ...
and ... the Most Reverend Konstanty Jełowiecki, Abbot, and his Ląd Convent
... [and] Ignacy Gałecki", "likewise issued in the Konin municipal court on
Wednesday after the Feast of the Assumption ... that is on 16 August of the
same year". The decree's recital thus confirms the register's short entry and
supplies the full list of the corner neighbours behind it.

**Documents.** `app53170koningr116-002` (units/app53170koningr116/corpus.txt
lines 7–14; site/_data/translations/app53170koningr116-002.yml: the headings
and the quotations above; the Actum line of 16 August 1775).
`app53170koningr145-001`
(units/app53170koningr145/corpus.txt line 26; site/_data/translations/app53170koningr145-001.yml:
"indeed [served] by the Honourable Prusimski, Starost of Niszczewice, five
[citations]:"; the second citation's parties (the Ląd convent, Gałecki, Wężyk,
the Stadniccy, the Skorzewscy, Franciszka Zakrzewska and Jan Nepomucen
Zakrzewski of Podbiel and part of Szetlew, Jaroszewski, the Fulwarski heirs);
"issued in the Konin municipal court on Wednesday after the Feast of the
Assumption of the Blessed Virgin Mary, under one act, that is on 16 August,
extracted authentically from the records"; the third, fourth and fifth
citations; the Chełmski citation against Prusimski, the Ląd convent and
Gałecki, "likewise issued in the Konin municipal court on Wednesday after the
Feast of the Assumption ... that is on 16 August of the same year").

**Belongs to.** `reference/connections.yml` (`app53170koningr116-002` ↔
`app53170koningr145-001`); `units/app53170koningr116/notes.md`. It extends
rather than repeats f038, which quotes 116-002's summary for the
Podbiele/Zakrzewska point only.

**Identifications.** High on the quotations and the shared date (16 August
1775). That the register entry of 16 August 1775 records the citations the
1775 decree recites is Claude's identification, resting on the same day, same
court, same parties and the decree's own phrase "under one act, that is on 16
August". Note the decree's recital lists five Prusimski citations and one
Chełmski citation, while 116-002's headings give one combined Prusimski
heading (cited as three groups) and one Chełmski heading; the count difference
is a summary-form difference, not a contradiction.

**Status.** Candidate.

#### f049 (weaker) — Chełmski had a search for the commission's decree entered at Konin twice in 1776 (1 July and 5 September), left "Vacuum" both times, before the three searches the 1777 decree recites

**Finding.** The Konin register has two headings of Chełmski's searches in
1776: on 1 July 1776, "On behalf of the Right Honourable Chełmski —
Requisition of the issued Commissorial Decree between Trąbczyn and Łukom",
left "Vacuum" and signed "Fr. Zielonacki"; and on 5 September 1776, "On
behalf of the Right Honourable Chełmski — Requisition of the Mandate and Field
Decree issued between the goods of Łukom and Trąbczyn", left "Vacuum" and
signed by Chełmski. The 1777 land court recites three searches by Chełmski
(Kalisz 23 November 1776, Kościan 2 January 1777, Konin 20 October 1777 —
f024/f025); the register shows that two earlier Konin searches had been
announced in 1776 and not carried out, so the search of 20 October 1777 was
the third attempt at that office.

**Documents.** `app53170koningr116-009` (units/app53170koningr116/corpus.txt
lines 53–55: "Pro Parte M Chełmski Decreti Commissorialis in Trąmpczyn et
Łukom Lati Requisitio"; "Vacuum"; "Fr Zielonacki";
site/_data/translations/app53170koningr116-009.yml; sitting_headings.yml:
1 July 1776). `app53170koningr116-010` (corpus.txt lines 58–62; translation
lines 4–13; sitting_headings.yml: 5 September 1776). f024/f025 for the three
searches of the 1777 recital; f031 already notes the three 1776 Konin
entries' dates.

**Belongs to.** `units/app53170koningr116/about.md` (which already says
Chełmski announced searches of his own that were never carried out); a note
with f025's search chain. Not an era-essay matter.

**Confidence.** High on the quoted headings and dates; that these two blank
headings stand in the search sequence of f024–f025 is Claude's observation.
The "Fr. Zielonacki" signature is already f029's caution (not identified with
Stefan Zielonacki) and is not repeated as a finding here.

**Status.** Candidate.

### From `app53170koningr142` (Konin Gr.142, the two Konin copies of the Lusnia delivery, 1771)

#### f050 — The court summoner who proclaimed the 1771 delivery is Chełmski's messenger of 1772–73, and the same man serves Chełmski's citations in 1783

**Finding.** The delivery of 4 November 1771 was proclaimed by "the Honest
Joannes Bykierski of the village of Węgierce", General Sworn Royal Court
Summoner; the same messenger "Joannes Bikierski of Węgierce" (of Węgierki in
1773) filed for Chełmski the reports of the stripped tavern (1 December 1772)
and the wrecked Lusnia settlement (March 1773), and in March 1783 a "Jan
Bekierski of the village of Węgierce", General Royal Court Summoner, served
Chełmski's citations of 10 March 1783. One messenger of the village Węgierce
carried Chełmski's Lusnia acts from the delivery of 1771 to the 1783
citations, a thread from 1771 to 1783 the edition records nowhere.

**Documents.** `app53170koningr142-1`/`-2` (units/app53170koningr142/corpus.txt
lines 14–16, 113–116: "Ministerialis Regni G[e]n[er]alis providi Joannis
Bykierski de Villa Węgierce Authentici et jurati Actum præsentem acclamantis";
translations: "the Honest Joannes Bykierski of the village of Węgierce,
proclaiming the present act"); `app53150kaliszgr414-1` (units/app53150kaliszgr414/corpus.txt
line 3, same). `app53170koningr115-007` (1 December 1772;
units/app53170koningr115/corpus.txt line 34: "personaliter veniens Providus
Joannes Bikierski de Węgierce Ministerialis Regni Generalis Sanus existens
Recognovit"). `app53170koningr115-010` (March 1773; corpus.txt line 50:
"veniens Providus Joannes Bikierski de Węgierki Ministerialis Regni
Generalis"). `app53170koningr119-002` (Konin, March 1783;
units/app53170koningr119/corpus.txt line 10: "personaliter veniens Providus
Joannem Bekierski de Villa Węgierce Ministerialis Regni Generalis Sanus
Recognovit"; intake/translation/doc2.yml: "the Honest Jan Bekierski of the
village of Węgierce, General Royal Court Summoner"; summary: the citation of
10 March 1783). `reference/sources/poznan_cross_reference_map.md` joins only
1771–1773 ("Joannes Bikierski"); units/app53170koningr115/about.md calls
Bikierski "another messenger"; the names are listed as "Not indexed" in the
notes of Gr.115 and Gr.119.

**Belongs to.** `units/app53170koningr142/notes.md`, `units/app53170koningr115/notes.md`
(People), `units/app53170koningr119/notes.md`; a `reference/people.yml` entry or
note for the court summoner (none exists); the connection
`lusnia-delivery-1771` extended (or a new connection naming
`app53170koningr115-7`, `-10`, `app53170koningr119-2`); the
`prusimski-boundary` essay only if the editor wants the messenger thread.

**Identifications.** High on 1771–1773 (same name, village Węgierce, office
Ministerialis Regni Generalis, Chełmski's acts; the source map itself joins
them). The joining of the 1783 "Jan Bekierski" to the 1772–73 Bikierski is
Claude's identification (same name and village, same office, same party); no
document names the 1771 summoner's forename, and the 1783 form "Jan" is the
only forename.

**Status.** Candidate.

#### f051 — The Fulwarski father and son at three of Chełmski's acts (4 November 1771, 16 December 1771, 28 November 1772), and the supplied map's reversed heading

**Finding.** Antoni Fulwarski, "father", and Konstanty Fulwarski, "son", stood
as noble witnesses at the delivery of the Lusnia wood (4 November 1771);
Konstanty Folwarski was the noble witness taken by Chełmski's messenger
Krzepczyński to the demolished embankment and the loopholed tavern (16
December 1771); and Antoni Fulwarski was the noble witness taken by messenger
Bikierski to the violated tavern (28 November 1772). The same father-and-son
family of noble witnesses stands at three of Chełmski's Lusnia acts within
thirteen months. The editor's supplied cross-reference map reverses them in
its heading ("Konstanty Fulwarski / Folwarski (father) and Antoni Fulwarski
(son)") while the act's three copies have "Antonii Parentis et Constantini
Filii" (Antoni father, Konstanty son); the map's own table and note agree with
the documents.

**Documents.** `app53170koningr142-1` (units/app53170koningr142/corpus.txt
lines 11–12: "Caietani Grabski Antonii Parentis et Constan¬tini Filii
Fulwarskie"; translation); `app53170koningr142-2` (lines 111–112: "Antonii
Parentis et Constantini Filii Fulwierskie"); `app53150kaliszgr414-1` (same at
corpus.txt line 3). `app53170koningr115-006` (20 December 1771, Monday before =
16 December; corpus.txt line 29: "habitis Secum duobus Nobilibus Videlicet
Generosis Antonio Wolski et Constantino Folwarski"). `app53170koningr115-007`
(1 December 1772, Saturday before = 28 November; corpus.txt line 34: "habitis
Secum duobus Nobilibus Videlicet Generosi Antonio Fulwarski et Jacobo
Krasnieski"). Supplied map:
`reference/sources/poznan_cross_reference_map.md` line 212 (heading), line 218
(table: "Antoni Fulwarski (father) and Konstanty Fulwarski (son)"), line 220
(note). Caution: the "late Honourable Piotr Fulwarski" whose widow Urszula née
Sławińska held part of Szetlew in 1775 is another Fulwarski; no source joins
the two households.

**Belongs to.** `units/app53170koningr115/notes.md` (People),
`units/app53170koningr142/notes.md`; a note on
`reference/sources/poznan_cross_reference_map.md` (the heading for the
editor); a connection `app53170koningr142-1`/`-2` ↔ `app53150kaliszgr414-1` ↔
`app53170koningr115-6`/`-7` (or the Lusnia chain); the era essay only if the
court circle is wanted.

**Identifications.** High on the names and dates. The identification of the
1771 "Constantino Folwarski" with the Konstanty son of the delivery is the
supplied map's own ("most likely the same son"); that the 1772 "Antonio
Fulwarski" is the Antoni father of the delivery is Claude's (same name, same
party, same settlement, within a year). The reversed heading is a plain
discrepancy of the supplied source against all three copies of the act.

**Status.** Candidate.

#### f052 (weaker) — The Olęder cottages of Kinos, Meller and Betka on the 1775 line, and two of the 1771 twelve; a Kinos of Trąbczyn in 1785

**Finding.** Walking Prusimski's boundary line in September 1775 the
commission's record places a marked mound "between the olędry cottages — to the
right that of the Diligent Kinos and to the left that of the Diligent Meller",
and further on "the cottage of the Diligent Betka, the settler"; Kinos and
Betka/Bedka are two of the twelve Olęders delivered with the Lusnia wood in
1771 (Michał Kinos, Henryk Bedka). The 1775 record is therefore a later
witness of the Olęder settlement's names, with a third cotter (Meller) the
delivery does not name; and on 14 March 1785 "Andrzej Kinos, a subject from
the village of Trąbczyn" (Laboriosus Andreas Kinos de Bonis Villae Trąmpczyn)
appears at Konin with a complaint of assault. Betka is still a Trąbczyn Olęder
name in the 1860 summons.

**Documents.** `app53170koningr145-001` (units/app53170koningr145/corpus.txt
line 171: "między chałupami olenderskiemi wprawą pracowitego Kinosa a wlewo
pracowitego Mellera leżący ... przyszedł do chałupy pracowitego Betki
olędra"; site/_data/translations/app53170koningr145-001.yml: "the olędry
cottages — to the right that of the Diligent Kinos and to the left that of the
Diligent Meller ... the cottage of the Diligent Betka, the settler").
`app53170koningr142-1`/`-2` (corpus.txt: "Michał Kinos, Chenryk Bedka" /
"Michał Kines Chenryk Bedka"; notes.md: Kinos and Kines are one man, Betka
sometimes written Bedka); `app53150kaliszgr414-1` (same). `app53170koningr120-001`
(14 March 1785; units/app53170koningr120/corpus.txt lines 4–5: "Laboriosus
Andraeas Kinos de Trąmpczyn Obduxit ... Laboriosus Andreas Kinos de Bonis
Villae Trąmpczyn"; summary: the 14 March 1785 complaint of wounds).
`literature/chodyla2015/english.md` line 1420 ("the names given in the
commission decree, Kinos and Meller"). The 1860 summons (Betka).

**Belongs to.** `units/app53170koningr145/notes.md`,
`units/app53170koningr120/notes.md`; a note in
`reference/gazetteer/lusnie-oledry.yml` / the place page (the gazetteer text
stays the editor's); optionally `literature/chodyla2015/notes.md`; not the era
essay.

**Identifications.** Medium. The 1775 "Diligent Kinos" and "Diligent Betka"
bear no forename and are not said by anything to be the 1771 Michał Kinos and
Henryk Bedka; the identification rests on surname, the same Olęder settlement
and two years (Claude's). The 1785 Andrzej Kinos is expressly a subject of the
village of Trąbczyn, a different status from the twelve handed to Chełmski in
1771; family relation to the 1771 Kinos is not stated. The 1860 Betka is a like
surname only and is not claimed. Also reported by the Gr.120 sweep (candidate
4), merged here.

**Status.** Candidate.

#### f053 (weaker) — The second Konin copy is subscribed by a second officer of the delivery, a sworn subdelegate of the Kalisz municipal court not named by the 1775 decree

**Finding.** The first Konin copy is signed by Wawrzyniec Wstowski,
"Commissioner of the Voivodeships of Poznań and Kalisz, General Sworn" (as is
the Kalisz original), but the second by "Martinus Starza S[?]arnawski
Commissarius et Subdelegatus Juratus Castrensis Calisiensis" — a commissioner
and sworn subdelegate of the Kalisz municipal court, named nowhere else in the
edition. The 1775 decree recites the delivery as made by Wstowski alone and
fines Chełmski "for himself and for his official" (f022). The second copy adds
a second subscribing officer whom the 1775 record never names.

**Documents.** `app53170koningr142-2` (units/app53170koningr142/corpus.txt
lines 170–171: "Martinus Starza S[?]arnawski Commissarius et Subdelegatus
Juratus Castren[sis] Calisien[sis] m[anu] p[ropria]"; translation: "Marcin
Starza S[?]arnawski, Commissioner and Sworn Subdelegate of the Kalisz
Municipal Court, by his own hand"); `app53170koningr142-1` (corpus.txt lines
86–88: "Laurentius Wstowski Commissarius Palatinatuum Posnanien[sis] et
Calisien[sis] G[e]n[er]alis Juratus manu p[ropria]"). `app53170koningr145-001`
(translation: the delivery "by the Honourable Wawrzyniec Wstowski, Commissioner
of the Poznań and Kalisz voivodeships"; the fine "for himself and for his
official"). `docs/NEEDS_CONFIRMATION.md` (the surname is the editor's
uncertain reading: "S[?]arnawski").

**Belongs to.** `units/app53170koningr142/notes.md` (the about page already
says "each signed by a different commissioner"); the `prusimski-boundary`
essay's 1771 sentence only if the officer is wanted; NOT a connection (already
in `lusnia-delivery-1771`).

**Confidence.** High on the signature and title; the surname is uncertain by
the editor's own mark. That the "official" of the 1775 fine is Wstowski is the
decree's own association (f022). No other person of that name occurs in the
edition.

**Status.** Candidate.

### From `app53170koningr136` (Konin Gr.136, the inspection of Trąbczyn, 1754)

#### f054 — Józef Puchalski, the noble witness of the 1754 forest statement, stands as co-plaintiff with the widow in the 1763 potash suit

**Finding.** At the inspection of 1754 the nobleman Józef Puchalski, with
Kazimierz Świerczewski, signed the statement that the best pines and oaks of
the Trąbczyn woods had been felled; in 1763 the land court at Konin names "the
Honourable Joseph Puchalski, plaintiff" together with the widow Katarzyna
Prusimska against Stanisław Ścibor Chełmski in the potash suit. The same rare
surname and the same patroness nine years apart suggest one man — a neighbour
of the estate who first attested the state of the same woods and then stood
beside the widow in the suit over potash made from the woods. The 1784 decree's
"Puchalski" (Franciszek) is another man of the same name: a 10,000-florin debt
charged on Paweł's share in 1740 and Podbiele given him by Paweł in 1742; no
source joins the two Puchalskis.

**Documents.** `app53170koningr136-1` (units/app53170koningr136/corpus.txt
lines 96–97: "Kazimirz Swierczewski manu propria / Józef Puchalski manu
propria"; line 99: "Nobilibus Generosis Casimiro Swierczewski et Josepho
Puchalski ... ad instantiam ... Magnificae Catharinae de Rozdrazewskie
Prusimska"). `app536045-001` (units/app536045/corpus.txt line 3: "Inter
Magnificam Catharinam de Rozdrazewska Prusimska relicta viduam actricem et
citatam tum Generosum Josephum Puchalski actorem per Generosum Albertum
Zurawski"; translation). `app5320pozgr1181-1` (the other Puchalski: "third ten
thousand florins Polish to the Generous Franciszek Puchalski"; "the donation of
the estates Podbiele, by the Magnificent Paweł Prusimski ... in the year 1742").

**Belongs to.** `units/app536045/notes.md` (Authorities: "the lesser parties"
are today not indexed) and about.md; a `reference/connections.yml` link
`app53170koningr136-1` ↔ `app536045-1`; optionally a `reference/people.yml`
note for the Puchalskis (no entry exists today). Not the era essay.

**Confidence.** High on the quoted names. That the 1754 witness and the 1763
plaintiff are one man is Claude's identification (same rare full name, same
widow, same court, nine years); that Franciszek Puchalski of 1740/1742 is kin
is stated by nothing and is not claimed.

**Status.** Candidate.

#### f055 — What the 1754 inspection covers and what it omits against Paweł Prusimski's share of 1740

**Finding.** The 1784 decree recites the second scheda of the brothers'
division of 1740 — Paweł's — as Trąbczyn, Drzęczew (written "Drzezgow"), the
mill, Osiny, Łazy, Nowawieś, Huta, Oporowo with Oporówka and Kałowo, Podbiele
and Prusinowo; the inspection of 9 July 1754, though made "in all his goods"
for the widow's dower and life interest ("in Bonis eius omnibus"), goes only
over Trąbczyn, Osiny, Łazy, Nowa Wieś, the Olędry, the Huta and the woods, and
names neither the mill, Drzęczew, nor Oporowo, Oporówka, Kałowo, Podbiele and
Prusinowo. For Podbiele the edition has an explanation: the 1784 decree
records that Paweł donated it to Franciszek Puchalski in 1742, so it had left
his hands before 1754 (and in 1773 it was held by the Zakrzewska of f038). The
other omissions the edition does not explain.

**Documents.** `app53170koningr136-1` (corpus.txt line 3: "w Nowej Wsi,
Osinach, Łazach, i Olędrach"; line 99: "in Bonis eius omnibus Dominae
Reformatoriae et advitalitialis ... villas Osiny, Lazy, Nowa Wieś, Olędry i
Chuta"). `app5320pozgr1181-1` (corpus.txt line 59: "secundam [sch?]edam
Bonorum Trąmpczyna Drzezgow Molendini Osiny Łazy Nowawieś Huta Oporowa
sortis Oporowka Kałowa, Podbiele et Prusinowa"; translation: the second scheda
with those estates and the 1742 donation of Podbiele to Franciszek Puchalski);
reference/estate_tree.yml (Paweł's second share).

**Belongs to.** `units/app53170koningr136/notes.md`; the Podbiel gazetteer
entry or its notes (beside the 1775 holder); not a connection on its own.

**Confidence.** High on all quoted words. That the 1742 donation accounts for
Podbiele's absence from the 1754 circuit is Claude's inference; whether the
other places were Paweł's in 1754 is not stated.

**Status.** Candidate.

#### f056 — The 1754 forest statement is an early dated witness of the felling the 1775 commission lays to Chełmski and his father — and it names no party

**Finding.** On 9 July 1754 Świerczewski and Puchalski testified that the
larger half of the better pines had been felled as far as Łomów, the finer
pines picked out to the Biskupice boundary, only leavings left above
Szetlewek toward Łazy and round the Huta "where the finest timber was", and the
oaks likewise except on the Olęder plots; in 1775 the boundary commission found
that Chełmski "and likewise his father" had for several dozen years had timber
felled in the Trąbczyn pine forests "partly to the glassworks, partly for other
building needs" (the Lusnia, Miąsykąt and the pine beside them). The 1754
statement records the depletion twenty-one years before the 1775 finding, and —
unlike the 1767 reports and the 1775 decree — lays it to no one, excepting only
the Olęder plots allotted "long since".

**Documents.** `app53170koningr136-1` (units/app53170koningr136/corpus.txt
line 95: "połowa większa wycięta jest aż ku Łomowu ... poprzebierane są co
piękniejsze sosny aż ku granicom Biskupskim ... nad Szetlejowkiem ku Łazom
same tylko wybirki stoją ... między Hutą gdzie najpiękniejsze drzewo było i tam
powycinane same też wybirki stoją ... gdyż Olędry pozabierali hubami ...
wydzielonymi z dawna każdemu z nich"). `app53170koningr145-001`
(units/app53170koningr145/corpus.txt line 397: "przez lat kilkanaście to do
Huty to na inne potrzeby budynkowe nawycinali"; translation: "for several dozen
years had not a little timber felled — partly to the glassworks, partly for
other building needs"). `reference/gazetteer/huta-trabczynska.yml` (quoting
the 1754 finding).

**Belongs to.** the `prusimski-boundary` era essay (its 1767 sentence and 1775
paragraph give the flooding but not the felling "to the glassworks");
`units/app53170koningr136/notes.md`; optionally `reference/connections.yml`
(`app53170koningr136-1` ↔ `app53170koningr145-1`).

**Confidence.** High on the quoted words. That the 1754 statement refers to
the same cutting the 1775 court lays to Chełmski is Claude's inference; the
1754 witness is the widow's, names no culprit, and the 1775 finding is the
court's own.

**Status.** Candidate.

#### f057 (weaker) — The 1754 report of the parish church "too small" and the 1791 visitation's enlargement "when, it cannot be known"

**Finding.** The Kuryer Polski's report of Paweł Prusimski's funeral at
Trąbczyn on 5 December 1754 says the exequies were held on the same day at
Pyzdry, Konin and Kaźmierz "for lack of room in the parish church of
Trąbczyn"; the 1791 visitation of Trąbczyn says the church was "later enlarged
by the noble Lady Prusimska, née Rozdrażewska, the Chamberlain's wife, heiress
(when, it cannot be known)". The 1791 visitors could not date the enlargement
the newspaper of 1754 shows to have been needed. The 1754 inspection itself
shows the church standing then (a cottage "leaning on one side toward the
church", a priest's little house with "Mr Modlibowski" beside it).

**Documents.** newspapers/kuryerpolski1754075/original.md ("dla szczupłości
mieyca w Kościele Parafialnym Trąbczyńskim"); english.md ("for lack of room in
the parish church of Trąbczyn"); `adwl85-001` (translation: "later enlarged by
the noble Lady Prusimska, née Rozdrażewska ... (when, it cannot be known)";
corpus.txt line 40: "(kiedy? wiedzieć nie mozno) rozprzestrzeniony").
`app53170koningr136-1` (corpus.txt lines 44–45: "nahilona jedną stroną ku
kościołowi"; "Hałupa wedle Xiężego Domku w ktorej mieszka JP. Modlibowski").

**Belongs to.** `units/adwl85/notes.md` or the `prusimski-boundary` essay's
Parish section; the Kuryer Polski item's notes already name the visitation
beside the inspection, so only the "lack of room" line is added.

**Confidence.** High on the words. That the enlargement followed this occasion
is Claude's inference only; the visitation's "when, it cannot be known"
stands. Partly on record (Kuryer notes; f017), so listed as weaker.

**Status.** Candidate.

### From `app53170koningr120` (Konin Gr.120, 1785–1786)

#### f058 — "Penes Te remansi": Chełmski's 1786 Tribunal citation says the Tracholz contract stayed with Prusimski, against Prusimski's 1778 plea that the papers lay with his uncle's widow's heirs

**Finding.** In the citation served in October 1786 Chełmski has the Crown
Tribunal require Antoni Prusimski, under oath, to produce "the contract for the
sale of oak woodland, entered into and concluded with the Honourable Joannes
Tracholz", said to have "remaining with you" (Penes Te remansi); in his March
1778 protest Prusimski had said he stood "without the documents — adhering in
the hands of the successors of the late widow of his uncle, vindicated through
a process by the manifestant but not yet recovered", and the 1781/82 Tribunal
citation summoned him with those Rozdrażewski heirs (Teresa Bogdańska, heiress
of Katarzyna Prusimska, of Grab) to the sitting on the ground at Grab for 3
June 1782 to decide the Tracholz sum. The 1786 citation is also the only dated
witness of the Tracholz suit after 1783, and the true source of the words "the
suit was still before the courts in 1786" in the era essay and the timeline
(both cite only the 1777 decree, `app536046-2`).

**Documents.** `app53170koningr120-002` (citation dated Piotrków 2 October
1786, served at Trąbczyn, reported 5 October 1786;
units/app53170koningr120/corpus.txt line 10: "ad Comportationem Specifici
Documenti Scilicet Contractus Intuitu Divenditionis Sylvae quercineae cum
Spectabili Joanne Trachultz Initi et Confecti"; line 12: "Penes Te remansi,
praevio Juramento Stringi"; site/_data/translations/app53170koningr120-002.yml:
"the contract for the sale of oak woodland, entered into and concluded with
the Honourable Joannes Tracholz, remaining with you, the oath having been
administered beforehand, to be bound"). `app53170koningr117-003` (March 1778;
units/app53170koningr117/corpus.txt line 18: "inermis et absque Documentis in
Manibus Succon~m olim Relictae Patrui Sui haerentibus, processuque per
Ma[nifest]antem vindicatis et Eo usque non receptis";
site/_data/translations/app53170koningr117-003.yml: "without the documents —
adhering in the hands of the successors of the late widow of his uncle,
vindicated through a process by the manifestant but not yet recovered").
`app53170koningr117-008` (15 April 1778; translation: "cannot be decided in
any way without the documents to be recovered from the Rozdrażewski
successors"). `app53170koningr118-014` (citation of 26 November 1781;
translation: the Grab sitting of 3 June 1782, the Tracholz sum).
`app536046-002` (the 1777 decree). Era essay lines 46–52; timeline lines 226,
277; connection `tracholz-transfer-and-chelmski-suit` (lines 888–907).

**Belongs to.** the `prusimski-boundary` era essay (its 1786 sentence, and a
source-line for that sentence); the existing connection
`tracholz-transfer-and-chelmski-suit` (add a sentence on where the contract was
said to be); the person pages `tracholz`, `chelmski`, `prusimski`; timeline
notes of 1768/1778.

**Identifications.** High on every quoted word. The 1786 sentence is
Chełmski's own pleading, not a court finding; that it contradicts Prusimski's
1778 plea is Claude's juxtaposition (no document says who held the contract in
1786). "Penes Te remansi" is read as "remaining with you" by the edition's
English.

**Status.** Candidate.

#### f059 — The condescension decrees still "to be carried out" in 1786: the 1777 Trąbczyn order and the 1781/82 Grab order remain unexecuted, and the cause is evoked to the Supreme Instance

**Finding.** The 1786 citation recites that the cause, "not yet decided in the
lesser bench", was carried by two remissions from the Condescensorial Court to
the Plenary Court and from there to the Crown Tribunal on evocation, and it
asks that the Kalisz land court's decrees "designating a condescension to be
carried out" be executed — in October 1786: nine years after the 1777 land
court had fixed a sitting on the ground of Trąbczyn for the Monday after
Laetare Sunday 1778 and four years after the Tribunal's order set the Grab
sitting for 3 June 1782. Issued at Piotrków on 2 October 1786, it is also the
edition's latest dated witness of the Crown Tribunal sitting at Piotrków.

**Documents.** `app53170koningr120-002` (units/app53170koningr120/corpus.txt
line 12: "a Judiciis Condescensoriali ad Judicium plenum, quam deinde a Judicio
Pleno Nostrum ad Judicium Tribunalitium exprocuratae Remissionis ... Causae
nondum in Minori Subsellio decisae ad Judicium Supremae Instantiae Evocationis
... Decreta Terrestria Calissien[sia] in Cadentia Districtus Coninensis lata
... Condescensionem designantia effectuanda disponi ... Datum Petricoviae Die
Secunda Mensis Octobris Anno Domini ... 1786";
site/_data/translations/app53170koningr120-002.yml: the quotation above and
"Given at Piotrków on 2 October in the Year of the Lord 1786").
`app536046-002` (the 1777 order: "Feria 2da post Dominicam Laetare
Quadragesimalem in anno futuro venturam"). `app53170koningr118-014` (the Grab
sitting, 3 June 1782).

**Belongs to.** the `prusimski-boundary` era essay (its 1782–86 narrative and
the 1786 sentence); possibly a timeline entry for 1786 (none exists).

**Identifications.** High on the quoted words. That the "Decreta Terrestria
Calissien[sia] ... Condescensionem designantia" are the 1777 Trąbczyn order
and the 1781/82 Grab order is Claude's identification: the citation names no
decree or date; the 1784 decree recites the Grab sitting of 3 June 1782 as held
("agitatae") on Katarzyna's 40,000 złoty with the Bogdańskis, not on
Zielonacki's 21,000, and no document shows a sitting under the 1777 Trąbczyn
order (see f084). It
overlaps f058 (same citation) but adds the unexecuted orders and the latest
Piotrków dating.

**Status.** Candidate.

#### f060 (weaker) — The 1786 citation is reported as served at Trąbczyn on the day it was given at Piotrków (2 October 1786), three days before its sitting

**Finding.** Sebastian Biegański's report of the sitting of Thursday 5 October
1786 says the citation "Given at Piotrków on 2 October in the Year of the Lord
1786" was placed "in the manor court of the goods of the village of Trąbczyn,
on the table of the heated room ... on the 2nd day of the month and year
expressed in the act above" — the same day as its issue at Piotrków, three days
before the entry; the other Crown Tribunal citations in the edition were
served days or weeks after the date given in them (Gr.119-1: given at Kalisz 10
March 1783, left "on this present day", the sitting of 17 March 1783;
Gr.118-14: given at Piotrków 26 November 1781, left 7 December 1781). The day
of the Piotrków date is blotted on the scan, and `units/app53170koningr120/notes.md`
still reasons from the abandoned date ("the entry is of November or December
1786"), now contradicted by the sitting's heading of 5 October 1786.

**Documents.** `app53170koningr120-002` (corpus.txt line 12: "Datum
Petricoviae Die Secunda Mensis Octobris Anno Domini Millesimo
Septingentesimo Octuagesimo Sexto In Curia Bonorum Villae Trąpczyn Super Mensa
hippercausti praesente Conte Citati Die Secunda Mensis et Anni Actu expressorum
posuisse et Notificato reliquisse"; translation: the passages above);
`units/app53170koningr120/rulings.yml` (sitting 5 October 1786) and
`units/app53170koningr120/sitting_headings.yml`; `units/app53170koningr120/notes.md`
(lines on the blotted day and the stale "November or December 1786" reasoning).
`app53170koningr119-001` (given 10 March 1783, left the same day, sitting 17
March 1783). `app53170koningr118-014` (given 26 November 1781, left 7 December
1781). `app53170koningr117-008` (given Piotrków 1778, left 15 April 1778).

**Belongs to.** `units/app53170koningr120/notes.md` (reconcile the stale line
with the heading date), or `docs/NEEDS_CONFIRMATION.md` if the editor wants
the same-day serving flagged.

**Confidence.** Medium: "Die Secunda" at the Piotrków date is the editor's
reading of a blotted day, and the serving formula may simply repeat the
citation's date rather than state the day of leaving. The comparison of lags
is from the quoted documents (Claude's observation).

**Status.** Candidate.

### From `app53170koningr145` (Konin Gr.145, the boundary decree of 1775)

#### f061 — Benedykt Woronowski: the same sworn surveyor of Prusimski's maps in 1775 and 1782

**Finding.** In 1775 Prusimski brought into the commission a sworn surveyor,
"the Reverend Father Benedykt Woronowski, Doctor of Theology and Philosophy
and actual Professor of Philosophy at the Poznań Academy", who was ordered to
draw the map of both lines, and whose map, signed by the president, the court
gave to Prusimski; in the Crown Tribunal's execution of 1782 (Konin Gr.153)
the court proceeded "to the geometer engaged by the Most Honourable
Prusimski, namely the Most Illustrious and Most Reverend Benedykt Woronowski,
Canon of Łęczyca, by whom the above-mentioned map was drawn" (the 1782 record
also calls him "Canonico Lanciciensi Praeposito Svarządzensi Geomethra Jurato
et Privilegiato"). The same surveyor, engaged by Prusimski in the boundary
cause, made the commission's map of 1775 and the map the Tribunal confirmed in
1782.

**Documents.** `app53170koningr145-1` (units/app53170koningr145/corpus.txt
lines 159, 160, 391; site/_data/translations/app53170koningr145-001.yml: "the
Reverend Father Benedykt Woronowski, Doctor of Theology and Philosophy and
actual Professor of Philosophy at the Poznań Academy"; "the said Most Reverend
Father Woronowski, surveyor"; "the map delineated by the Most Illustrious
Father Surveyor during the present commission ... signed by the Most Honourable
President ... it issues [the map] to the Honourable Prusimski").
`app53170koningr153-1` (units/app53170koningr153/corpus.txt lines 4 and 81:
"Benedicto Woronowski Canonico Lanciciensi Praeposito Svarządzensi Geomethra
Jurato et Privilegiato"; "Benedicto Woronowski Canonico Lanciciensi [Łęczyca]
per quem suprascripta mappa comparata est"; site/_data/translations/app53170koningr153-001.yml:
"Benedykt Woronowski, Canon of Łęczyca, Provost of Swarzędz, sworn and
privileged geometer"; "the geometer engaged by the Most Honourable Prusimski
... by whom the above-mentioned map was drawn"; units/app53170koningr153/about.md:
"The sworn surveyor, Benedykt Woronowski, a canon of Łęczyca, who had made the
map").

**Belongs to.** `reference/connections.yml` (`app53170koningr145-1` ↔
`app53170koningr153-1`); `units/app53170koningr153/notes.md` (Woronowski listed
as not indexed); optionally a `reference/people.yml` entry or note (none
today); the `prusimski-boundary` era essay.

**Identifications.** High on every quoted word. That the 1775 "Reverend Father
Benedykt Woronowski" and the 1782 "Benedykt Woronowski, Canon of Łęczyca" are
one man is Claude's identification: the rare full name, the same office (sworn
surveyor), the same party (engaged by Prusimski), the same cause; the 1782
record expressly says the map was his. The titles differ (Poznań Academy
professor in 1775; canon of Łęczyca and provost of Swarzędz in 1782): recorded,
not treated as a discrepancy.

**Status.** Candidate.

#### f062 — The 1644 default judgments that survive (Konin Gr.36) are not the 1644 decrees the 1775 commission recites

**Finding.** The two 1644 entries of Konin Gr.36 were obtained by Jerzy
Chełmski against the four Trąmpczyński brothers and their mother Anna of
Słończyce at the Konin land court sitting of Monday after the octave of Corpus
Christi 1644 (6 June), for about eighty notches cut in Chełmski's own wood at
Łukom and for about a hundred building trees and three hundred cartloads of
firewood felled there; the 1775 decree, reciting its evidence, gives two
default decrees of the same court and the same day as obtained on behalf of
the Trąpczyński brothers and Anna of Słończyce against Jerzy Chełmski — for
hunting and killing game in the Trąbczyn wood, and for cutting wood for
net-stakes (150 pieces) and other use (100) — and two more same-day decrees
over the Łukomia boundary against Chełmski and others and against the Ląd
convent. The parties are reversed and the subject differs, so the two entries
preserved in Gr.36 are not the decrees the 1775 record cites; the 6 June 1644
sitting evidently produced default decrees in both directions. This answers
the open question in `units/app536036/notes.md` ("whether these two entries
are among the ones it cites has not been worked out").

**Documents.** `app536036-1`, `app536036-2`
(units/app536036/corpus.txt lines 3–4, 9: "Generosus Georgius Chełmsky Actor
Generosos Martinum Albertum Vladislaum et Andream fratres germanos Ottow
Trąmpczyńskich olim Stanislai filiis nec non Annam de Słończyce ... in
arboribus incisiones ad instar signorum granicialium Octuaginta ..."; "in
eisdem sylvis et borris ... arbores varii generis pro aedificiis valentes
praecipue pinaticas Circiter Centum pro foco vero Trecentos Currus ...";
translations; units/app536036/notes.md: the sitting opened 6 June 1644, and the
open question whether these two entries are among those the 1775 decree
cites). `app53170koningr145-1` (units/app53170koningr145/corpus.txt line 57:
"dwa dekreta kontumacjalne ... z strony ... urodzonych Trąpczyńskich i Anny z
Słonczyć Trąpczyńskiej ... na ... Jerzym Chełmskim ... w roku tysiąc sześćset
czterdziestym czwartym w poniedziałek po Oktawie Bożego Ciała"; line 62: the
same-day pair over the Łukomia boundary and against the Ląd convent;
site/_data/translations/app53170koningr145-001.yml: "two default decrees: the
first concerning the hunting and killing of game in the Trąbczyn woodland;
the second concerning the cutting of timber for stakes for nets to the number
of one hundred and fifty pieces, and likewise for other purposes to the number
of one hundred pieces ... obtained on behalf of the above-named Honourables
Trąbczyński and Anna née Słończyc ... against the late Honourable Jerzy
Chełmski ... in 1644 on Monday after the Octave of Corpus Christi"; the
Ląd-convent pair).

**Belongs to.** `units/app536036/notes.md` (the open question answered) and
`about.md`; `units/app53170koningr145/notes.md`;
`reference/connections.yml` (`app536036-1` and `-2` ↔ `app53170koningr145-1`);
optionally the `prusimski-boundary` era essay's account of the 1644 documents.

**Identifications.** High on the quoted texts. That the Gr.36 entries and the
1775-recited decrees come from one sitting rests on the same court, the same
day (6 June 1644), the same families and the same subject of notches/timber;
that they are NOT the same decrees rests on the reversed parties and the
different acts (notches and building timber vs hunting and net-stake wood).
Whether the 1775 clerk reversed the parties in reciting is not asserted.

**Status.** Candidate.

#### f063 — The Poznań sub-chamberlain Michał Skorzewski at the 1775 opening is the Michał Drogosław Skórzewski who by 1781 was the present heir of Biskupice

**Finding.** Among those sitting at the commission's opening on 13 September
1775 is "Michał Skorzewski, Sub-chamberlain of the Poznań Voivodeship" (also
named among the commissioners appointed by the 1774 act as "Michał Skorzewski
of Poznań"), and the editor's own translator's note identifies the
"Sub-chamberlain of Poznań" who in the scribal-pen dispute took Chełmski's
side as Michał Skorzewski; in 1781 "Michał Drogosław Skórzewski,
Sub-chamberlain of Poznań, the present heir of the estate of Biskupice"
obtained with Ignacy Gałecki, the former heir, a Crown Tribunal citation at
Piotrków against Antoni Prusimski (`app53170koningr118-006`). The commissioner
who aligned himself with Chełmski in 1775 was, six years later, the owner of
Biskupice — the neighbouring estate whose boundary with Trąbczyn the 1775
decree left unfinished (adjourned to 21 May 1776) and against whose heir,
Ignacy Gałecki, Prusimski's Biskupice line was drawn in 1775.

**Documents.** `app53170koningr145-1` (units/app53170koningr145/corpus.txt
lines 13, 17, 29: "Michałem Skorzewskiem podkomorzem wojewodę poznańskiego";
"Michała Skorzewskiego Poznańskiego ... podkomorzych"; the pen-dispute
passage; site/_data/translations/app53170koningr145-001.yml: "Michał
Skorzewski, Sub-chamberlain of the Poznań Voivodeship, Knight of the Russian
Order of Saint Anna"; units/app53170koningr145/intake/translation/doc1.yml:
the translator's note, "The Sub-chamberlain (Michał Skorzewski, Poznań
Sub-chamberlain) had been sitting on Chełmski's side throughout the
proceedings, having aligned himself with that faction in the scribal pen
dispute on the Friday"). `app53170koningr118-006` (units/app53170koningr118/corpus.txt
line 27: "Illustris Magnifici Michaelis Drogosław Skorzewski Succamerariuu
Posnaniensis Praesentanei Bonorum Biskupice Haearedum contra Illustrem
Magnificum Antonium Prusimski"; summary: 1781, with Ignacy Gałecki, the former
and present owner of Biskupice).

**Belongs to.** `reference/connections.yml` (`app53170koningr145-1` ↔
`app53170koningr118-006`); the `prusimski-boundary` era essay's 1775 and 1781
paragraphs; `units/app53170koningr145/notes.md`; `reference/people.yml` (no
entry for Skórzewski today).

**Identifications.** High on the words of both texts. That the 1775 "Michał
Skorzewski, Sub-chamberlain of the Poznań Voivodeship" is the 1781 "Michał
Drogosław Skórzewski, Sub-chamberlain of Poznań" is Claude's identification:
the same rare forename, the same office, six years apart; the 1775 record
gives no arms-name. The editor's translator's note already names Skorzewski as
the pen-dispute sub-chamberlain. No kinship is asserted with Paweł Skórzewski,
named in the 1774 act and among Józef Wężyk's successors to Królików.

**Status.** Candidate.

#### f064 (weaker) — The Olędry school: seen by the 1775 commission as "a Lutheran school" with its cemetery, recorded by the 1791 visitation, and still contracted for in 1820

**Finding.** Walking Chełmski's line, the commission of 1775 "came to a sandy
hill on which a Lutheran school stands. Leaving that school on the hill to
the left and taking part of the cemetery beside it on the right ... he showed
his court the boundary line"; the 1791 visitation of Trąbczyn records that
"the dissidents in the estate of the Most Illustrious patron of this church
have a small school in the old and the new Olędry"; and in 1820 the village
board of Tropiczyner Holland (the Trąbczyńskie Stare Olędry, Łazińsk)
contracted with Samuel Adolph as teacher of the colony's school. The school
among the Olęders runs as a witness from 1775 to 1791 to 1820.

**Documents.** `app53170koningr145-1` (units/app53170koningr145/corpus.txt
line 171: "do góry piaszczytej na której stoi szkoła luterska ... a zaś
cmentarza przy niej kawał z prawej strony zabierając";
site/_data/translations/app53170koningr145-001.yml: "he came to a sandy hill
on which a Lutheran school stands ..."). `adwl85-001` (units/adwl85/corpus.txt
line 48: "Dyssydenci w Dobrach JWo Kollatora Kościoła tego na olędrach starych
i nowych maią szkołkę"; site/_data/translations/adwl85-001.yml: "The
dissidents in the estate of the Most Illustrious patron of this church have a
small school in the old and the new Olędry"). `app539680782-1`
(units/app539680782/about.md: "Tropiczyner Holland is the Olęder colony later
called Łazińsk, the Trąbczyńskie Stare Olędry. On 14 March 1820 its village
board ... took on Samuel Adolph ... who had offered to take over their
school"). Chodyła 2015 (cites the 1775 record's Lutheran school and cemetery).

**Belongs to.** the `prusimski-boundary` era essay's Olęder/Trąbczyn section;
a connection `adwl85-1` ↔ `app53170koningr145-1` ↔ `app539680782-1`; the
Łazińsk / Trąbczyńskie Stare Olędry place page and
`units/app539680782/notes.md`. Not a discrepancy.

**Confidence.** High on the quoted words. That the school of 1775 on the
Olędry hill and the "small school in the old and the new Olędry" of 1791 are
the same institution is Claude's inference from the place and the dissenting
character only; the 1791 visitation names no building. The 1820 contract is
for Tropiczyner Holland, identified as the Trąbczyńskie Stare Olędry by the
1820 holding's own page.

**Status.** Candidate.

### From `app53170koningr121` (Konin Gr.121, the seizure in the Trąbczyn wood, 1788)

#### f065 — The 1788 pine wood "never in any dispute" against Chełmski's 1783 citation that the line left "that same pine forest" to Łukom

**Finding.** The 9 June 1788 presentation describes the Trąbczyn pine wood as
"in nulla unquam disputatione haereditatis existentem" ("not subject to any
dispute regarding the hereditary estate at any time"), while Chełmski's
citation of 10 March 1783 pleads "the pine forest line, assigned by the
post-commissorial decree ... as marked on the map, together with the
Hollandry, hereditarily reserved and left as belonging to the estates of Łukom
as the plaintiff's property, and held in the plaintiff's continuous peaceful
possession", from which his men's "oxen, wagons and axes" were taken. The wood
both claim was the disputed ground itself (221 building pines counted on the
left of the 1782 line), so the 1788 clause is Prusimski's side's own formula,
not a fact the record bears out.

**Documents.** `app53170koningr121-001` (units/app53170koningr121/corpus.txt
line 7: "Borram ad Bona Trąmpczyna ... haereditaria spectantem et pertinentem
et in nulla unquam disputatione haereditatis existentem";
site/_data/translations/app53170koningr121-001.yml: "not subject to any
dispute regarding the hereditary estate at any time"; summary: "was never in
dispute"). `app53170koningr119-001` (units/app53170koningr119/corpus.txt line
4; translation: "the pine forest line ... together with the Hollandry,
hereditarily reserved and left as belonging to the estates of Łukom as the
plaintiff's property, and held in the plaintiff's continuous peaceful
possession"; the "oxen, wagons and axes" passage).
`app53170koningr118-027`/`-028` (summaries: the 221 felled building pines on
the left of the line, cut by people from Łukomia and Łomów; "the pine wood on
the left of the line, which belongs to Trąbczyn"). `site/eras/prusimski-boundary.md`
(the June 1788 sentence).

**Belongs to.** the `prusimski-boundary` era essay (June 1788 sentence); a
note in `units/app53170koningr121/about.md`; optionally
`reference/connections.yml` (`app53170koningr121-1` ↔ `app53170koningr119-1` ↔
`app53170koningr118-27`/`-28`); `reference/discrepancies.yml` or
`docs/NEEDS_CONFIRMATION.md` only if the editor wants the pleadings flagged.

**Confidence.** High on the quoted words. That the pine forest "left ... to
the estates of Łukom" (1783) and the "pine wood ... of Trąbczyn" (1788) are
the same wood on the boundary is Claude's identification (both are "the pine
forest" of the 1782 line); both statements are the parties' own pleadings, not
court findings.

**Status.** Candidate.

#### f066 — Trąbczyn forest keepers: named in Chełmski's 1783 citation, Władarz the pine-forest keeper of 1772, and the unnamed keeper who stops Gryndel in 1788

**Finding.** Chełmski's citation of 10 March 1783 names the men charged with
seizing his people's "oxen, wagons and axes" in that pine wood as "the working
men Thomas Fryzyer, Stanisław Lokaj, Jan Wochnicki — keepers of the Trąbczyn
forest — Simon Jachowski — likewise keeper of the Nowa Wieś forest" (arrested
at Prusimski's); the 1788 entry, with no name, has the "Guardian of the
Forests of Trąbczyn" ("Custodem Sylvarum Trąmpczynensium") making the same
kind of interception, of a Łomowo peasant's cart and team. The office runs
from the "keeper of the pine forests" Władarz of 1772 (one of the Trąbczyn men
Chełmski's messenger named as stripping the Lusnia tavern) through the three
keepers named in 1783 to the unnamed keeper of 1788, always against Chełmski's
side.

**Documents.** `app53170koningr119-001` (units/app53170koningr119/corpus.txt
line 4; site/_data/translations/app53170koningr119-001.yml: "the working men
Thomas Fryzyer, Stanisław Lokaj, Jan Wochnicki — keepers of the Trąbczyn
forest — Simon Jachowski — likewise keeper of the Nowa Wieś forest ... who by
the present citation are arrested in your keeping").
`app53170koningr121-001` (corpus.txt line 7: "per Custodem Sylvarum
Trąmpczynensium interceptos"; translation: "intercepted in this very pine
forest by the Guardian of the Forests of Trąbczyn").
`app53170koningr115-007` (corpus.txt line 34: "Vladarium Custodem Borrarum";
translation: "Władarz, keeper of the pine forests").

**Belongs to.** a new `reference/connections.yml` connection
`app53170koningr119-1` ↔ `app53170koningr121-1`; a note in
`units/app53170koningr121/notes.md` (People) and `units/app53170koningr119/notes.md`;
the era essay's 1783/1788 sentences (it names no forest keeper).

**Confidence.** High on the names and offices as transcribed/translated. That
the unnamed 1788 keeper is one of the three named in 1783 (or their successor
in the same office) is the plain reading of the identical office, but no
document joins them by name; "Vladarius" in 1772 may be a title ("włodarz") as
well as the English's "Władarz".

**Status.** Candidate.

#### f067 — Łomowo and Łomów men's building timber from the Trąbczyn pine wood: 221 pines (1782), "only the necessary extraction" (1783), one building tree (1788)

**Finding.** On 7 December 1782 Prusimski's messenger and steward report 221
building pines felled on the left of the new line by "people from Łukomia,
Łomów and other estates of Chełmski's", and in March 1783 Chełmski's citation
says his men entered the pine forest "only for the necessary extraction of
timber"; on 9 June 1788 the Trąbczyn forest keeper catches a peasant of
Łomowo (Chełmski's estate belonging to Łukom) "carting home a felled tree fit
for building". The thread of Łomowo/Łomów men taking building timber out of
the Trąbczyn pine wood runs from the mass felling of 1782 to a single cartload
in 1788.

**Documents.** `app53170koningr118-027`/`-028` (summaries: the 221 felled
building pines, cut on 28 November 1782 by people from Łukomia and Łomów; the
protest against the people sent from Łomów into "the pine wood on the left of
the line, which belongs to Trąbczyn"). `app53170koningr119-001` (translation:
"the oxen, wagons and axes of the plaintiff's men entering that same pine
forest only for the necessary extraction of timber"). `app53170koningr121-001`
(translation: "already transporting from it a cut tree — suitable and fit for
buildings — to the aforementioned estate of Łomowo, to his own home").
`adwl85-002` (the 1791 visitation: "Łukom, Łomów, Myszaków ... the hereditary
property of the noble Lord Stanisław Chełmski").

**Belongs to.** the `prusimski-boundary` era essay (extend the 1788 sentence
to name Łomów's people of 1782); `reference/connections.yml`
(`app53170koningr118-27`/`-28` ↔ `app53170koningr119-1` ↔
`app53170koningr121-1`); a note on `reference/gazetteer/lomow.yml`.

**Confidence.** High on the quotes. That the 1788 tree belongs to the same
dispute and wood as the 1782/1783 timber is Claude's identification (same pine
wood, same estate Łomowo/Łukom, same seizer's office); the 1782 and 1783
statements are each side's own report.

**Status.** Candidate.

#### f068 — The boundary quarrel beyond "through 1783": a Crown Tribunal citation still served at Trąbczyn in September 1784, then the 1788 entry

**Finding.** The era essay says "suits and counter-suits followed through
1783" and jumps to June 1788; but on 15 September 1784 the Trąbczyn
commissioner Leon Maszewski asked the Konin office about "the report of a
citation before the Crown Tribunal at Piotrków, obtained by Stanisław Ścibor
Chełmski ... and taken to Trąbczyn on the Thursday after the Nativity of the
Virgin of that year" (`app53170koningr119-008`). The 1784 citation and the
1788 seizure are the last two acts of the quarrel the record holds before the
1791 visitation; the essay's "through 1783" stops a year early.

**Documents.** `app53170koningr119-008` (summary: the 15 September 1784
inquiry and the citation of 1784; units/app53170koningr119/about.md: its 1784
paragraph). `app53170koningr121-001` (units/app53170koningr121/corpus.txt line
3: "Actum in Conin Die Nona Mensis Junii Anno Domini Millesimo
Septingentesimo Octuagesimo Octavo"). `site/eras/prusimski-boundary.md` (the
"through 1783" sentence and the June 1788 one); the 1788 timeline entry.

**Belongs to.** the `prusimski-boundary` era essay (1782–1788 paragraph);
possibly a timeline note for 1784 (the last prusimski-boundary entry before
1788 is 29 March 1784); `units/app53170koningr121/about.md` ("Related
holdings").

**Confidence.** High on the 1784 words and date. That "through 1783" is meant
to exclude 1784 is an ordinary reading; no document says the quarrel paused or
ended in 1783.

**Status.** Candidate.

#### f069 (weaker) — The 1788 entry's "principal estate of Łukom" as an independent witness for the phrase restored in Gr.119-2

**Finding.** The 1788 entry calls Łomowo "ad Bona Principaliora Łukom ...
spectantibus" ("which belongs to his principal estate of Łukom"); the same
formula stands in Chełmski's citation of 10 March 1783 (`app53170koningr119-002`,
where the first transcription passed it over and it was restored: "ad
Principaliora Bona Łukom Sui Act[oris] haereditt~ spectan~"), and the 1791
visitation of Zagórów lists "Łukom, Łomów, Myszaków" among Chełmski's
hereditary villages. The 1788 clerk's entry is a second witness for the
restored words.

**Documents.** `app53170koningr121-001` (corpus.txt line 5: "ad Bona
Principaliora Łukom"; summary: "which belongs to his principal estate of
Łukom"). `app53170koningr119-002` (corpus.txt line 12: "ad Principaliora Bona
Łukom Sui Act[oris] haereditt~ spectan~"; units/app53170koningr119/intake/changes.yml:
the restored words). `adwl85-002` (the 1791 visitation: "Łukom, Łomów,
Myszaków ... the hereditary property of the noble Lord Stanisław Chełmski").

**Belongs to.** `units/app53170koningr119/notes.md` and
`units/app53170koningr121/notes.md`; no era-essay or connection entry beyond
f066.

**Confidence.** High; textual corroboration only.

**Status.** Candidate.

### From `app53170koningr118` (Konin Gr.118, the register of 1780–1782)

#### f070 — The terse "inspection of the location at the mound" (`118-019`, entered 10 June 1782) is the judicial inspection of 23 February 1782 of the burnt Olęder's ground that the Crown Tribunal's decree recites

**Finding.** On 10 June 1782 the Konin register entered, for Antoni
Prusimski, "Enrollment of a judicial site inspection of the location at the
mound belonging to the hereditary estates of Trąbczyn ... conducted by two
Nobles and a Process Server" (`118-019`), with no date of its own; the Crown
Tribunal's decree of 17 October 1782 (`app53170koningr153-1`) recites "a
judicial inspection made at his request on 23 February at the estate of
Trąbczyn by the Court Summoner and two noblemen and recorded in the Konin
court records on 10 June of the present year" showing "the existence of this
olęder, or his ground by the burning of the same", and names the olęder whose
place was "burned four years previously" as "the olęder Jan". The 1782
decree's recital therefore dates the register's inspection and supplies its
subject (the burnt holding), which the register does not state.

**Documents.** `app53170koningr118-019` (units/app53170koningr118/corpus.txt
lines 94–95: "Pro Parte JM Prusimski Capitanei Nieszczevicen[sis] Loci Visionis
Oblata ... Oblata Visionis Loci busto ad Bona Trąpczyn J Magnifici Antonii
Prusimski ... per Duos Nobiles et Ministerialem ...";
site/_data/translations/app53170koningr118-019.yml; the sitting of Monday 10
June 1782 in rulings.yml). `app53170koningr153-1`
(site/_data/translations/app53170koningr153-001.yml: "by a judicial inspection
made at his request on 23 February at the estate of Trąbczyn by the Court
Summoner and two noblemen and recorded in the Konin court records on 10 June
of the present year, that the existence of this olęder, or his ground by the
burning of the same, is on the side of the Right Honourable Chełmski"; "that
the judicial inspection of the burned farmsteads of the olęder, presented as
evidence, proves nothing"; "the place where the olęder Jan had been at the
time of the 1775 commission and the making of that map — burned four years
previously").

**Belongs to.** `reference/connections.yml` (`app53170koningr118-019` ↔
`app53170koningr153-1`); `units/app53170koningr118/about.md` and notes (the
inspection now dated and explained); the `prusimski-boundary` era essay; a
note in `units/app53170koningr153/notes.md`.

**Identifications.** High on both texts. That the inspection "recorded in the
Konin court records on 10 June" is `118-019` is Claude's identification:
118-019 is the only inspection enrolled on 10 June 1782 (its own sitting), and
"two Nobles and a Process Server" matches "the Court Summoner and two
noblemen". Caution from `units/app53170koningr153/notes.md`: the burnt olęder
is "Hollandus Joannes" (Jan) on leaf 1395 verso; whether Jan's burnt holding
and Martin Hunt's are one place the decree does not say.

**Status.** Candidate.

#### f071 — The four Nowa Wieś labourers under arrest in Chełmski's citation of 1778 (`app53170koningr117-001`) are the same four, "as before ... detained in your keeping", in his citation of 26 November 1781 to the Grab sitting (`118-014`)

**Finding.** Chełmski's royal citation of March 1778 ordered Antoni Prusimski
to produce at the Trąbczyn sitting on the ground "the laboring subjects of
your estates, who by the present citation are placed under arrest in your
keeping, namely: Albert Livoy, Andrzej Rataj, Kazimierz the Keeper, and Albert
the Shepherd of Nowawieś" (`app53170koningr117-001`); his royal citation
dated at Piotrków on 26 November 1781 to the sitting on the ground at Grab
orders the producing of "the labourers Albert Siwy, Andreas Rataj, Casimir
the Keeper, Albert the Shepherd, of Nowa Wieś, and the subjects of you, the
Illustrious Magnificent Prusimski, who, as before, so also by this Citation
are detained at your place, to be decreed to give testimony" (`118-014`).
Three of the four names are identical and the phrase "sicut ante ... apud Te
Arestantur" refers back to the earlier arrest: the same four Nowa Wieś
subjects were held under Chełmski's citation from 1778 to 1782, first to be
produced at Trąbczyn and then to testify at Grab; the fourth name differs
between the two citations ("Livoy" in 1778, "Siwy" in 1781), neither marked
doubtful.

**Documents.** `app53170koningr117-001` (units/app53170koningr117/corpus.txt
line 5: "Laboriosos Albertum Livoy Andream Ratay Casimirum Custodem Albertum
pastorem de Nowawieś de bonis Tuis Subditos qui praesenti Cit[ati]one apud Te
Arestantur Statuas"; site/_data/translations/app53170koningr117-001.yml: the
quotation above). `app53170koningr118-014` (units/app53170koningr118/corpus.txt
line 70: "Statuitionem Laboriosorum Alberti Siwy Andrea Ratay Casimiri
Custodis Alberti Pastoris de Nowawieś Tuorum ... Subditt~ qui sicut ante ita
et praesenti Citatione apud Te Arestantur pro deponendo Testimonio decerni";
site/_data/translations/app53170koningr118-014.yml: the quotation above; the
citation dated at Piotrków 26 November 1781).

**Belongs to.** `reference/connections.yml` (`app53170koningr117-001` ↔
`app53170koningr118-014`; or a sentence added to
`tracholz-transfer-and-chelmski-suit`); `units/app53170koningr117/notes.md`
and `units/app53170koningr118/notes.md`; `docs/NEEDS_CONFIRMATION.md` if the
editor wants the "Livoy" / "Siwy" difference flagged.

**Confidence.** High on both readings. That the "sicut ante" arrest is the
1778 citation is Claude's identification, resting on the words "sicut ante
ita et praesenti Citatione ... Arestantur", the identical village, three
identical names and the same party; 117-1's own text has "praesenti
Cit[ati]one apud Te Arestantur" in the same formula.

**Status.** Candidate.

#### f072 — The 1738 and 1760 Tribunal decrees Prusimski's 1782 citation relies on (`118-024`) are the two the 1784 condescensio recites; the 1784 record adds that the 1760 decree awarded each sister 9,000 złoty

**Finding.** Prusimski's royal citation of 21 September 1782 relies on "the
Tribunal Decree of the Year 1738, at Piotrków, on Tuesday after the Feast of
All Saints, issued between the late Illustrious Jan and Konstancja of the
Prusimski family, Kowalski spouses ... and the Illustrious Antoni, Paweł, and
Stefan Prusimski ... adjudicating against the late Kowalskis in the claimed
succession after the late Illustrious Jan and Bogumił Prusimski who died
without issue" and on "the subsidiary Decree of the Year 1760, likewise at
Piotrków, on Thursday, the eve of the Feast of the Presentation of the Most
Glorious Virgin Mary ... confirming, after the sterile death of the third
brother namely Paweł, the said Decree of 1738 together with other Transactions
and the paternal disposition, and approving it" (`118-024`); the decree of
1784 (`app5320pozgr1181-1`) recites the same two decrees by the same feast-day
dates and adds that the 1760 decree was "still bettered ... by the adjudication
to each female caput of the sum of nine thousand florins Polish". The two agree
on the dates (1 November 1738 was a Saturday, so Tuesday after All Saints = 4
November; the eve of the Presentation 1760 = Thursday 20 November) and differ
only in the brother's name (Bogumił in 1782, Teofil in 1784).

**Documents.** `app53170koningr118-024` (units/app53170koningr118/corpus.txt
line 128: the 1738 decree "Petricovien~ Feria Tertia post Festum Omnium
Sanctorum" against the late Kowalskis "a Successione post ... Joannem et
Bogumillum Prusimskie steriliter demortuos"; the 1760 decree "Feria Quinta
Pridie Festi Praesentationis"; site/_data/translations/app53170koningr118-024.yml).
`app5320pozgr1181-1` (site/_data/translations/app5320pozgr1181-001.yml: the
1738 decree "on the 3rd day after the feast of All Saints in the year 1738"
and the "Jan and Teofil Prusimski, brothers"; "still bettered by the tribunal's
decree of the year 1760, by the adjudication to each female caput of the sum
of nine thousand florins Polish"; the 1760 decree "on the 5th day on the eve
of the feast of the Presentation ... in the year 1760"). `site/eras/prusimski-boundary.md`
(the Succession section names neither decree).

**Belongs to.** `reference/connections.yml` (`app53170koningr118-024` ↔
`app5320pozgr1181-1`); the `prusimski-boundary` era essay's "Succession"
section; notes in both holdings; possibly `reference/people.yml` Tomicki /
Zakrzewski entries (which mention the 1738 decree from the 1784 decree only).

**Identifications.** High on the quoted texts. That the 1738 and 1760 decrees
of the 1782 citation are the two the 1784 condescensio recites is Claude's
identification, resting on the identical court (Piotrków), the identical
feast-day dates, and the same parties. One difference of title: 118-024 has
Ignacy Zakrzewski as "Ignatius Camerario Terrestri", the 1784 decree as
"Ignatio Ensifer~ Predec[ensi]"; the edition's people entry keeps "ensifer
[miecznik] of Przedecz" — observation only. 118-024's "paternal disposition of
the late Krzysztof Prusimski" is the "testamentary parental disposition in the
year 1729" of the 1784 recital.

**Status.** Candidate.

#### f073 — The Ląd convent's collusion case ends on 17 October 1782: the convent and Prusimski cite each other in September 1782 (`118-023`, `-025`), and the Tribunal frees the convent, its Poznań manifest of 26 June 1782 withdrawn on 16 October (extends f009)

**Finding.** In September 1782 the Konin register noted Prusimski's citation
of Stanisław Chełmski, Jan Alojzy Orłowski and "Abbot Benedykt Lubstowski and
the whole convent of Ląd" (`118-023`) and the Ląd Convent's citation of
Prusimski (`118-025`); the Crown Tribunal's decree of 17 October 1782
(`app53170koningr153-1`) recites those very cross-citations and then frees the
Ląd Convent from the penalty Prusimski claimed for its "manifest of
accusation", finding that the manifest "made before the records of the Poznań
Municipal Court on Wednesday after the Feast of the Nativity of Saint John the
Baptist, namely 26 June of the present year, by the Reverend Brother
Thesselinus Małachowski attests only a certain diligence and does not accuse
the same Tribunal decree" and that its withdrawal "on the 16th of the present
month by the Honourable Ignacy Gzowski in the name of the same convent" was
set forth; so the collusion charge of November 1781 (`118-008`) and the
convent's January 1782 citation (`118-010`) are closed in the convent's
favour. "Thesselinus Małachowski" is the Father Tesselin Malechowski,
administrator of Ląd, of `118-008`.

**Documents.** `site/_data/translations/app53170koningr118-023.yml` and
`-025.yml` (the September 1782 citations).
`site/_data/translations/app53170koningr153-001.yml`: the citations of
Prusimski against Chełmski, Orławski and "Benedykt Lubstowski, Abbot of the
Ląd Convent ... and the entire [convent]"; the penalties "against the Reverend
Ląd Convent, on account of the manifest lodged against the said decree in the
Poznań municipal court records on Wednesday after the Feast of the Nativity of
Saint John the Baptist in the present year"; and "that same manifest ... on
the 16th of the present month by the Honourable Ignacy Gzowski in the name of
the same convent, is set forth — therefore it declares the same Reverend Ląd
Convent free from the claimed penalty". `app53170koningr118-008`/-010` (f009).

**Belongs to.** `reference/connections.yml` (extend the Ląd chain of f009:
`app5314550221-006` ↔ `app53170koningr145-1` ↔ `118-008`/`-010`/`-023`/`-025`
↔ `app53170koningr153-1`); the `prusimski-boundary` era essay; notes in
`units/app53170koningr118/notes.md` and `units/app53170koningr153/notes.md`.

**Identifications.** High on the quoted words. That the manifest named in
153-1 is the convent's (and its maker Fr Tesselin Małachowski the Malechowski
of 118-008) is Claude's identification of name and office, supported by the
decree naming the convent and the withdrawal by Gzowski "in the name of the
same convent". Nativity of St John 24 June 1782 was a Monday; Wednesday after
= 26 June.

**Status.** Candidate.

#### f074 (weaker; already in the 153 notes, not in connections or the era essay) — `118-011` (18 March 1782) is the enrolment of the 6 March 1782 recovery of the Olęder settlement that the 17 October 1782 decree recites

**Finding.** The Konin register's entry of 18 March 1782, "Enrollment of a
Condescensorial Decree concerning the Olęder [settlement] belonging to the
estate of Trąbczyn, issued between ... Prusimski ... and ... Chełmski"
(`118-011`), is in all probability the act of the "recovery of possession" of
the olędry carried out on 6 March 1782 (Wednesday after Oculi Sunday) and
"registered in the Konin Municipal Court on the 18th of the same month and
year" which the Crown Tribunal's decree of 17 October 1782 recites
(`app53170koningr153-1`). It gives the register's bare entry its subject (the
first recovery of the Olęder settlers, all but Martin Hunt) and its date (6
March 1782).

**Documents.** `app53170koningr118-011` (units/app53170koningr118/corpus.txt
line 54; site/_data/translations/app53170koningr118-011.yml; sitting 18 March
1782 in rulings.yml). `app53170koningr153-1`
(site/_data/translations/app53170koningr153-001.yml: "the recovery of
possession [gap in source] having followed on the 6th of March at the estate
of the olęder"; "the act done at the olęder estate on Wednesday after the
Sunday Oculi of Lent, namely the 6th of March of the present year, registered
in the Konin Municipal Court on the 18th of the same month and year").

**Belongs to.** `reference/connections.yml` (`app53170koningr118-011` ↔
`app53170koningr153-1`); the `prusimski-boundary` era essay's 1782 paragraph;
`units/app53170koningr118/about.md` (says only that a decree on the Olęder
settlement was registered in March 1782).

**Confidence.** High on the texts; the joining of the two is already the
project's own in `units/app53170koningr153/notes.md` ("the first recovery of
the settlers (6 March, entered 18 March 1782): document 11 there"), so it is
offered only as an extension beyond the notes.

**Status.** Candidate.

### From `app53170koningr117` (Konin Gr.117, the register of 1778–1779)

#### f075 — Katarzyna Prusimska, born Rozdrażewska, was dead by the 1766 condescension term (27 January 1766), narrowing the edition's "between 1763 and January 1768"

**Finding.** Prusimski's protest of 15 April 1778 says the cause with
Tracholz had been remitted, "by reason of the connected nature of the matter,
as recently as in the year 1766; the same Honest Tracholz having summoned and
cited the successors of Katarzyna of Rozdrażewo Prusimska, the widowed survivor
of the manifestant uncle, after her death, on that same pretension of his, at
his own term"; his protest of 27 March 1778 says the remission was "designated
with the successors of the widow of his uncle". The land court's decree of 20
October 1777 dates that remitted term to "Monday after Septuagesima Sunday in
the year 1766" (27 January 1766). The sources therefore put her death before
that term, where `reference/genealogy.yml` has only "between 1763 and January
1768" and her bio "dead by 1768".

**Documents.** `app53170koningr117-007` (units/app53170koningr117/corpus.txt
line 41: "adhuc in Anno 1766to remissa fuerat ... Honoratus Tracholz Successores
Catharinae de Rozdrażewskie Prusimska Relictae Viduae Patrui Sui post fata
Ipsius"; site/_data/translations/app53170koningr117-007.yml: the quotation
above). `app53170koningr117-003` (corpus.txt line 18; translation: "remitted by
decree of the Kalisz Land Court to the term of those same condescensions,
designated with the successors of the widow of his uncle").
`app536046-002` (units/app536046/corpus.txt line 9 and translation: "on Monday
after Septuagesima Sunday in the year 1766, a decree of remission of the cause
to a condescension term had intervened between the Honest Jan Tracholz and the
Right Honourable Antoni Prusimski"). `reference/genealogy.yml` (`prusimska-katarzyna`:
`died: "between 1763 and January 1768"`); `reference/people_bios.yml` ("She was
dead by 1768").

**Belongs to.** `reference/genealogy.yml` (`prusimska-katarzyna`: died,
died_source, biography), `reference/people_bios.yml`, the person page
`/people/prusimska-katarzyna/`; `units/app53170koningr117/notes.md` (People).

**Identifications.** High on the words as transcribed. That the 1766 term was
the one appointed "with the successors", and her death before 27 January 1766,
is Claude's reading of 117-007 with 117-003; the 1777 decree's recital names
only Tracholz and Antoni Prusimski; 117-003 gives the successors' designation
without a year.

**Status.** Candidate.

#### f076 — The Kalisz boundary surveyor of the 1775 mounds is "Wojciech Czarnecki" in the 1775 decree and "Albert Czarnecki" in Chełmski's April 1778 protest

**Finding.** The boundary decree of 1775 recites and carries the signature of
"Wojciech Czarnecki, boundary surveyor of the Kalisz palatinate" ("Wojciecha
Czarneckiego komornika granicznego województwa kaliskiego"), whom Prusimski
brought in and who heaped the mounds; Chełmski's second protest of April 1778
names the same officer, in the same act of mound-raising and oath-taking, as
"Albert Czarnecki, Boundary Surveyor of Kalisz" ("Alberto Czarnecki Camerario
Graniciali Calissiensi"), engaged by Prusimski and given by Prusimski's
commissioners the inspection of the line, the raising of the mounds and the
taking of the oath. The two witnesses differ on his forename.

**Documents.** `app53170koningr145-1` (units/app53170koningr145/corpus.txt
line 267: "Wojciecha Czarneckiego komornika granicznego województwa kaliskiego";
line 452: "Wojciech Czarnecki komornik graniczny kaliski ... kopce sypiący
manu propria"; site/_data/translations/app53170koningr145-001.yml: "Wojciech
Czarnecki, Kalisz Boundary Surveyor"; units/app53170koningr145/about.md).
`app53170koningr117-005` (units/app53170koningr117/corpus.txt line 28:
"Magnifico Alberto Czarnecki Camerario Graniciali Calissiensi ... lustrationem
ductus sipationem scopulorum permiserunt";
site/_data/translations/app53170koningr117-005.yml: "entrusted to the
Honourable Albert Czarnecki, Boundary Surveyor of Kalisz — engaged by the
Honourable Prusimski"; units/app53170koningr117/about.md: "Albert Czarnecki,
boundary surveyor of Kalisz"; notes.md: Czarnecki not indexed).

**Belongs to.** `units/app53170koningr117/notes.md` (beside the other readings
left as the editor has them) and `about.md`; `reference/discrepancies.yml` or
`docs/NEEDS_CONFIRMATION.md` if wanted; a note for a Czarnecki person entry
(none exists).

**Confidence.** High on both readings as transcribed. Same man: same office,
same 1775 act, Prusimski the engaging party in both. No document says whether
"Albert" is a slip or a second name.

**Status.** Candidate.

#### f077 — The "three crosses" pine cut at the Trąbczyn–Biskupie boundary in February 1778 stood on the mound the 1775 decree calls Tomal

**Finding.** On 21 February 1778 the Trąbczyn messenger Szepczyński, at the
boundary for Prusimski (report entered in April), deposed that "a pine tree —
grown over several decades on the boundary mound called [uncertain: T]urnata,
dividing Trąbczyn from Biskupice — marked with three crosses or boundary
marks" had been "cut down and taken away in the night-time" by Bogusławski,
heir of part of Kurów. The 1775 boundary decree's survey of Prusimski's line
describes the large corner mound (of three estates: Łazy, Trąbczyn Wielki or
Drzęzgi, Biskupice or Bystrzyce) "called Tomal", with "three crosses newly cut
on three pines, and two old ones — and beside the old mound stands a pine with
a cross, felled". The mound of the 1778 report is very probably the Tomal mound
of 1775; the doubtful name "[T?]urnata" is not the 1775 decree's name.

**Documents.** `app53170koningr117-006` (units/app53170koningr117/corpus.txt
line 33: "na Kopcu [T?]urnata zwanym Granicznym Trąmpczyn od Biskupia
Dzielącym[?] wyrostą trzema Krzyzami czyli znakami Granicznemi oznaczoną ...
przez Im~ Pa~ zas Bogusławskiego z Dobr Czesci Kurowa Dziedzica w nocnym
Czasie sciętą y zabraną"; site/_data/translations/app53170koningr117-006.yml:
the quotation above; notes.md: the doubtful name).
`app53170koningr145-1` (units/app53170koningr145/corpus.txt line 382: "jest
podobny stary kopiec Tomala zwany i intacte zostawiony, przy tym kopcu nowo
usypanym są trzy krzyże na sosnach nowo wycięte, a dwa stare, gdzie też jest
podle starego kopca sośnia z krzyżem ścięta";
site/_data/translations/app53170koningr145-001.yml: the quotation above).

**Belongs to.** `units/app53170koningr117/notes.md` (the "[T?]urnata" reading);
a `reference/connections.yml` entry `app53170koningr117-006` ↔
`app53170koningr145-001`; optionally the era essay's 1778 sentence and the
Drzęzgi / Trąbczyn place material.

**Confidence.** Medium: Claude's identification, on the same boundary
(Trąbczyn–Biskupie), the same kind of mark (three crosses on pines), and the
1775 commission's own record of a felled cross-marked pine there. The names
differ; no document joins them.

**Status.** Candidate.

#### f078 — The sitting on the ground the 1777 land court ordered at Trąbczyn was held, with Stefan Zielonacki as judge, and by 15 April 1778 had sent the cause back to the full Kalisz land court (entered 4 May 1778)

**Finding.** The Kalisz land court's decree of 20 October 1777 ordered a
condescension "to the ground of the estates of Trąbczyn ... for the Monday
after Laetare Sunday ... 1778". The Konin register shows what came of it:
Prusimski's protest of 15 April 1778 is against "Stefan Zielonacki, Deputy
Land Judge of Kalisz, judge of the cause ... both in the full Kalisz Land
Court and at the condescension term on the ground of the estates of Trąbczyn",
and says the sub-judge "improperly made that remission back to himself and the
whole court" at Chełmski's motion; Chełmski's citation served 25 April 1778
cites Prusimski "to the prepared decree of the remission made to the full
court by the Condescension Court at the condescension term at Trąbczyn"; and
the note of 4 May 1778 records that decree brought in for entry. The sitting
was therefore held, its judge being the sub-judge already cited before the
Tribunal, and its act was a remission back to the full court that Prusimski
calls null.

**Documents.** `app53170koningr117-007`
(site/_data/translations/app53170koningr117-007.yml: the quotation and
"improperly made that remission back to himself and the whole court";
units/app53170koningr117/corpus.txt lines 36–41). `app53170koningr117-008`
(translation: "Stefan Zielonacki, Deputy Judge and also judge at the
condescension term of the cause described below"). `app53170koningr117-009`
(translation: "the prepared decree of the remission made to the full court by
the Condescension Court at the condescension term at Trąbczyn").
`app53170koningr117-010` (translation: "Oblata of the remission of the
Condescension Court decree in the estates of Trąbczyn"; units/app53170koningr117/rulings.yml:
sitting 4 May 1778). `app536046-002` (translation: the order of the 1777 land
court; units/app536046/about.md).

**Belongs to.** the `prusimski-boundary` era essay's 1778 paragraph;
`units/app536046/about.md` (add what came of the ordered sitting);
`units/app53170koningr117/about.md` ("After the sitting"); a timeline entry if
wanted.

**Confidence.** High on the four Gr.117 entries; the day of the sitting itself
is given by no document (after 7 March 1778, on or before 15 April 1778). The
Laetare / Invocavit difference between the decree and the citation is already
recorded and is not offered as a finding.

**Status.** Candidate.

### From `app53170koningr153` (Konin Gr.153, the boundary decree's execution, 1782)

#### f079 — The condemnation of 11 September 1780 at Grab outlives the boundary: the Crown Tribunal fines on it in October 1782, and the Kalisz land court at Konin raises it again in October 1783

**Finding.** The Crown Tribunal's decree of 17 October 1782, copied into the
field court's record of 28 November 1782, recites "the condemnation objected
... obtained on 11 September 1780 at the field inspection held at the estate
of Grab ... on the part of ... Chełmski ... against ... Prusimski ... for the
contravention of the Tribunal decree and the production of documents", holds
Prusimski bound to show his standing, and, since he does not, orders him to pay
"fourfold fourteen Polish marks — half to the objecting party and half to the
court — immediately" and admits him to plead. At the Kalisz land court's
sitting at Konin in October 1783 Chełmski raised the same condemnation ("at
the estate of the village of Grab, on Monday after the Feast of the Nativity
of the Blessed Virgin Mary in the year 1780"), and that court again found
Prusimski did not show his right of standing, fined him again (half of the
Starost's court bail to the objecting party, two [marks] to the court),
admitted him, and ordered the sworn examinations on the assault at Smoleniec.
The 1780 condemnation thus lived on after the boundary was marked and drew a
second fine nearly a year later.

**Documents.** `app53170koningr153-1` (units/app53170koningr153/corpus.txt
line 8: "condemnationem die undecima mensis 7bris anno 1780 in condescensionis
in fundo bonorum Grab ... ex parte ... Chełmski ... super ... Prusimski ... in
lucro contraventionem decreto tribunalis comportationisque documentorum
obtentam"; site/_data/translations/app53170koningr153-001.yml: the quotation
above and "shall pay fourfold fourteen Polish marks ... immediately ... and
sentences the same Most Honourable Prusimski to have right of standing, and
orders the parties to proceed to pleading"). `app536047-001`
(units/app536047/corpus.txt line 3: "ad objectam Condemnationem in fundo
Bonorum villae Grab Feria 2da post Festum Nativitatis Beatae Virginis Mariae
anno 1780 ... in lucro contraven~ Decreto Tribunalitio obtentam et publicatam";
site/_data/translations/app536047-001.yml: "regarding the objected
condemnation at the estate of the village of Grab, on Monday after the Feast
of the Nativity of the Blessed Virgin Mary in the year 1780 ... half of the
Starost's Court bail; but to the Court, two [marks], by half, forthwith ...
finds the same ... Starost of Niszczewice to have the right of standing, and
commits the matter to trial"; units/app536047/notes.md: the same condemnation
at Grab named; changes.yml: "11 September").

**Belongs to.** the `prusimski-boundary` era essay's 1782–83 paragraph; a
connection `app53170koningr153-1` ↔ `app536047-001`;
`units/app536047/about.md` (the 1780 judgment by default lacks the day);
`units/app536047/notes.md`.

**Identifications.** High on every quoted word and the date arithmetic
(Nativity 8 September 1780 was a Friday, so the Monday after is 11 September
1780). That the two are one condemnation is already the project's own record
in app536047's notes and changes, resting on the identical "in lucro contraven~
Decreto Tribunalitio obtentam et publicatam" and the same Monday-after-Nativity
formula. Not stated: whether the 1783 fine repeats or replaces the Tribunal's,
or what the 1780 condemnation was for beyond "contravention of the Tribunal
decree"; the Grab estate was Katarzyna Prusimska's, and a Grab sitting of 3
June 1782 was held in the Tracholz suit (Claude's note, not a ruling).

**Status.** Candidate.

#### f080 — The 1775 commission's map by Benedykt Woronowski was still before the courts in 1782, while the Lusnie Olędry entry says it "has not survived"

**Finding.** The Crown Tribunal's decree of 17 October 1782 (copied into
Gr.153-1) orders the map "drawn up at the act of the 1775 commission" to be
reposited; on 29 November 1782 Prusimski reposited it with the Tribunal's
straight line drawn on it, signed by the President Sebastian Sierakowski and
the Marshal Ksawery Nałęcz Kęszycki, and "Benedykt Woronowski, Canon of
Łęczyca, by whom the above-mentioned map was drawn" set the line out on the
ground. That Woronowski is the 1775 commission's geometer, "the Reverend
Father Benedykt Woronowski, Doctor of Theology and Philosophy and actual
Professor of Philosophy at the Poznań Academy" (Gr.145), but the editor's
Lusnie Olędry gazetteer entry says the map drawn for the 1775 border
commission by that Woronowski "has not survived".

**Documents.** `app53170koningr153-1` (units/app53170koningr153/corpus.txt
lines 4, 79, 81: "ad repositionem mappae circa actum commissionis in anno
1775to expeditae ..."; "Benedicto Woronowski Canonico Lanciciensi ... per quem
suprascripta mappa comparata est";
site/_data/translations/app53170koningr153-001.yml: "the immediate repositing
of the map drawn up at the act of the 1775 commission ... signed by ... the
President ... and ... the Marshal"; "Benedykt Woronowski, Canon of Łęczyca, by
whom the above-mentioned map was drawn"; units/app53170koningr153/about.md).
`app53170koningr145-1` (units/app53170koningr145/corpus.txt lines 159–160;
translation: "the Reverend Father Benedykt Woronowski, Doctor of Theology and
Philosophy and actual Professor of Philosophy at the Poznań Academy";
"delineate as precisely as possible the boundary line of both parties ... and
form a map — and present it to his court").
`reference/gazetteer/lusnie-oledry.yml` (and `site/_places/lusnie-oledry.md`:
"No known map names Lusnie Olędry, and a map drawn for the 1775 border
commission by 'Reverend Benedict Woronowski, ...' has not survived").

**Belongs to.** the `prusimski-boundary` era essay (the 1775 map and the 1782
line); the Lusnie Olędry and Trąbczyn gazetteer entries / place pages (a note
beside "has not survived"; the editor's text stays as written); a connection
`app53170koningr145-1` ↔ `app53170koningr153-1` (no connection names any Gr.153
uid today); `units/app53170koningr153/notes.md`.

**Identifications.** High on the words. That the 1775 professor Woronowski is
the 1782 canon of Łęczyca is Claude's identification (same rare name, same
office of sworn geometer, and the 1782 decree's "by whom the above-mentioned
map was drawn"; f061); the gazetteer makes the same attribution of the 1775
map to Woronowski. "Has not survived" may still be true today (no copy is in
the edition); the point is the map's court use in 1782 and the description of
it there.

**Status.** Candidate.

#### f081 — The 1775 corner mounds were raised on 3 October 1775: the 1782 decree's date and the bare heading of that day (Konin Gr.116-006)

**Finding.** The 1782 field court's opening recites the corner mounds where
Trąbczyn, Łukom and Drzewce meet as "established and raised from the ground
... by commission decree ... issued in 1775 on the 3rd of October" (Gr.153-1);
the same day is the heading of an entry of the Konin register, "Ex Parte H
Trąmpczyn Ductus Granitialis Visio", an inspection of the boundary line
entered for Prusimski whose body was never written (Gr.116-006). The 1775
decree (Gr.145) is dated only to the commission's September sitting and names
Wojciech Czarnecki, boundary chamberlain of Kalisz, as the one who raised the
mounds; the date the mounds were raised is thus supplied only by the later
record.

**Documents.** `app53170koningr153-1` (units/app53170koningr153/corpus.txt
line 3: "per decretum commissionis vi sanciti à Statibus Regni emanatum anno
1775to die tertia mensis 8bris constitutos et de terra erectos";
site/_data/translations/app53170koningr153-001.yml: "corner mounds established
and raised from the ground ... by commission decree ... issued in 1775 on the
3rd of October"). `app53170koningr116-006` (units/app53170koningr116/corpus.txt
lines 36–37: "Actum in Conin Feria Tertia Ante Festum Sancti Francisci
Confessoris proxima Videlicet Die Tertio Mensis Octobris Anno Domini 1775." /
"Ex Parte H Trąmpczyn Ductus Granitialis Visio"; summary). `app53170koningr145-1`
(units/app53170koningr145/about.md: "Wojciech Czarnecki, the boundary surveyor
of Kalisz who raised the mounds"; corpus.txt line 452: "kopce sypiący").

**Belongs to.** `units/app53170koningr116/notes.md` (116-006 was earlier
"checked without a finding: bare heading ... no document joins it"); a
connection `app53170koningr116-006` ↔ `app53170koningr153-1`; the
`prusimski-boundary` essay's 1775 paragraph; `units/app53170koningr145/about.md`.

**Confidence.** High on both texts and the date's agreement. That the 3
October 1775 heading is the entry of the day the corner mounds were raised is
Claude's inference from the shared day and from its being entered for
Prusimski's side. The 1782 Latin can also be read as dating the commission
decree itself to 3 October 1775 (the editor's English so renders it); the 1775
decree in Gr.145 is dated 13–15 September 1775.

**Status.** Candidate.

#### f082 — The 17 October 1782 Tribunal recital is the edition's only account of Górski's 8 June 1782 decree

**Finding.** The Konin register's oblate of the Inowrocław chamberlain's field
decree (Gr.118-018, sitting of 8 June 1782) says only that the original is
among the documents produced; the Crown Tribunal's decree of 17 October 1782,
copied into Gr.153-1, gives its tenor: the Inowrocław office declared the
geometer's line to conform with the map but "had premeditated beyond the
prescription of the Tribunal decree" and "had instructed the geometer to make
this improvement so that the place where the olęder Jan had been at the time
of the 1775 commission and the making of that map — burned four years
previously — should be left on the right side on behalf of the Right Honourable
Chełmski; but the Right Honourable Chełmski had refused this improvement of
the line." The same recital dates Prusimski's judicial inspection of the burnt
holding to 23 February 1782, recorded at Konin on 10 June 1782 (f070).

**Documents.** `app53170koningr153-1` (units/app53170koningr153/corpus.txt
lines 33–35; site/_data/translations/app53170koningr153-001.yml: the quotation
above). `app53170koningr118-018` (units/app53170koningr118/corpus.txt lines
90–91: "Oblata Decreti Condescensionalis Campestris Granicialis ... per Officium
Camerariale Graniciale Junivladislav~ expeditt~"; summary: the entry does not
copy the decree; rulings.yml: sitting 8 June 1782; notes.md: the decree is
Górski's office's of the attempt of May and June 1782).

**Belongs to.** `units/app53170koningr118/notes.md` (the tenor of 118-018; its
note that there is no cross-holding connection to Gr.153); a connection
`app53170koningr118-018` ↔ `app53170koningr118-019` ↔ `app53170koningr153-1`;
`units/app53170koningr153/about.md` (which tells the May–June attempt and the
burnt holding without the register's entries).

**Identifications.** High on the words. That Gr.118-018 is the Inowrocław act
described is Claude's identification (its oblate names the Inowrocław office,
same sitting 8 June 1782, Prusimski's part; the notes already make the decree
Górski's office's of June 1782). The burnt-holding inspection is f070.

**Status.** Candidate.

#### f083 (weaker) — The steward who entered the 1782 boundary decree at Konin and stood at both field acts is the man Chełmski's March 1783 citation charged

**Finding.** Leon Maszewski, "in the name of the party whose interest it
concerns", presented the field court's decree at the Konin office on 7 December
1782, and was among those present at the court's opening on 28 November 1782
and at the delivery of Martin Hunt at Hunt's house; on 7 December 1782 the
register also has him protesting, "in his lord's name", against the felling in
the Trąbczyn pine wood (Gr.118-028), and Chełmski's citation of 10 March 1783
names "Prusimski's steward Leon Maszewski" as the invader of the pine wood the
line left to Łukom (Gr.119-001; f020 already quotes it). The same steward is
"commissioner of the Trąbczyn estates" in 1784 (Gr.119-008).

**Documents.** `app53170koningr153-1` (site/_data/translations/app53170koningr153-001.yml:
Leon Maszewski present at the opening; "The Honourable Leon Maszewski,
appearing in person at the office and present records of the Konin Municipal
Court in the name of the party whose interest it concerns, presented ... the
condescensorial boundary decree"; corpus.txt lines 107–109).
`app53170koningr153-2` (translation: "Present: the Honourable Michał
Brzeżański, Leon Maszewski, and others"). `app53170koningr118-028`,
`app53170koningr119-001`, `app53170koningr119-008` (summaries).

**Belongs to.** `units/app53170koningr119/notes.md` and
`units/app53170koningr153/notes.md` (both list Maszewski as not indexed); no
`reference/people.yml` entry exists for Maszewski; not the era essay.

**Confidence.** High on the same name and office (steward, then commissioner,
of Trąbczyn); no document states that the Maszewski of the 1782 acts is the
one cited in 1783 beyond that name and office — Claude's identification. Weaker
because f020 already names him in the citation.

**Status.** Candidate.

### From `app53170koningr150` (Konin Gr.150, Zielonacki's citation, 1781)

#### f084 — The sitting on the ground at Grab ran from 11 September 1780 into 1783, and Gr.150 fixes its Pentecost 1781 term

**Finding.** Gr.150 fixes the next term of the Tribunal-ordered condescension
at the estate of Grab — the sitting on the ground at which the claims left by
Katarzyna Prusimska, born Rozdrażewska, were prosecuted — for the Monday
after Pentecost 1781 (4 June 1781), yet the sitting the 1784 decree recites was
held on 3 June 1782, more than a year later; before both, a sitting at Grab on
11 September 1780 had given Chełmski a condemnation against Prusimski for
contravention of a Tribunal decree, and that condemnation was still objected to
in the Crown Tribunal's decree of 17 October 1782 and still at issue before the
Kalisz land court at Konin in October 1783. Gr.150 is the only dated witness of
the 1781 term of the Grab condescension.

**Documents.** `app53170koningr150-1` (units/app53170koningr150/corpus.txt
lines 9–12: "in Ter[mi]no Cond[escensio]nis F[e]r[i]a 2da p[os]t Festa
Solennia Sacri Pentecosten agitandæ ... Ad Instantiam M[agnifi]ci Stephani
Zielonacki Judicis T[e]rr[est]ris Calissien[sis] Act[oris]";
site/_data/translations/app53170koningr150-001.yml: "at the term of the field
inspection to be held on the Monday after the solemn feast of holy Pentecost,
at the instance of the Right Honourable Stefan Zielonacki, Judge of the Kalisz
Land Court, the Plaintiff"; notes.md: the day is 4 June 1781). `app53170koningr118-014`
(units/app53170koningr118/corpus.txt line 70: "Die Tertia Junii in Anno
praesen[ti] 1782 vi ultimariae Limitationis ventura";
site/_data/translations/app53170koningr118-014.yml: "on the 3rd day of June in
the present year 1782, by virtue of the last Limitation"; given at Piotrków 26
November 1781). `app53170koningr118-009` (the report of 7 December 1781 on
Zielonacki's and Chełmski's part for the Grab term).
`app53170koningr153-1` (units/app53170koningr153/corpus.txt line 8; translation:
"the condemnation objected from that side, obtained on 11 September 1780 at the
field inspection held at the estate of Grab pursuant to the Tribunal decree").
`app536047-001` (translation: "the objected condemnation at the estate of the
village of Grab, on Monday after the Feast of the Nativity of the Blessed Virgin
Mary in the year 1780 ... for contravention of the Tribunal's Decree").
`app5320pozgr1181-1` (units/app5320pozgr1181/corpus.txt line 80: "in Termino
Condessen[dem?] in Fundo Bonorum Grab ... die scilicet 3tia mensis Junii anno
1782 potestate Tribunalia agitatae cum Magnificis Ludovico Bogdanski ... et
Theresia de Rozdrazewskie"; translation: the sitting on the ground at Grab of
3 June 1782).

**Belongs to.** the `prusimski-boundary` era essay's Succession section
(which stops at the 1784 decree and names no Grab sitting or Zielonacki);
`reference/connections.yml` `zielonacki-grab-1781` extended with Gr.118-9,
Gr.153-1 and Gr.47; `units/app53170koningr150/about.md` and
`units/app53170koningr118/about.md`.

**Identifications.** High on the quoted words and the dates (Nativity of the
Blessed Virgin 8 September 1780 was a Friday, Monday after = 11 September 1780;
Pentecost 3 June 1781 was a Sunday, Monday after = 4 June 1781; 3 June 1782 a
Monday). That the Pentecost 1781 term fixed by Gr.150 was not kept is Claude's
inference: no document says it was adjourned, and the later citation to 3 June
1782 rests on "vi ultimariae Limitationis". That Gr.47's "in the year 1780"
condemnation is the 11 September 1780 one of Gr.153-1 is Claude's identification
from the same parties, court, cause and year. Against f059: the 1784 decree
recites the Grab sitting of 3 June 1782 as held ("agitatae"), though on
Katarzyna's 40,000 złoty and the Bogdańskis, not on Zielonacki's 21,000; f059
is corrected there.

**Status.** Candidate.

#### f085 — The 21,000 złoty loan paid the Zakrzewska claim, and the same Zakrzewskis were claiming the Prusimski estate

**Finding.** Gr.150 is the only document that says how the claim of Antoni
Prusimski's aunt "Zakrzewska, born Prusimska, wife of the Judge of the Land
Court of Brześć in Kujawy" was discharged: Katarzyna Prusimska "borrowed from
himself, the Plaintiff" 21,000 złoty "to discharge the burden due to the late
... Zakrzewska ... your aunt, and paid to your said aunt by means of a decree
of the Tribunal"; yet in 1781–1784 Zakrzewska's husband Kazimierz Zakrzewski,
land judge of Brześć Kujawski, and their sons were among the heirs claiming a
share of Antoni Prusimski's uncles' estate. The same Zakrzewski family thus
stood on both sides of the Prusimski inheritance: paid by Katarzyna with a loan
from Zielonacki, and suing for a share of it a few years later.

**Documents.** `app53170koningr150-1` (units/app53170koningr150/corpus.txt
lines 16–21: "Summamq[ue] 21000 f[lorenorum] p[olonicalium] in deportationem
Oneris ol[im] M[agnifi]cæ de Prusimskie Zakrzewska Judicissæ T[e]rr[est]ris
Bresten[sis] Cujaviæ Amittæ tuæ a se Actore p[er] ol[im] M[agnifi]cam
Catharinam de Rozrazewskie ultimo voto Prusimska Patruam tuam Contractæ et
eid[em] Amittæ tuæ mediante Decr[et]o Trib[una]litio exolutæ una cum
p[ro]visio[ni]b[us] retentis sibi Actori solvas";
site/_data/translations/app53170koningr150-001.yml: "the sum of 21,000 Polish
złoty, contracted from himself, the Plaintiff, by the late Right Honourable
Katarzyna, born Rozdrażewska, by her last marriage Prusimska, your uncle's wife,
to discharge the burden due to the late Right Honourable Zakrzewska, born
Prusimska, wife of the Judge of the Land Court of Brześć in Kujawy, your aunt,
and paid to your said aunt by means of a decree of the Tribunal";
units/app53170koningr150/about.md; notes.md: Zakrzewska very probably Marianna,
Paweł's sister, second married to Kazimierz Zakrzewski — Claude's
identification). `app53170koningr118-004` (Oct 1781 citation by Antoni Prusimski
before the Crown Tribunal "against Kazimierz Zakrzewski and his sons Nepomucen,
Ignacy and Ludwik, who claimed a share of the estate of Prusimski's uncles").
`app53170koningr118-024` (units/app53170koningr118/corpus.txt line 128: "Magnifici
Casimiri Zakrzewski Judicis Terrestris Bresten[sis] Cujaviae Consorte"; summary).
`app5320pozgr1181-1` (the heirs "Zakrzewskie Tomickie Taczanowskie Kołaczkowskie
ac Tworowicz"; the decree records no Zielonacki sum). `reference/genealogy.yml`
(the 1781 claim, sourced to app53170koningr150-1).

**Belongs to.** the `prusimski-boundary` era essay's Succession section; a
note in `reference/connections.yml` `zielonacki-grab-1781`;
`units/app53170koningr118/notes.md`; possibly a `reference/people.yml` note
(no entry for the Zakrzewskis today).

**Identifications.** High on the quoted words. That the unnamed "Zakrzewska,
born Prusimska" is Marianna, Paweł's sister and second wife of Kazimierz
Zakrzewski, is Claude's identification already in notes and
`docs/NEEDS_CONFIRMATION.md`. That the Tribunal decree paying her was before
Katarzyna's death (before January 1768) is inferred from the "olim" (the late)
on both women; no document dates the loan.

**Status.** Candidate.

#### f086 (weaker) — "ultimo voto Prusimska": the Poniński marriage and the gap in Katarzyna's biography

**Finding.** Both 1781 citations to the Grab sitting call Katarzyna "ultimo voto
Prusimska" ("Prusimska by her last marriage" in the edition's English), which
agrees with the 1784 decree that she was the widow of Aleksander Poniński,
hunter of Wschowa, before her marriage to Paweł Prusimski; yet the edition's
biography of Katarzyna (`reference/genealogy.yml`) names only her marriage to
Paweł, while the estate tree's own note (`site/genealogy/trabczyn/estate.ged`,
from the 1784 decree) and Żychliński (1885) record the Poniński marriage.

**Documents.** `app53170koningr150-1` (units/app53170koningr150/corpus.txt
lines 18–20: "Catharinam de Rozrazewskie ultimo voto Prusimska"; translation:
"by her last marriage Prusimska"). `app53170koningr118-014` (corpus.txt line
70: "olim Magnificae Catharinae itidem de Rozdrazewskiae ultimo voto Prusimska
Bonorum Grab Haeredissae"). `app5320pozgr1181-1`
(units/app5320pozgr1181/intake/translation/doc1.yml: "the late Magnificent
Katarzyna de Rozdrażewska ... and of the late Magnificent Aleksander Poniński,
... the spouse; the relict widow of the late Magnificent Paweł Prusimski").
`literature/zychlinski1885/english.md` (widow of Aleksander Poniński of Ponin,
master of the hunt of Wschowa). `site/genealogy/trabczyn/estate.ged`: "widow
of Aleksander Poniński, łowczy of Wschowa (the decree of 1784)";
`reference/genealogy.yml` and `reference/people.yml` (no Poniński).

**Belongs to.** `reference/genealogy.yml` (Katarzyna's biography, hence her
person page `/people/prusimska-katarzyna/`); optionally a note in
`docs/NEEDS_CONFIRMATION.md`.

**Confidence.** High on the words; "ultimo voto" = "by her last marriage" is
the edition's own English. Gr.118-14 has the same phrase, so the corroboration
is not Gr.150 alone.

**Status.** Candidate.

### From `app53170koningr119` (Konin Gr.119, the register of 1783–1784)

#### f087 — Chełmski's citation of 10 March 1783 asks the Kalisz court to annul Prusimski's "manifesto and site inspection" as illegally procured

**Finding.** In the same citation in which he accuses Leon Maszewski of the
pine-wood invasion, Chełmski asks the court to hold for nothing, "notwithstanding
your manifesto and site inspection illegally procured by you", Prusimski's own
evidence, and that "the production of the men be ordered and an inquiry be
conducted". If that "manifesto" and "site inspection" are the two entries
Prusimski's side made at Konin on 7 December 1782 — the messenger's "vision" of
221 felled building pines and Maszewski's protest — then the very report the
era essay cites for the 221 pines was attacked as illegally obtained in
Chełmski's first Kalisz suit.

**Documents.** `app53170koningr119-001` (units/app53170koningr119/corpus.txt
line 6: "non obstanteque Vestri Manifestatione ac Visione per Vos illegaliter
procuratis Imo his Cassatis et pro nihilo reputatis in Actoratu Vestri
Incompetentem Vobis Actionem decerni ... Statuitionem hominum demandari
Scrutinium educendum"; site/_data/translations/app53170koningr119-001.yml:
"notwithstanding your manifesto and site inspection illegally procured by you —
these being on the contrary annulled and held for nothing — ... the stationing
of men by you, pretended as null, to be removed ... the production of the men
to be ordered and an inquiry to be conducted"). `app53170koningr118-027`
(units/app53170koningr118/corpus.txt lines 144–146: "Pro parte JM Prusimski
Visionis Borram Excissa~ Relatio"; summary: the 221 felled building pines).
`app53170koningr118-028` (corpus.txt lines 149–155: "Generosus Maszewski Nomine
JM Prusimski contra M Chełmski Manifestatur"; summary).
`site/eras/prusimski-boundary.md` (the 221-pine sentence).

**Belongs to.** the `prusimski-boundary` era essay (the 1782 paragraph's
221-pine sentence, or the 1783 sentence); a `reference/connections.yml` link
`app53170koningr119-1` ↔ `app53170koningr118-27`/`-28`; notes in
`units/app53170koningr118/notes.md` and `units/app53170koningr119/notes.md`.

**Identifications.** High on the quoted words. That the "manifestation" is
Gr.118-28 and the "vision" Gr.118-27 is Claude's identification: Gr.118-19
("Oblata Visionis Loci" of June 1782) is a second "vision" the clause could
name. Both are Prusimski's own entries, as the phrasing ("per Vos ...
procuratis") requires.

**Status.** Candidate.

#### f088 — The register search of 18 March 1783 dates Konin Gr.118-26 to Friday 29 November 1782, says it was issued without a return date, and leaves one of Prusimski's two citations undeclared

**Finding.** Chełmski's messenger asked the Konin office whether the reports of
two citations Prusimski had obtained against him for the Kalisz court and sent
to Łukomia had been declared; the office looked through the protocol from 26
November 1782 and found only one — "under the act of Friday 29 November 1782",
by the messenger Mateusz Matuszkiewicz, "exported to the estates of Łukomia,
and delivered bare without a return date". That entry is Konin Gr.118-26
(Prusimski's citation of Chełmski for the penalties of acts of violence with
the arrest of men), which the Gr.118 rulings leave dated to the year 1782 only;
the search fixes its day and shows that a second citation Prusimski obtained
in the same days was never declared at Konin. In Gr.119 the same messenger is
"of the village of Podbiele", where Gr.117 and Gr.118 call him "de villa
Szetlewko" / "of Szetlewek".

**Documents.** `app53170koningr119-003` (units/app53170koningr119/corpus.txt
line 17: "Reviso Protocollo Relationum ab Actu Feriae Tertiae post Festum
Sanctae Catharinae ... Vigesima Sexta Mensis Novembris ... usque ad Actum Diei
hodiernae ... nisi Unam Relationem Sub Actu Feriae Sextae post Festum Sanctae
Catharinae ... Vigessima Nona Mensis et Anni Eisdem per Providum Mathieum
Matuszkiewicz de Villa Podbiele ... ad Bonaque Łukomia exportatt~, et nude sine
Termino per Officium praesens extraditt~";
site/_data/translations/app53170koningr119-003.yml: "from the act of Tuesday
after the Feast of Saint Catherine ... 26 November 1782, up to the act of the
present day, found within it only one relatio: under the act of Friday after
the Feast of Saint Catherine ... 29 November of the same month and year, by the
Honest Mateusz Matuszkiewicz of the village of Podbiele ... exported to the
estates of Łukomia, and delivered bare without a return date").
`app53170koningr118-026` (corpus.txt line 141: "Mathias Matuszkiewicz de Villa
Szetlewko ... pro paenis r[atio]ne attentatarum Violentiarum cum aresto
hominum ..."; summary; units/app53170koningr118/rulings.yml: doc 26 dated to
the year 1782 only). `app53170koningr117-002` ("Mathaus Matuszkiewicz de villa
Szetlewek").

**Belongs to.** `units/app53170koningr118/rulings.yml` (the date note for doc
26, now anchored by Gr.119-3) and a note in `units/app53170koningr119/notes.md`;
a `reference/connections.yml` link `app53170koningr119-3` ↔
`app53170koningr118-26`; the essay only if the two sides' register searches are
wanted.

**Identifications.** High on the quoted words. That Gr.118-26 is the single
relatio of 29 November 1782 is Claude's identification: same messenger's name
and office, same court, within the searched interval, same description, and doc
26 stands at the foot of leaf 671 verso before the 2 December heading. The
village difference ("Podbiele" against "Szetlewek") is in the texts; whether a
slip of the clerk or a second residence is not settled.

**Status.** Candidate.

#### f089 — The fourteen Polish marks of the Crown Tribunal's decree (17 October 1782) reappear in the Kalisz court in May 1783, and two readings disagree on who paid them

**Finding.** The Crown Tribunal's decree of 17 October 1782 ordered Chełmski to
pay Prusimski, by 20 January 1783, "the discharged penalty of fourteen Polish
marks" (as well as Prusimski to pay "fourfold fourteen Polish marks" for the
Grab condemnation, half to Chełmski and half to the court, "from the register
of penalties"); on 15 May 1783 Prusimski cites Chełmski before the Kalisz
municipal court to lift from him "the penalty of fourteen Polish marks, paid
for the plaintiff to the exchequer of the Instigator of the Court of the Crown
Tribunal of Piotrków", and to quash "the process obtained against the plaintiff
on that account from the Register of Penalties". The same fourteen marks and the
same register appear on both sides four months after the Tribunal's term, and
the witnesses disagree on the payment: the edition's English reads "paid for
the plaintiff", the editor's chronological register reads "paid by Chełmski to
the Tribunal Instigator's exchequer" and links it to the decree's fourfold
fourteen marks, and the claims ledger records "who paid it is unclear".

**Documents.** `app53170koningr153-1`
(site/_data/translations/app53170koningr153-001.yml: "shall pay ... the sum of
six thousand one hundred and sixty-nine Polish florins and fourteen grosze; and
also the discharged penalty of fourteen Polish marks ... on and for the 20th of
January of the coming year 1783"; "shall pay fourfold fourteen Polish marks —
half to the objecting party and half to the court — immediately, under the
customary penalty to be extended from the register of penalties").
`app53170koningr119-005` (units/app53170koningr119/corpus.txt line 27:
"Quatenus Tu Penam Quatuordecem Marcarum Polonicalium per Te Citt~ pro se Actt~
ad Aerarium Instigatorii Judicii Tribunalis Regni Petricovien[sis] exolutt~ a se
Actt~ Leves processumque super se Actt~ Eo nomine ex Regestro Penalium
obtentum Cassari et se Actt~ liberum [prae/pro]nuntiari";
site/_data/translations/app53170koningr119-005.yml: "that you lift from the
plaintiff the penalty of fourteen Polish marks, paid for the plaintiff to the
exchequer of the Instigator of the Court of the Crown Tribunal of Piotrków, and
that the process obtained against the plaintiff on that account from the
Register of Penalties be quashed"). `reference/sources/poznan_chronological_document_register.md`
("the fourteen-Polish-mark penalty paid by Chełmski to the Tribunal Instigator's
exchequer"); `reference/discrepancies/claims/s3-07.jsonl` (app53170koningr119-5,
"who paid it is unclear").

**Belongs to.** a `reference/connections.yml` link `app53170koningr153-1` ↔
`app53170koningr119-5`; the `prusimski-boundary` essay's 1782–83 paragraph;
notes in `units/app53170koningr119/notes.md` and
`units/app53170koningr153/notes.md`; `docs/NEEDS_CONFIRMATION.md` or
`reference/discrepancies.yml` only if the editor wants the payer flagged.

**Identifications.** High on each quoted text and its translation. That the
May 1783 fourteen marks are one of the decree's two fourteen-mark penalties
(and which one) is Claude's identification: the citation says the penalty was
paid to the exchequer of the Instigator of the Crown Tribunal and entered in
the Register of Penalties, and the decree's rubric and its award to Prusimski
both say "fourteen Polish marks" and "from the register of penalties"; the
decree's penalty to Prusimski is "the discharged" (luitam) one and the other is
"fourfold". The correct payer is not settled here; the edition's English and
the register's summary differ.

**Status.** Candidate.

#### f090 — Prusimski's protest names Gregory and Thomas as the men he can produce, the Konin land court's decree that cites it names Józef the coachman and Walenty the under-coachman

**Finding.** In his signed protest of October 1783 Prusimski declares that he
can produce only two of the men named by Chełmski's citation, "Gregory and
Thomas", the others not having been reached by the arrest; the Konin land
court's decree of 20 October 1783, which recites that same protest, finds "only
Józef the coachman and Walenty the under-coachman are accused" and puts
Prusimski to the oath that "the arrest on the part of Chełmski did not reach"
those two. The two documents name two different pairs, and the March 1783 Kalisz
citation names a "Grzegorz" coachman and a Thomas Fryzyer among the men arrested
but no Walenty at all.

**Documents.** `app53170koningr119-007` (units/app53170koningr119/corpus.txt
line 35: "tantum modo Duos Homines Terminis Magnifici Chełmski Complexos
videlicet Gregorium et Thomam statuere valet Alios vero arestum non praevenit";
site/_data/translations/app53170koningr119-007.yml: "he is only able to station
two men seized at the Right Honourable Chełmski's court sessions, namely
Gregorius and Thomas; while the others the arrest did not reach").
`app536047-001` (units/app536047/corpus.txt line 10: "quoniam tantummodo
laboriosi Josephus Auriga et Valentinus Subauriga de actu violento per
Inquisitiones incusantur ..."; site/_data/translations/app536047-001.yml:
"since only the Laboriosi Józef the Coachman and Walenty the Under-coachman are
accused, by the Inquisitions, of the violent act ... that the arrest on the
part of the Right Honourable Chełmski did not reach ... Józef the Coachman and
Walenty the Under-coachman"; units/app536047/about.md: "only the coachman Józef
and the under-coachman Walenty are accused"). `app53170koningr119-001`
(corpus.txt line 4: "cum Laboriosis Thoma Fryzyer ... Stanislao Josepho et
Gregorio Aurigis Joanni Mathiae Ministerialibus qui praesente Cittone~ apud Vos
Arestantur"). `units/app53170koningr119/notes.md` (the link already noted).

**Belongs to.** `units/app536047/about.md` and notes (the names the decree gives
against the names the protest gives); a `reference/connections.yml` link
`app53170koningr119-7` ↔ `app536047-1`; the `prusimski-boundary` essay only if
the Smoleniec cause is told there.

**Confidence.** High on the words of all three documents. Already partly on
record in units/app53170koningr119/notes.md; newly placed against
app536047-1, whose page names neither Gregory nor Thomas. That the citation
behind the October 1783 protest is the same as the 10 March 1783 Kalisz
citation is not stated by any document (the protest's citation is to the Konin
land court, the March one to the Kalisz municipal court) and is therefore not
claimed.

**Status.** Candidate.

#### f091 (weaker) — Prusimski's right to be heard, barred by the 1780 condemnation at Grab, is raised against him in the Kalisz citation of March 1783 as in the Tribunal's and land court's decrees

**Finding.** Chełmski's citation of 10 March 1783 asks the Kalisz court that
"in your action in the plaintiff's role" it be adjudged "incompetent against
you" — the same exception the Crown Tribunal dealt with on 17 October 1782
(Prusimski "bound to demonstrate his right of standing ... since he does not
demonstrate it but rather submits himself to the moderation of the court" and
then admitted, paying fourfold fourteen marks) and the Konin land court again
on 20 October 1783 (Chełmski "held the judgment of 1780 against Prusimski.
Prusimski could not show his right to be heard and left it to the court, which
fined him ... and then let him answer"). The standing objection from the 1780
Grab condemnation is thus a continuous thread across three courts and two
years.

**Documents.** `app53170koningr119-001`
(site/_data/translations/app53170koningr119-001.yml: "for your action in the
plaintiff's role to be adjudged incompetent against you"; corpus.txt line 6).
`app53170koningr153-1` (translation: the standing sentence and the fourfold
penalty; the Grab condemnation). `app536047-001` (units/app536047/about.md:
"At the land court's sitting at Konin in October 1783 Chełmski held the
judgment of 1780 against Prusimski. Prusimski could not show his right to be
heard and left it to the court, which fined him ... and then let him answer").

**Belongs to.** the `prusimski-boundary` essay (its 1782 paragraph or a short
note on the standing exception); `units/app536047/about.md`; notes in
`units/app53170koningr119/notes.md`.

**Confidence.** The words are high. That r119-1's "action in the plaintiff's
role ... incompetent" is the same locus standi exception raised by the Grab
condemnation is Claude's inference: the citation does not name the condemnation,
and the phrase could be a general plea of incompetence.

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

### prusimski-boundary — `adwl85` (swept 2026-12-31)

Two documents (the visitation of Trąbczyn, `adwl85-001`, and of Zagórów,
`adwl85-002`, 1790–91). The whole notes.md, unit.yml, rulings.yml, about.md
and corpus.txt, all translations and summaries, checked against the other
registers of the same villages and years (the 1789 hearth-tax register, the
1791–92 grain table, the 1797 Prussian table), the 1782 and 1784 court books
(`app53170koningr153-1`, `app5320pozgr1181-1`), the 1791 Zagórów and
Trąbczyn place sources, the gazetteer and literature works named in the
entries. Findings f012–f017.

Checked without a finding: the visitation's own arithmetic (already
recorded); the 1789 and 1791 registers against the visitation (different kinds
of count, no contradiction found); the 1790 fire at Zagórów (no document
mentions it — only the population observation of f016); the 1790 confirmation
at Ciążeń (same event, wording and numbers of different parishes); the 1692
consistory decree (already f006); the 1662 Scapular founders (dealt with in
f017); the 1754 inspection and the Olęder villages (already on the record);
the 1789 tax commission signatures (no other holding names the men, except that
Stefan Zielonacki, Commissioner President of the Trąbczyn and Zagórów tables,
is the Kalisz land-court judge of the boundary cause — see f029); the
other persons of the visitation (no other holding names them); the 1521,
1640, 1668, 1617/1619/1657 and 1730 documents (only the visitation names
them); the local lexicon and 1790 register figures.

Not read: the scans; the German era essays and German about pages; the full
texts of other holdings beyond word searches and summaries; the literature
beyond phrase searches; the 1782/1784 scans (transcriptions and translations
relied on).

### prusimski-boundary — `app53150kaliszgr414` (swept 2026-12-31)

Kalisz Gr.414, one document on three pages: the delivery of the Lusnia wood
and its twelve Olęders to Chełmski, 4 November 1771 (entered at Kalisz on 9
November). The whole notes.md, unit.yml, rulings.yml, about.md, corpus.txt
and translation were read, with the Konin Gr.142 copies and notes, the 1775
decree (Konin Gr.145), the 1782 and 1783 records (Konin Gr.153, Gr.119), the
era essay, the gazetteer and Chodyła's passages. Findings f018–f022.

Checked without a finding: the three-copy relation and the 1770/1771 year of
the third judgment (already in NEEDS_CONFIRMATION and `lusnia-delivery-1771`);
the 1761 Ląd–Chełmski compromise (f009) against the 1761 condemnation (f019);
Antoni Serlatkowski (named nowhere else); "the heir of Trąbczyn's description
of the boundaries" (not identified in the 1775 decree or the 1782 record);
the 1789 hearth-tax register, the 1791 visitation, the 1797 Prussian table,
the Zagórów place page and Chodyła's mentions (no new relation); the 1728
Konin decree and the 1713-onward manifestations (already on the about pages);
Konin Gr.424/425 (no Lusnia act). Observations not offered as findings: the
twelve named in 1771 and Martin Hunt in 1782; the register's "Olędry Lusnie"
entry; the 1754 inspection and 1746 founding (already on record); the 1767
embankment reports; the witnesses (same court personnel, no identification);
the Kalisz entry of 9 November 1771; the rare name Frynderberk; the 1782
recovery lag (already on the place page).

Not read: the archive scans; the German era essay and about pages beyond
grep; the full texts of other holdings beyond the named passages and greps;
`reference/discrepancies.yml` beyond a grep; people_bios, genealogy and places
beyond grep; the maps, photographs, full literature and newspapers beyond
term searches.

### prusimski-boundary — `app53150kaliszgr424` (swept 2026-12-31)

Kalisz Gr.424: one document on two pages, the Kalisz court office's
certificate of 23 November 1776 that the commission's boundary decree was not
in its records. The whole corpus, translation, notes, unit.yml, rulings.yml
and about pages were read; the cross-read covered Kalisz Gr.425, Konin Gr.145,
app536046, Konin Gr.116-012, Gr.117-004 and Gr.153, the era essay, the
gazetteer and the archive's questions file. Findings f023–f028.

Checked without a finding: the name-and-arms link between Antoni and Maciej
Mierzewski (already on the Gr.424 about page; f028 only adds Maciej's place in
the 1775 sitting list); the editor's bracketed gloss on Chełmski (already in
notes and PRUSIMSKI_QUESTIONS; f023 folds in the 1777 decree's confirmation);
the overlap of the 23 September 1776 Brześć entry with the 28 September 1776
adjournment (already on Gr.425's about page); the Gr.424–Gr.145–Konin-copy
chain (already in app536046 notes, f027 extends it to the 1778 protest); the
three searches (already listed; f025 corrects "one survives"); the Kalisz
court's earlier entry of the 1771 Lusnia delivery (a normal place of oblata);
the law of 1776 (already on the era page and Gr.153 about). No
shared-place-name-only match was taken as a finding.

Not read: no scan; the German about pages and era essay beyond grep; the full
texts of Gr.118–121, Gr.153, Gr.142, Gr.115, Gr.414, Gr.45 and Gr.47 beyond
their summaries and grep hits; `docs/NEEDS_CONFIRMATION.md`,
`reference/connections.yml`, `reference/people.yml` and the gazetteer by grep
only; the literature only incidentally.

### prusimski-boundary — `app53150kaliszgr425` (swept 2026-12-31)

Kalisz Gr.425: one document on three pages, the five commissioners' adjournment
of 28 September 1776, entered at Kalisz on 30 September 1776. The whole corpus,
translation, notes, unit.yml, rulings.yml and about pages were read; the
cross-read covered Konin Gr.145 (sitting list, recited 1774 act, 21 May 1776
adjournment), Gr.117, Gr.118, Gr.150, Gr.153, Gr.424, Gr.116, both visitations
of adwl85, the genealogy, the era essay and the timeline. Findings f029–f032.

Checked without a finding: the quorum of five (the 1774 act allows five; the
act has exactly five signers, an observation only); Antoni Czyżewski (named
nowhere else); "at our residences" (already the editor's ruling); two of the
five bearing the Leszczyc arms name (already in the changes file and f028; no
family relation claimed); the Latin entry record's order of parties against
the Polish act (clerkly variation); the date of the next term (the first Monday
after Epiphany 1777; no document records a sitting then); the same-surname
Jabłkowski in Muszyńska 1947 (another man); Gr.424's 23 November 1776 search
and 30 September entry (f024, f023); "Sprawa Uczynkowa" and "Termin Zawity"
(language notes only); no connection or timeline entry names Gr.425 (an
administrative gap). No shared-place-name-only match was taken as a finding.

Not read: no scan or page image; the German about pages and era essay beyond
grep; Konin Gr.145 and the other holdings by the cited parts, summaries and
grep, not whole; `reference/connections.yml`, `docs/NEEDS_CONFIRMATION.md`,
people.yml, genealogy, gazetteer and timeline by grep only; the literature
and newspapers incidentally.

### prusimski-boundary — `app53170koningr114` (swept 2026-12-31)

Konin Gr.114: two documents on four pages, the Trąbczyn court messenger's
embankment reports of 22 April and 6 August 1767. The whole corpus, both
translations, notes, unit.yml, rulings.yml and about page were read; the
cross-read covered Konin Gr.115, Gr.145, Gr.116, Gr.153, Gr.424/425, Gr.136,
app536040 and app536017, the era essay, timeline and gazetteer. Findings
f033–f036.

Checked without a finding: Bartłomiej Szepczyński's career 1754–1783 (already
in people.yml, people_bios and the holding's notes); the 1754 inspection and
the 1767 flooding (different lands, sums and acts); the flooded Olęders of
1767 against the Lusnia twelve (the 1767 reports do not name Lusnia; equating
them is inference, not offered); the 1589 suit, the 1728 decree, the 1771 dam
breaking and the 1782 line across the stawisko (already on record; f033 and
f035 add only joins and details); the 1728 decree's wording against the 1775
"concerning that same stawisko" (already in app536040 notes); weekdays and
dates; transcription decisions; "Recepit[?]", "Sippatum" and the Polish of
leaf 334 verso; "Ministerialis Regalis" against "... Generalis" (formula
variation); unused scans and duplicate pair; the unnamed 1767 heir of Łukom.

Not read: the scans; the German about pages and era essay beyond summaries;
other holdings beyond the cited parts, summaries and greps;
connections.yml, genealogy, people.yml, places.yml, NEEDS_CONFIRMATION,
discrepancies and literature links by grep; the literature beyond
CHODYLA_ADDITIONS and term greps; maps, photographs and newspapers not read.

### prusimski-boundary — `app53170koningr115` (swept 2026-12-31)

Konin Gr.115: ten documents on nine pages (1768–1773), the Konin register on
the Lusnia quarrel (one summons, three register notes, five messengers'
reports, one protest). The whole corpus, all ten translations and summaries,
notes, unit.yml, rulings.yml and about page were read; cross-read Konin
Gr.114, Gr.145, Gr.116, Gr.117, Gr.118, Gr.136, Gr.150, Gr.153, Kalisz
Gr.414, Gr.142, app536045, the era essay, timeline, connection
`lusnia-delivery-1771`, gazetteer and place pages. Findings f037–f043.

Checked without a finding: Katarzyna Prusimska dead by 2 January 1768 (already
in genealogy and people_bios); 115-004 (the 2 December 1771 note, already in
`lusnia-delivery-1771`); 115-005 and -006 (the 16 December 1771 clash, already
on the essay, about page and timeline; the stawisko placing is f035); 115-007
(Lipiński f036; the other names occur nowhere else); 115-009 and -010
(Chełmski's signature and the read "possession ... adjudged to him" already in
changes.yml; the repairs part of f037); the neighbour lists of 1768 against
1775 (only Gałecki f040 and Podbiele f038 offered); Żychliński successors;
formulae and readings; Latin audit corrections and sitting headings.

Not read: the archive scans and page images; German era essay and about pages
beyond greps; the other Konin court books beyond summaries and cited passages;
reference files by grep and cited entries; the literature, newspapers, maps and
photographs beyond incidental greps.

### prusimski-boundary — `app53170koningr116` (swept 2026-12-31)

Konin Gr.116: twelve documents on thirteen pages (1775–1777) of the Konin
register on the boundary commission (notes, protests, headings, searches). The
whole corpus, translations, summaries, notes, unit.yml, rulings.yml,
sitting_headings.yml and about page were read; cross-read Konin Gr.114, Gr.115,
Gr.117, Gr.118, Gr.145, Gr.153, Kalisz Gr.414/424/425, app536046 and the era
essay. Findings f044–f049.

Checked without a finding: 116-006 (bare heading of a boundary inspection,
3 October 1775: now joined by f081 to the 3 October 1775 date of the corner
mounds, from Gr.153-1);
116-007 (used for f046; otherwise the counter-protest on the holding's page);
116-008 (already f036/f042; "Vi Constitutionis Novellae" noted, no new
identification); 116-009's "Fr. Zielonacki" (f029's caution); 116-011 (the
reading stands, already in notes and questions); 116-012 (already f025;
places and date confirm the recited constitution; the "Constitution of the
Year 1775" wording against the 1 June 1774 act is an observation only); the
"Cumque" reading (quoted in f045 with its mark of doubt); no connection or
timeline entry names any uid of this holding; the neighbour names (treated in
f038/f040/f041 or on place pages); the clerk's Latin and unread signatures (in
notes and changes files).

Not read: the archive scans and page images; the German about pages and era
essay; other holdings beyond the cited passages, summaries and greps; the
reference files by grep and selected entries; the gazetteer and place pages by
grep; the literature, newspapers, maps and photographs not read.

### prusimski-boundary — the ten holdings swept in the batch of 2026-12-31

#### `app53170koningr117` (swept 2026-12-31)

Konin Gr.117: thirteen documents on eighteen pages (1778–1779). Read whole
(notes, unit.yml, rulings.yml, about.md, corpus, all translations and
summaries), cross-read against Gr.118, Gr.145, Gr.153, app536046 and the
connections. Findings f075–f078 (A2–A5); candidate A1 (the four Nowa Wieś
labourers, Livoy/Siwy) is f071 from the Gr.118 sweep, where it was entered
once for both holdings. Checked without a finding: the 1766 remission's date
and the tribunal decrees; Chełmski's claim of the 1766/1768 decrees; the Konin
chancery in private houses; the opposite accounts of 23 January 1779; the
"thirty years" formula; readings and changes. Not read: scans; German era
essay/about pages beyond grep; other holdings beyond cited passages and greps;
reference files by grep; literature, newspapers, maps, photographs not read.

#### `app53170koningr118` (swept 2026-12-31)

Konin Gr.118: twenty-nine documents on the register of 1780–1782. Read whole
(notes, unit.yml, rulings.yml, about.md, corpus, all translations and
summaries), cross-read against Gr.153, app5320pozgr1181, Gr.117, Gr.145 and the
era essay. Findings f070–f074. Checked without a finding: 118-001's possible
1780 condemnation link (inference only); 118-002 in the Grab connection; 118-004,
-012, -013, -016 consistent with the 1782/1784 records; 118-006 f040; 118-008/
-010 f009; 118-017 the 1782 decree and Górski; 118-020 Martin Hunt; 118-022/023
recited in 153-1; 118-026 (not joined to the 1783 Kalisz decree); 118-027/028
already on the era essay; 118-029/030 f020; name forms; chancery houses. Not
read: scans; German era essay/about pages; Gr.117/153 whole; app5320pozgr1181
whole; reference files beyond greps; literature, maps, photographs, newspapers
not read.

#### `app53170koningr119` (swept 2026-12-31)

Konin Gr.119: eight documents (1783–1784). Read whole (notes, unit.yml,
rulings.yml, about.md, corpus, all translations and summaries), cross-read
against Gr.118, Gr.117, Gr.153, Gr.120, app536047 and the era essay. Findings
f087–f091; the ledger's mid-sweep entries f050, f065–f068 had already used this
holding and are not repeated. Checked without a finding: Bekierski f050; forest
keepers f066; Łomowo timber f067; "principal estate" f069; pine wood f065; 1784
citation f068; Raczyński not named elsewhere; arrested men's names; name
variants; service places; "gaza"; Maszewski's titles; the second citation
unnamed; Łomów place page hits. Not read: scans; German era essay/about pages
beyond grep; other holdings beyond cited passages and greps; reference files
beyond grep; maps, photographs, newspapers; literature beyond term greps.

#### `app53170koningr120` (swept 2026-12-31)

Konin Gr.120: two documents (1785–1786). Read whole; cross-read Gr.117, Gr.118,
Gr.119, app536046, app5321pyzdrygr75, Gr.414, Gr.142, Gr.145, Chodyła and
NEEDS_CONFIRMATION. Findings f058–f060. Checked without a finding: pine/oak in
the 1744 contract (already NEEDS_CONFIRMATION; the 1777 "Borrae" and 1786
"quercineae" witnesses noted); "Trachultz" = Tracholz ruling; Kinos/Sarzyński/
Obory/Pleszew (shared names only); 1789 register no Kinos hit; doc 1 heading's
raised sign. The Kinos candidate (4) is f052 from the Gr.142 sweep. Not read:
scans; German era essay/about_de beyond grep; Gr.117–119 beyond summaries and
greps; reference files beyond greps; literature beyond Chodyła's sentence;
newspapers, maps, photographs.

#### `app53170koningr121` (swept 2026-12-31)

Konin Gr.121: one entry on two pages, 9 June 1788. Read whole; cross-read
Gr.119, Gr.118-27/-28, Gr.145, Gr.153, the era essay, timeline and gazetteer.
Findings f065–f069. Checked without a finding: cart's wheel detail and eight
readings; Ludwik Żurawski and Marcin Gryndel named elsewhere only as surname or
not at all; the same-day Quietatio contrast with Gr.117-011; 1782 "one Oléder"
f020; tower/tavern f037; stawisko f033–f035; the 1783 Łomowo inroad; date and
place; connections and timeline naming; gazetteer Łomów. Not read: scans;
Skanoteka photographs; German about pages/era essay beyond grep;
reference files beyond grep; other holdings beyond summaries and cited
passages; literature, newspapers, maps, photographs beyond greps.

#### `app53170koningr136` (swept 2026-12-31)

Konin Gr.136: one document, the inspection of Trąbczyn of 9 July 1754 (entered
12 July). Read whole; cross-read Gr.114–117, app536045, app5320pozgr1181,
Gr.145, adwl85, Kuryer Polski 1754, Chodyła and the gazetteer. Findings
f054–f057. Checked without a finding: Paweł's office and the funeral date;
Szeptycki/Szepczyński 1754–1782; the 15 Olęders and the empty sixteenth huba;
"Hatew"/print "Huta"; Mr Modlibowski beside the 1589 Modlibowski (surname only);
the 1791 parish villages absent in 1754; the 1789/1797 counts; Łazy; the 1754
place names already on place pages. Not read: scans; German era essay/about
pages; other holdings beyond cited parts and greps; Chodyła beyond notes and
cited lines; reference files beyond grep; newspapers other than the Kuryer;
maps, photographs.

#### `app53170koningr142` (swept 2026-12-31)

Konin Gr.142: two copies of the Lusnia delivery of 4 November 1771. Read whole;
cross-read Kalisz Gr.414, Gr.115-006/-007/-010, Gr.119-002, Gr.120-001,
Gr.145, the connections and the source map. Findings f050–f053. Checked without
a finding: the three-copy relation, 1770/1771 year, 1766 "pridie"/"postridie"
(f021); the 1761 condemnation without a party (f019); the 1775 fine (f022);
the sums (f018); stawisko/tavern (f033–f035, f037); Bogusław Celmer/Zelmer and
the slips; Józef Jaroszewski; Grabski, Wolski, Kraśniewski, Borkowski; Serlatkowski;
Chodyła's 1 December 1771; the 1768 decree and search chain. Not read: scans;
German era essay/about pages beyond notes; other holdings beyond cited parts
and greps; reference files beyond greps; literature, newspapers, maps,
photographs.

#### `app53170koningr145` (swept 2026-12-31)

Konin Gr.145: the boundary decree of 1775, 122 pages. Read notes, unit.yml,
rulings.yml, about.md and the whole corpus, the translation in the cited
passages; cross-read Gr.153, Gr.118, app5320pozgr1181, Gr.116, Gr.117, Gr.120,
Gr.121, adwl85, app539680782 and the era essay. Findings f061–f064; the many
points already f009–f049 are not repeated. Checked without a finding: the 1746
rights; the 1698 sale and 90,000 złoty penalty; Czarnecki (a naming matter);
the 1592/1589/1728/1761/1771/1766 materials; the 1443 compromise; the named
witnesses; Grzegorzewski, Drewnowski and the dead parties; shared place names.
Not read: scans; German about pages/era essay; the translation file whole
(cited passages only); reference files and timeline by grep; other holdings
beyond cited parts; literature beyond Chodyła's lines; maps, photographs,
newspapers.

#### `app53170koningr150` (swept 2026-12-31)

Konin Gr.150: one document, Zielonacki's citation of 9 April 1781. Read whole;
cross-read Gr.118, Gr.153, Gr.120, app536047, app5320pozgr1181, the era essay
and connections. Findings f084–f086 (f029's Zielonacki identification not
repeated). Checked without a finding: the copy Gr.118-2 names very probably
Gr.150 (already the connection/NEEDS_CONFIRMATION); the hearing day; "amitta/
patrua"; the 1740 Zielonacki creditor; Katarzyna's jewels; the 40,000 złoty
and Grab sitting; readings and formulae. Not read: scans; German about
pages/era essay beyond greps; other holdings beyond cited passages and greps;
reference files beyond cited entries; literature beyond greps; maps,
photographs, newspapers.

#### `app53170koningr153` (swept 2026-12-31)

Konin Gr.153: two documents (the decree and the delivery, 1782). Read whole;
cross-read Gr.118, Gr.119, Gr.116, Gr.117, Gr.120, Gr.145, app536047 and the
era essay. Findings f079–f083; f012, f018, f020, f032, f035 already drew on
this holding and are not repeated. Checked without a finding: the burnt olęder
Jan against Martin Hunt (kept apart); Orłowski/Orławski name forms; Górski's
tower sentence (no later record); Sierakowski/Kęszycki continuity; the 7
December entry and the 221 pines; the September citations; the 6 March 1782
recovery and related items; the date arithmetic; the "Trąbczyn Minus" name.
Not read: scans; German about pages/era essay beyond greps; other holdings
beyond cited parts and greps; reference files by grep; literature beyond term
greps; newspapers, maps, photographs.
