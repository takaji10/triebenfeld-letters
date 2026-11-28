# -*- coding: utf-8 -*-
"""The text of ADWł 85 as the edition gives it, page by page.

Read from the scans in session on 2026-10-15, with the editor's transcript
(intake/editor_transcript.md, their file as they gave it) as the first
reading. Each line is a paragraph of the page, as the page divides it
(pages: by_paragraph in rulings.yml). The scribe's spelling stands as written
(iest, ktorey, Dyecezyi, Kościoł); his abbreviations stand as written (JWo,
Mści, JMci, X., Rku, S., SS., zło, Offła), with ":" where he marks a word cut
short (Gnieznin:, Orde:, Sanctor:). "[?]" after a word: read with doubt.

The tables are given row by row, cells parted by " | ". The figures are as
written, without the stop the scribe puts after many of them; "—" is his
dash in an empty cell.

What the scribe wrote as a catchword at the foot of a page (the first word
or syllable of the next page) stands on a line of its own at the end of the
page: "Koni:", "nych", "w tey", "malo:", "porczyk", "raz", "budyn:".

Left out: the top of leaf 23 verso (the end of the visitation of the parish
before Trąbczyn, eighteen lines and a signature) and leaf 46 after the end of
the visitation of Zagórów (the parish of Królików follows). Leaf 36 recto was
not photographed (k_36.jpg and k_36_v.jpg are both leaf 36 verso).

Added later on 2026-11-28 (the editor: "I want the rest of the Zagórów
visitation"): the whole visitation of Zagórów into document 2, from its heading
on leaf 33 (the page SHARED with document 1) to leaf 46, read the same way
(intake/reading_2026-11-28/, readers ?4 to ?8, settled2/).

Added on 2026-11-28 (the editor's word of 2026-11-27, to-do t918): leaves 26
to 28 recto, 30 to 33 (document 1), the text under the table on leaf 34a,
leaf 34a verso and the head of leaf 35 (document 2). Two Sonnet readers read
each page blind from the photographs; Claude settled every difference on the
photograph, band by band (intake/reading_2026-11-28/: the brief, the six
readings, the settled pages as written before they came here, and the spot
sheet with its script; what stays doubtful is marked "[?]"). The settled
pages were edited here afterwards: Pułrolnik, Małolepszy, "Zło" on leaf 32,
and leaf 26's first word "brnemi". Two things learnt on these pages: the scribe's sign for 1 (an
"it." shape) and for 10 ("1o") are figures, not "item"; and his ł looks like a
t ("Putrolnika" is Pułrolnika, the half-holder; "Matolepszy" Małolepszy). Leaf
25 verso ends "sre-" with the catchword "brnemi" (the transcription had
completed the word while leaf 26 was missing).
"""

# Leaf 33 holds the end of the visitation of Trąbczyn (document 1) and the
# beginning of that of Zagórów (document 2): the second part is SHARED.
SHARED = {(2, '0033_a'): [
  'Parafia Zagurowo Miasteczko Duchowne',
  'Stan osobisty Duchowieństwa.',
  'Rządca czyli Proboszczem Kościoła tego Farnego iest Jmc X. Paweł Wybieralski S. T. Dr. Profes: i Przeor '
  'Klasztoru Lędzkie-',
  'go',
]}

DOCS = [(1, ['0023_b', '0024_a', '0024_b', '0025_a', '0025_b', '0026_a', '0026_b', '0027_a', '0027_b', '0028_a',
             '0028_b', '0029_a', '0029_b', '0030_a', '0030_b', '0031_a', '0031_b', '0032_a', '0032_b', '0033_a']),
        (2, ['0033_a', '0033_b', '0034_a', '0034_b', '0034_c', '0034_d', '0035_a', '0035_b', '0036_b', '0037_a',
             '0037_b', '0038_a', '0038_b', '0039_a', '0039_b', '0040_a', '0040_b', '0041_a', '0041_b', '0042_a',
             '0042_b', '0043_a', '0043_b', '0044_a', '0044_b', '0045_a', '0045_b', '0046_a'])]

TEXT = {
 '0023_b': [
  'Wies Trąbczyn',
  'w ktorey Kościoł, tego Plebanem iest X. Jozef Zurkowski urodzony w Dyecezyi Poznanskiey iako Metryka okazuie '
  'Rku 1740. Dnia 9 Lipca. Poswięcony na Kapłana od JWo Mści X. Ignacego Augustyna Sariusza Kozierog[?] '
  'Kozierowskiego Biskupa Adratyńskiego w Rku 1767. Dnia 24. Lutego, wprzod miawszy Literas dimissoriales ad '
  'suscipiendos ordines Diaconatus et Presbyteratus od JWo Mści X. Teodora Hrabi na Klewaniu i Zukowie '
  'Czartoryskiego Biskupa Poznanskiego dane sobie Dnia 17. Grudnia Roku 1766 instytuowany do tego Kościoła w '
  'Przeswietnym Konsystarzu Gnieznin: Dnia 21. Lutego Rku 1785 za prezentą JWo Mści Antoniego Prusimskiego '
  'Starosty Nieszczewickiego Kawalera Orde: S. Stanisława Dobr tych Dziedzica i Kollatora. Approbowany do '
  'słuchania spowiedzi na Rok 1. w czasie Rekollekcyi w Mieyscu i Racie swey w',
  'Koni:',
 ],
 '0024_a': [
  'Koninie odprawionych w Rku ninieyszym Dnia 15 Pazdziernika. Wikaryego, Organisty i Bakałarza fundusz w '
  'Dokumentach znayduie się, Lecz ci przy Kościele nie znayduią się.',
  'Stan Kościoła tego.',
  'Ten Kościoł w Wsi Trąbczynie Dziedziczney JWo Antoniego Prusimskiego Starosty Nieszczewickiego Kawalera '
  'Orderu S. Stanisława lezy w Woiewodztwie Kaliskim, powiecie i Dekanacie Koninskim Archi Dyakonacie y '
  'Officyalacie Gnieznin: odległy od Metropolitalnego Miasta Gniezna na mil 6 od Łowicza na mil 21. od JKMci '
  'Miasta Kalisza na mil 5 od Konina Miasta powiatowego na mil 2. Zamyka w sobie prawem farnym wieś rzeczoną '
  'Trąbczyn, w ktorey Kościoł; Maryanton, Porąbki, Folwark Uła[?] zwany, Olędry nowe i stare Łazy, Osiny, Nowa '
  'Wieś. Wsie te względem Kościoła na wschod zimowy odległe na stay 8. na przed południe takoz, na po południe '
  'o puł mili, na przed zachod o ćwierć mili, na zachod o stay 10. Wszystkie te dziedziczne JWo Starosty.',
  'Parafia ta rościąga się na dobre w puł mili. w tey całey Parafij ogułem rachuie się Dusz 760. to iest '
  'Męzczyzn 170. Niewiast 191, Chłopcow pierwszy raz do Komunij przystępuiących 95. Dziewcząt 99. Dyssydentow '
  'Męzczyzn 63 Niewiast 60. Chłopcow 40. Dziewcząt 42 w Roku zeszłym 1790 podług wpisow Metryk, Dzieci '
  'Ochrzczo-',
  'nych',
 ],
 '0024_b': [
  'nych Płci męskiey 13 Płci niewieściey 15 zaślubionych par 10. Umarłych męzczyzn 10. Niewiast 15 obojey płci '
  'Dzieci 4. co wszystko widzieć w następuiącey tabelli.',
  'Roku 1791. | Specyfikacya Liczby Osob do Parafij Trąbczyńskiey nalezących',
  'Katolicy | Dyssydenci',
  'Męzczy | Niewia | Chłopc | Dziewc | Męzczy | Niewia | Chłopcy | Dziew',
  'Trambczyn | 83 | 106 | 18 | 10 | 2 | 1 | 2 | —',
  'Maryanton | 9 | 8 | 9 | 3 | 5 | 2 | 4 | —',
  'Porąbki | 6 | 4 | 2 | 5 | — | — | — | —',
  'Folwark | 6 | 7 | 4 | 5 | — | — | — | —',
  'Olendry | 24 | 20 | 18 | 24 | 56 | 57 | 34 | 42',
  'Łazy | 13 | 11 | 12 | 12 | — | — | — | —',
  'Osiny | 17 | 20 | 18 | 16 | — | — | — | —',
  'Nowa Wieś | 12 | 15 | 14 | 24 | — | — | — | —',
  'Summa | 170 | 191 | 95 | 99 | 63 | 60 | 40 | 42 | Summa Sumar: 760',
  'Parafia Trąmbczyńska | Wypisy z Metryk Rku 1790 od pierwszego Dnia Stycznia.',
  'Zaślubionych | Dzieci Ochrzczonych | Zmarłych Pogrzebionych',
  'Płci męs: | Płci Niewieściey | Męzczyzn | Niewiast | Dzieci płci obo:',
  '10 | 13 | 15 | 10 | 15 | 4',
  'Kościoł ten Krzyzową formą z dwiema Kaplicami drzewianemi na ktorym Dach nowy, sufit dla zacieku z dzdzu po '
  'dawniey mieyscami nadwerezony, posadzka w całym Kościele z tarcic w wielkim chorze przełozenia potrzebuiąca. '
  'Kościoł ten stoi na wschod słońca. drzwi wielkie na zachod dobrze zamknione, chor ma wyniosły, dobry na nim '
  'pozytew stoiący z siedmiu głosami, trzema miechami, obok od strony południowey drzwi do Babieńca z '
  'cmętarza dobrze zamknione z ktorego wchodzi się do Kaplicy a z tey do Kościoła, zakrystya drzewiana w '
  'oknach reperacyi i podłogi nowey potrzebuiąca,',
  'w tey',
 ],
 '0025_a': [
  'w tey mensa z czteroma szufladami wielkiemi do Apparatow i pomnieyszemi do Kielichow, Welow i Korporałow &c. '
  'Dobrze zamykanemi, tamze Tabernakulum stare dla złozenia Smu zepsowane Skrzynia wielka z zamknięciem dobrym. '
  'z Tey zakrystyi drzwi na zachod do Bibliotheki w ktorey do Xiąg szafa stoiąca Wielka przeciw Zakrystyi na '
  'pułnoc skarbczyk, do ktorego drzwi i zamknięcie dobre Szafa wielka stoiąca z zamknięciem dobrym.',
  'Długość Kościoła tego całkowicie łokci 47. szerokości łokci 33. to iest prezbiterium długie łokci 14. '
  'szerokie łokci 9. Chor wielki długi łokci 33. szeroki łokci 14. Kaplica S. Marcina od strony pułnocny ma '
  'długości łokci 12. szerokości łokci 8. i ½. w niey szafy 2. zamykane do swiatła z strony południowey Kaplica '
  'druga S. Aloyzego długa łokci 10 i ½. szeroka łokci 8 i ćwierć Zakrystyi długość łokci 8. szerokość łokci 5. '
  'Bibliotheki długość łokci 5. szerokość łokci 4. Skarbczyku długość łokci 8 i ½ szerokość łokci 2 ćwierci 3. '
  'Babieńca długość łokci 4 i ½ szerokość łokci 5 i ½.',
  'Okien w małym chorze reperacyi potrzebuiących 4. W Wielkim Chorze dobrych 4. w Kaplicach po dwa te dobre w '
  'zakrystyi 2 małe okienka z kratami zelaznemi nadpsowane w skarbczyku krata tylko zelazna bez okna.',
  'W Tymze Kościele konfessyonałow dobrych niebiesko malowanych z kratkami 4. ławek dobrych podobnie '
  'malowanych 20. Kratki z balaskami',
  'malo:',
 ],
 '0025_b': [
  'malowane białemi obruskami przykryte.',
  'Kościoł ten od W Trąmbczyńskich niegdy Dziedzicow po części wystawiony pozniey od W Mści Pani z Rozrazeskich '
  'Prusimskiey Szambelanowey JMści Dziedziczki (kiedy? wiedzieć nie mozno) rozprzestrzeniony. Tytularny '
  'patron Jego S. Marcin Biskup. konsekrowany Roku 1546 Dnia 26 Września. Dzień konsekracyi iego obchodzony '
  'bywa corocznie w niedzielę pierwszą po Swięcie S. Mateusza Apostoła. Cmętarz od strony południowey '
  'wschodowey i zachodu małego niedawny ma parkan do ktorego dla wniścia od wschodu forta dobra od zachodu wrota '
  'i forta dobre z zamknięciem, lecz krat przy nich niemasz, tamze Dzwonica wprost wielkich drzwi Kościoła, '
  'przyciesi drzwi przez połowę gdyz tarcice poodpadały i dachu niebawem potrzebuiąca, w tey dwa Dzwony, czyli '
  'konsekrowane niewiadomo, z tych 1 wyszczerbiony. Na pułnoc względem Kościoła iest Kostnica drzewiana dobra '
  'okno ma na cmętarz, pomiędzy tą i dzwonicą parkan pochylony daley dobry.',
  'Jus Patronatus czyli Kollacya Kościoła tego swiecka i ten zawsze przez XX. Swieckich rządzony bywa. '
  'Kollatorem iego teraz iest JW. Antoni Prusimski, Starosta Nieszczewicki Kawaler orderu S. Stanisława. '
  'Mansyonaryi prebendy Altaryi ni funduszu na tez zadnego niemasz',
  'w Tymze Kościele iest Ołtarzy 5. pierwszy wielki w ktorym Obraz Matki Boskiey pod tytułem Szkaplerza z '
  'konfraternią zasuwany z sukienką i koronami sre-',
  'brnemi',
 ],
 '0026_a': [
  'brnemi, tamze na zasuwie obraz Nayswiętszey Maryi Panny Mensa drzewiana trzema obrusami przykryta Portatel '
  'dobry Kanony. Obok od Strony Ewangelij w rozpoczęciu wielkiego choru; Ołtarz drugi w ktorym Obraz S: Jozefa '
  'Ołtarz trzeci z strony Epistoły naprzeciw drugiego, w ktorym Obraz S: Stanisława Kostki, w Kaplicy na południe'
  ' Ołtarz czwarty S: Aloyzego Gonzagi. Obraz ten dla przybrania nieprzyzwoitego pociemz[?] głowe same i ręce '
  'tylko maiący przeto ninieysza Wizyta aby usuniony a inny przystoyny na mieysce iego ustawiony[?] był zaleca '
  'się. w Drugiey Kaplicy naprzeciw tey Ołtarz piąty w ktorym Obraz S: Marcina Biskupa Patrona Tytularnego. '
  'Wszystkie te drzewiane snycerska robota malowane mieyscami wyzłacane przystoyne, z mensami i gradusami '
  'podobnemi dość wygodnemi, maiące wszystkie potrzeby ochędoznie i biało w obrusach utrzymywane obrazy tak w '
  'ołtarzach iako i do noszenia w Processyi, takze na scianach Kościoła 12. Apostołow toż innych Swiętych i na '
  'suficie kształtnie malowane i zadnego niemasz ktory by niezgrabnością odrazenie sprawował na iednym do '
  'noszenia iest Korona przystoyna. Chrzcielnica w Kaplicy S. Marcina drzewiana dobrze zamykana nad ktorą na '
  'ścianie szafka z zameczkiem dobrym, w tey w naczyniach cenowych Olea Sacra corocznie brane i inne rekwizyta '
  'złozone. Klucze od Chrzcielnicy, Szafki i od Tabernaculum w zakrystyi chowane bywaią przy teyze Chrzcielnicy '
  'Piscyna w podłodze. Kamienia do pa-',
  'lenia',
 ],
 '0026_b': [
  'lenia starych Olejow S: niemasz. Reliquij oprocz tych ktore są w Krzyzu recznym zadnych niemasz w tym '
  'Kościele. Ambona przy Ołtarzu S: Jozefa drzewiana malowana dosyć wyniosła dla kazacego i słuchaiących wygodna '
  'dosyć wśrod Kościoła na Wierzchu iest Wiezyka[?] dosyć wyniosła z perspolityua[?] i krzyzem dachu potrzebuiąca'
  ' w ktorey sygnarek nadpsuty, w tymze Kościele pod Wielkim Ołtarzem iest sklep murowany, do ktorego weyście pod'
  ' gradusami Wielkiego Ołtarza. Dyssydenci w Dobrach JWo Kollatora Kościoła tego na olędrach starych i nowych '
  'maią szkołkę. Zydow zaś ani Eremitow w całey tey Parafij niemasz.',
  'w Niedziele i Swięta Nauki Katechizmy po tych skończonych rownie iak i po Kazaniach z Parafianami mawiaią się '
  'akty cnot teologicznych Pacierz Przykazania Boskie i Kościelne przez co wyuczeni są Parafianie w Rzeczach do '
  'zbawienia potrzebnych, Swięta, Posty przypadaiące i rozrządzenia Pasterskie Zapowiadane bywaią. Sakramentow S.'
  ' Administracya przez Pasterza Mieyscowego z Wygodą zupełną Parafij z ochotą pilnością i przystoynością bywa. '
  'Chrzest S. Daie się w samym tylko Kościele bezodwłoki i natychmiast zapisuie się w Metryki Bierzmowanie od JWo'
  ' Antoniego Okęckiego Biskupa Poznanskiego Roku zeszłego w Dzień Zielonych Swiątek w Dobrach swych Ciazeniu '
  'około 140[?] Parafianow, wprzod nalezycie o tym Sakramencie Swiętym wyuczonych Przyięto. Nayswiętszy',
  'Sakra:',
 ],
 '0027_a': [
  'Sakrament Stołu Pańskiego uroczyście przy kratkach podług przepisu w Rytuale przyposobionemu ludowi osobliwie '
  'młodym pierwszy raz do Komunij S. przystępuiącym administruie się. Do chorych zaś w naczyniach srebrnych '
  'wyzłacanych z wszelką przystoynością wozony bywa. Sakrament Pokuty S. codziennie gdy tego Potrzeba i w dni '
  'Uroczyste odpustami Bractwa Szkaplerza S. uprzywilejowane Parafianom i innym przybywaiącym w Konfessyonatach z'
  ' łatwością administruie się, toz z spowiedz[?] z Wielkonocna przyposobionemu Ludowi przez nauki bez tamowania '
  'z pomocą Kapelana dworskiego ostatnie Olejem swiętym namazenie zadaiącym lub za perswazyą Duchowną '
  'zezwalaiącym Parafianom Administruie się. Oleum infirmor: w naczyniu cenowym bespiecznie zamkniętym noszone i '
  'wozone bywa. Błogosławieństwo Małzeństwa za poprzedzaiącemi podług prawa Zapowiedziami w Niedzielę '
  'spowiadaiącym się i Komunią S. przyimuiącym dawane bywa a zabieraiącym się do Stanu Małzeńskiego o '
  'przeszkodach i nauce chrześciańskiey zapytuią się. Sluby zaś natychmiast w Metryki zapisywane bywaią. Mszy S. '
  'codzień w Swięta zaś Jutrznia, Rozaniec, Summa, niekiedy Nieszpory spiewane bywaią. Msza takze Parafialna w '
  'Swięta i Niedziele za Parafianow i Dobrodz:[?] Kościoła tego odprawia się.',
  'Wystawienie Nayswiętszego Sakramentu przed wielkim tylko ołtarzem w swięta Uroczyste iako to Nayswiętszey '
  'Maryi Panny Szkaplerzney S: Marcina Patrona Kościoła tego i inne zwyczayne dni przy paleniu się na',
  'Ołta:',
 ],
 '0027_b': [
  'Ołtarzu 6 swiec Woskowych i assystowaniu z Swiecami gorącemi Bractwa tu będącego: w tez dni bywaią cum Smo '
  'Processye po cmętarzu znaczna liczba ludu assystuiącego z obrazami i chorągwiami. Wynoszenie zas Smi w zadney '
  'przygodzie nie zwykło[?] bywać. Bractwo Szkaplerza S. w Roku 1662. Dnia 14 lutego za dozwoleniem Illustriss: '
  'Offic: Gnezn: uprowadzone przez Andrzeia Kaliszkowskiego Karmelitę S.T.D. nakładem WW: JMci PP: Władysława '
  'Trąmbczyńskiego i Anny Zony iego. tudziez Jana i Anny Polinskich do tegoz Bractwa z wyrazney woli JO. Xcia '
  'JMci Michała Poniatowskiego Arcy Biskupa Gnieznin: i Prymasa mocą Wizyty ninieyszey Bractwo metzierne[?] iest '
  'przyłączone Exekwie, Pogrzeby podług Rytuału Rzymskiego odprawuią się od ktorych i od Administracyi SS. '
  'Sakramentow tudziez Sacramentalium zadnego Zdzierstwa i Extorsyi z ludzi ubogich nie bywaią.',
  'Inwentarz Sprzętow i Apparatow Kościoła tego.',
  'Monstrancya srebrna staroswiecka[?] roboty po części wyzłacana z melchizedechem całko złoconym 1. Krzyz całko '
  'wyzłacany 1. Krzyz po części wyzłacany 1. Kielichow całko złoconych z patenami 3. Kielichow w srod tylko '
  'wyzłacanych z patenami 2. Puszka po części złocona 1. Puszka malenka[?] z patenką dla noszenia Smi do chorych '
  'całko złocona 1. Ampułki nieco złocone 2. Turybularz srebrny z łodką takąz 1. Lampa srebrna z potroynym '
  'łancuszkiem takim 1. Sukienka na obrazie Matki Boskiey srebrna wyzłacana 1. na tymze obrazie Koron srebrnych '
  'wyzłacanych kamieńmi czeskiemi wysadzanych 2. Item ko-',
  'ron.',
 ],
 '0028_a': [
  'ron srebrnych do tegoz obrazu 2. Wotow roznych 92. Klucz szambelanski srebrny pozłocany 1. Krzyz mosiezny na '
  'Ołtarzu S. Stanisława Kostki 1. Lampy mosięzne 2. Lichtarzy cenowych 6. Lichtarzykow małych 3. Lawaterz cenowy'
  ' w Zakrystyi 1. Kropielniczka cenowa tamze 1. Ampułkow cenowych par 2. Miseczka cynowa 1. naczynia do Olejow '
  'S. potroyne cenowe 1. do chorych poiedyncze 1. Kociołek w Chrzcielnicy koprowy pobielenia potrzebuiący z '
  'przykryciem takimze dobrym 1. Kociołkow Koprowych do wody swięconey 2. Kotły pomierne na chorze z ktorych '
  'skory przebite 2. Dzwonow na Dzwonicy z ktorych 1. przelania potrzebuie 2. Sygnarek na Wiezce 1. Dzwonkow '
  'małych przy Ołtarzach 8. Dzwonkow przy Zakrystyi i Bramie[?] małych 2. Ampułek szklanych par 2 Zelazo do '
  'opłatkow pieczenia 1. cyrkuł zelazny do wyciskania Hostyi 1. Kłotek zelaznych Kościelnych 4. Ornatow Białych '
  'solennych Bogatych 1[?] Ornatow czerwonych solennych 6. Ornatow białych i czerwonych 2do dla [...] 6. Ornatow '
  'znacznie uzywanych w roznych Kolorach zdatnych i dobrych 1. Ornatow odłozonych do naprawy i przerobienia 12. '
  'Kapow w roznych Kolorach 8. Wela 2. z ktorych 1. iest z Korona[?] srebrna na 6 palcy szeroka Antepediow '
  'Roznych 25. Baldachim 1. Albow dobrych Holinskich 9, Komzy dobrych 9 Tuwalni złotem szytych 1[?] Tuwalnia '
  'srebrem szyta 1. Tuwalni iedwabiem szytych 11[?]. Obrusow Roznych 29. Chumeratow 20. Sublorcostow[?] 13. '
  'Korporatow 30. Puryfikaterzy 100. Ręcznikow większych i',
  'mniey:',
 ],
 '0028_b': [
  'mnieyszych 20. Poduszek na Ołtarzach 5. Prykrycia do Ołtarzy 6 Kobierzykow dobrych 2. Kobierzec stary 1.',
  'Xiązki Kościelne.',
  'Metryka pierwsza do wpisywania Chrztow 1597. zaczęta do Roku ninieyszego całkowicie znayduiąca się Xięga od '
  'Slubow od 1597. az do Rku tego Xięga od wpisywania umarłych od Roku 1728. az do czasu tego. Xięga od '
  'wpisywania Braci i Siostr Szkaplerza S. od Roku 1662. Xiązka w ktorey opisany stan Beneficij Rku 1688. '
  'fundusze rozne, roznego czasu Inwentarze i Dobrodzieie Antyfonarze z notami 2. Chorał 1. Rytuale '
  'Sacramentorum 1. Brewiarz, Agenda Ewangeliki 2. Mszałow starych 3. Vita Virorum Illustrium Conceptus '
  'Theologicus 1. Libri duo Justini Baronii Conciones Rendi Patris Ozorji Conciones Rndi Ptris Besser '
  'Decisiones et Declarationes Concilij Trident. Conciones cum Evangelijs incerti Auth. Cœli seu sphæra '
  'Cœlestis Contemplatio Rudolfi Godoni opera Sancta, Kronika Polska, Homilia Sanctor: List Pasterski, '
  'Promptuarium morale, Catechismus Romanus, Manuale Parochorum reszta Xiązek znayduiących się w Wizycie JMści '
  'X. Dorposkiego ze tu nie iest wyrazona przyczyna tego iz przez podstęp uczyniony pod ninieyszym Rządcą '
  'Kościoła tego i przez niewiadomość do kogoby nalezały oddane są wierzycielom S.P. JMści X. Paprockiego '
  'tuteyszego Pasterza. Katafalk dobry z trumną, mary, Krzyz Processyonalny 1. pulpit 1. Chorągiew załobna '
  '1. Proz-',
  'porczyk',
 ],
 '0029_a': [
  'porczykow 5, Chorągiewek 2.',
  'Opisanie Praw i Dokumentow iakie się znayduią przy tym Kościele',
  '1662. Rezygnacya w Xięgach Ziemstwa Koninskiego sądownie uczyniona składu roli kmiecey nazwany '
  'pierzchalinska na opłatę Organiście i potrzeby Kościoła 1636 pierwsza summa funduszowa zło pol: 1000. na '
  'Trąmbczynie zapisana, druga zło: 1500. Roku 1637 ktorą W. Trąbczyński Dziedzic w Kaliszu i w Pyzdrach '
  'zapisał od tych nalezy się teraz po zło: 80 i puł. na obowiązek spiewania Mszy Swiętych na Rok 52. czytanych '
  '156 Litanij spiewanych od Organisty 208. z tego dochodu na fabrykę takze do Kościoła 1668. Summa zło Pol: '
  '350. na części Kurowa tamze zapisana od JMci Pana Stefana Wardenckiego toz zło 250 przez JMci Pana '
  'Bogusławskiego lokowana od tey nalezy zło 21. na odprawienie Mszy SS. 52 1670. Zło Pol: 500 na '
  'Strzałkowie zapisane w Kaliszu i Pyzdrach od JMci Pana Strzałkowskiego od tey nalezy zło 17 i puł. na mszy '
  'SS. 12. Tamze Summa zło 2000. pod tymze Rokiem i aktem zapisana przez JMą Panią Golinską na Dobrach '
  'Przespolewie na odprawienie Mszy SS. co rok 104. 1692. dnia 16 Grudnia Dekret Konsystarza Gnieznin: z '
  'Archiwum tegoz wyięty w ktorym przysądza się dziesięcina z Folwarku Dręzgi toz z Folwarku nowina '
  'zwanego. 1694. Karczma Dekretem Illust: Offła Gnież: utwierdzona i propinowanie w niey piwa i gorzałki, '
  'w tymze Dekrecie wyrazony dom na szkołę ktory te-',
  'raz',
 ],
 '0029_b': [
  'teraz ma nazwisko Dom Organisty Item w tymze Dekrecie Skład Roli Plebańskiey borek osobny sosnowy przy '
  'ktorym chłopi za pozwoleniem plebanow wyrudowali sobie Niwy i Łączki pustkowie to ma nazwisko porąbki na '
  'ktorym teraz mieszka trzech Komornikow, toz łąka znaczna za Borkiem i Porąbkami Plebańska, tymze Dekretem '
  'Dziesięcina wytyczna z folwarkow Panskich Łąka nazwana Gralewska z dawna od Dziedzicow darowana przysądza '
  'się 1697. Rezygnacya w poł Składu i niwy uczyniona na Kapturach w Kaliszu po smierci Jana trzeciego Krola '
  'Polskiego toz nowiny na Bakałarza przy Borku Kościelnym od strony połnocny lezącey. Pod tymze Aktem W. '
  'Andrzy Trąmbczyński Dziedzic Trąmbczyna części, czyni submissyą na podeymowanie wszelkich danin podatkow '
  'mogących bydz nałozonemi, na rzeczone grunta od siebie Kościołowi Trąbczyńskiemu rezygnowane innych oprocz '
  'tych dokumentow przy Kościele niema.',
  'Stan Ekonomiczny i Dochodowy Kościoła tego.',
  'Obok Kościoła od strony południowey plac znaczny długości i szerokości do 50 lasek niemieckich maiący, na nim '
  'ogrody podciorze[?] i budowle Plebańskie. A nayprzod plebania formą krzyzową z facyatą na południe, sień iey '
  'dosyć obszerna, na prawey stronie od wniyścia, izba pierwsza z tey pokoik sypialny daley schowanie czyli '
  'spizarnia potym Komora, na lewey izba czeladna dosyć obszerna, przy ktorey komory dwie z tych w iedney '
  'schody czyli wniyście na gorę, w srodku tego',
  'budyn:',
 ],
 '0030_a': [
  'budynku Kuchnia. Budowla ta dla dawności stawiania swego potrzebuiąca reperacyi w kominkach, oknach, '
  'przyciesiach dach ma dobry łamany z dranic dany niedawno przez teraznieyszego Rządcę w tylnym mieszkania '
  'stary. przy tey od strony wschodniey wikarya znacznie nad pusztoszała przyciesi i komina nowego potrzebuiąca, '
  'ten bowiem z gruntu zły przy tey, iest sadzawka pusta w ogrodzie, od tey ku południowi na krokow przeszło 40. '
  'staynia z komorą wygodna na koni 6 przy tey daley ku stronie teyże chlewy dość dobre, daley stodoła za tąż '
  'owczarnią w klamrę to iest od wschodu ku zachodowi obory, przy tych stodoły dwie stare po między ktoremi wrota'
  ' nowe i wyiazd na pole, od zachodu przy tych stodołach spicherek dolne i gorne zypanie[?] maiacy. Parkan od '
  'tey strony dobrze[?] zrębiony, gdzie obok Plebanij kurniki zbudowane[?], od strony połnocney iest nad drogą '
  'publiczną parkan nowy z błoszkow[?] z daszkiem wrotami porządnemi i fortka przez teraznieyszego Rządcę dany. '
  'Budynki te po znaczney części w dachach poprawiane zamknięcia dobre maiące. Studnie 2. w podworzu. Kościoł ten'
  ' wychodząc z podworza ma ieszcze ku wschodowi dwa domy na przeciw siebie przy drodze publiczney przez Wieś '
  'idącey ieden dla Organisty, drugi dla Komornika z oborkami i chlewami obydwa te znaczney potrzebuią reperacyi.'
  ' Dom Organisty teraz nie mieszkany pustkami stoi w drugim wyzey rzeczonym mieszka komornik. Za domem',
  'Orga:',
 ],
 '0030_b': [
  'Organisty na pułnoc iest takze chałupka dobra z oborką i ogrodem wedle cmętarza w tey mieszka komornik. Tenze '
  'Kościoł i Jego Rządca ma Puskowie[?] porębki nadane sobie od fundatorow borek sosnowy długości na stay około '
  '4. szerokości na stay około 6. przy tym od strony zachodniey ku Wsi zwaney Łazy są zabudowani 3. osiedli '
  'Komornicy maiący niwy i ogrody na ktorych na zimę wysiewaią do 6. wierteli. maią takze przy tych i Łączki. '
  'Zaiąc[?] z tego zwyczayny swemu zarabiaią Pasterowi tamże iest łąka i płosa na organistę. (Szpitala przy tym '
  'Kościele niemasz ani funduszu nań. Miał takze Kościoł ten podawniey Karczemkę i wolny szynk, lecz za tę miała '
  'nastąpić iakaś kommutacya, ktorey dowodu ani śladu niemasz.)',
  'Inwentarz Ekonomiczny.',
  'Wołow Roboczych 6. Koni para 1. Krow uzythkowych 4. Swini maciot 2. Warchlakow 6 Gęsi 3. Kaczek 5. Kur z '
  'Kogutem 5 Wozy oprawne dobre 2. pługi z wszystkiemi potrzebami zelaznemi 2. Radło z radlicą 1. Lusnie oprawne '
  'w zelazo 2. Tarzma[?] z zelaznemi wiciami[?] 3. Klucz z witką zelazną 1. Siekier 2. Kosy trawne dobre 2. Dłoto'
  ' 1. Sierpy 3. widły zelazne 2. Kosa do sieczki 1. Klamrow 2. Wiertel oprawny 1. Garniec beczkowy gorzałczany z'
  ' połurywai[?] rurami 1. rozen 1. Duszlak 1. Tartka 1. Patelka 1. Rost 1. Rądel 1. noz kuchenny 1. Mozdzierz '
  'zelazny 1. Babka z młotkiem 1. Zarna 1. nozy par 3. Łyzek cenowych 3. Kwarta',
  'bla:',
 ],
 '0031_a': [
  'blaszana 1. Skrzynia z Zamkiem 1. Szafa z [...] szufladami 1. Spizarnia 1. Kopanka, Sito, Przetak, Kłody do '
  'kapusty 2. Dybus[?] 1. Szkopek 1. Szklenica i kieliszek 1. Kłotek[?] od stodoł 4.',
  'Uposażenie Kościoła tego.',
  'pierwsza płosa na wschod wielki długa stay 7. szeroka składow 5. z prawey strony tey płosy Rola kmiecia '
  'Tomasza Kuluty[?] z lewey Woyciecha zbierska. Druga płosa na wschod wielki długa stay 7 szeroka składow 10. z '
  'prawey strony Rola Stefana rymarczyka z lewey Tomasza Kuluty[?]. Trzecia płosa na wschod wielki długa stay 8 '
  'szeroka składow 5. z prawey strony folwark Pański z lewey Macieja Kuluty[?]. Te 3 płosy zaczynaią się od drogi'
  ' Kopoyskiey ciągną się przez drogę Tarszewską rowno z innemi Chłopskiemi płosami dobiiaią[?] do Folwarku '
  'Pańskiego. Czwarta Płosa w tymze polu na pułza[?] długa stay 8. szeroka składow 5 z prawey strony rola '
  'owczarska z lewey folwarka Pański potok zwany w końcu tey płosy iest ogrod bliski[?] staiowy. w Drugim polu na'
  ' południe pierwsza płosa długa stay 5 i puł szeroka składow 5. z prawey strony rola Wincentego Pułrolnika, z '
  'lewey Woyciecha Zbierzka kmiecia, w końcu tey roli ogrod organisty. Druga płosa długa stay 5. szeroka składow '
  '10. z prawey strony folwark Pański, z lewey Rola Franciszka Małolepszego. Trzecia płosa długa stay 8. szeroka '
  'składow 5. z prawey strony Rola Jana Matusz-',
  'ka',
 ],
 '0031_b': [
  'ka Kmiecia z lewey strony Folwark Pański. Czwarta płosa podlaskami zwana długa stay 7. szeroka składow 5. z '
  'prawey strony od drogi nowo Wieyskiey między folwarkiem Pańskim są dwa staia, od Drogi lakowskiey[?] zwaney do'
  ' Rozanki Krzeusiny[?] z prawey strony rola Stanisława Pułrolnika, z lewey Stefana Rymarczyka. w tymze polu '
  'iest rola Wałkowa zwana Kościelna.',
  'w Trzecim Polu na Zachod słońca pierwsza płosa od nowey Wsi zwana Smutkowska długa stay 6. szeroka składow 5. '
  'z prawey strony rola Tomasza Chałupnika z nowey Wsi, z lewey Filipa pułrolnika z nowy Wsi. Druga płosa stay 8 '
  'długa, szeroka składow 5. z prawey strony Rola Franciszka Ciswickiego[?] przed tym chałupnika, teraz Na Pana '
  'Siana[?], z lewey strony do potoku[?] większey Rocha Chałupnika z Trąbczyna daley do granic z Hołompilich[?] '
  'Stanisława Chałupnika z nowey Wsi Trzecia płosa zwana szeroka, długa stay 9 szeroka składow 10. z prawey '
  'strony Rola Tomasza Kmiecia, z lewey Woyciecha Zwierzka[?] kmiecia. Czwarta Płosa długa stay 9 szeroka składow'
  ' 5. z prawey strony Rola Franciszka Pułrolnika zwanego Małolepszy, z lewey Marcina Chałupnika przez stay 4. do'
  ' rowu, za rowem do granic Stanisława Pułrolnika. Łąki ma 2. pierwsza za Borkiem Wielka zwana od Porąbkow do '
  'Brodnicy ciągnąca się. szeroka od niw Komornicych strugi nowobitey druga taka Gralewska zwa-',
  'na.',
 ],
 '0032_a': [
  'na od strugi starey do tafi[?] Pańskiey wszerz, ciągnie się w dłuz od tafi[?] Pańskiey takze do strugi starey.',
  'Na grunta Plebańskie wysiewai się zwykło zyta Wierteli 32. Pszenicy Wierteli 2. Ięczmienia Wierteli 15. Owsa '
  'Wierteli 10. Grochu 3. Tatarki 1. Prosa Jasey[?] 4 Lnu wier: 1. Rzepiku garniec 1. Z tego było Zyta Kop 22 '
  'Snopow 9. Ięczminia Kop Mędel 1. Owsa Kop 12 Mędel 1. Snopow 10. Grochu Wozow 6. Tatarki wozow 3. Prosa '
  'Mendeli 3. Lnu pękow mędeli 3. Rzepiku woz 1. Siana[?] Wozow 10. Z Dziesięciny wytyczney[?] z folwarkow '
  'Pańskich na Trąbczynie Rządca Kościoła bierze Pszenicy Kop 5. Zyta Kop 33. Ięczmienia Kop 20 Owsa Kop 3. '
  'Grochu wozow 9 Tatarki wozow 2. Prosa snopow 40. Dziesięciny pieniężny od Olędrow Trąbczyńskich bierze Zło 37. '
  'gr 12 Od Sum w czwartym artykule wytkniętych bierze Rządca Kościoła Zło 187. gr 7. za propinacyą ktorą przedtym'
  ' miał Kościoł Trąbczyński w Dobrach tych ze Wsi Trąbczyna bierze teraz od Dworu corocznie Zło 90[?] od summy na'
  ' Kunowie będącey Zło: Pol: 250. Bierze Prowizyi Zło 8. gr 22 i puł Słuzdensu[?] Kościelnego ex Jurebg[?] Zola[?]'
  ' wynosi do Zło 100.',
  'Expens Inwentarza[?]',
  'Podatku dziesiątego grosza Zło 58. 4 i puł. Subsidij Charitativi Zło [...] Dymowego Zło 50. Parobku 100. '
  'Zomałowi[?] Zło 60. Owczar-',
  'kowi',
 ],
 '0032_b': [
  'kowi Zło 30 Gospedyni i Dziewkom Zło 100. na Organistę wypadałoby procz Ordynaryi Zło 50 na swiatło i inne '
  'potrzeby Kościoła Zło: 100. co następuiąca Tabella okaze, podana na Komissyi JW Komisarzom dziesiątego grosza '
  'Dnia 30 Lipca 1789',
  'Roki | Zbior z Dziesięcina | Opłata Pniezna Prowizyow i Inna',
  'Zyta | Pszenicy | Ięczminia | Owiec | Złote | Grosze | Denary',
  'Kop | Kop | Kop | Sztuk',
  '1786 Plebania Trambczynska | 56 | 15 | 43 | 56 | 314 | 19 | —',
  '1787 — „ — „ — | 60 | 11 | 34 | 60 | 314 | 19 | —',
  '1788 — „ — „ — „ — | 42 | 3 | 41 | 42 | 314 | 19 | —',
  'Summa z trzech Lat. | 166 | 29 | 118 | 166 | 943 | 27 | —',
  'Summa Proventu Okazuie się — „ — „ — | — | — | — | — | 500 | 4 | 9',
  'Z tego wypada grosz dziesiąty na podatek ziemianski Zło 58.',
  'Stefan Zielonacki, Kom. Prezyd: Antoni Bojanowski Kom. Adam Bendkowski[?] Kom. Ignacy Rapacki Kom. Adam '
  'Bronikowski Kom. Franciszek Zaborzecki Kom. mpp.',
  'Decretum Reformationis.',
  'Ten iest naywiększy zaszczyt kazdego tym ktory zadosyć czyni obowiązkom, ktore dopełniać powinien, lecz ze JMć'
  ' X. Pasterz Mieyscowego[?] iest nader obciązony Mszami funduszowemi, tak iz niemoze bydz sposobnym do '
  'uskutecznienia my-',
  'śli',
 ],
 '0033_a': [
  'śli fundatorow a przez to obowiązek na sumnienie swe zaciąga nie maiąc dotąd i nie staraiąc się ab '
  'Illustrissimo Officio o redukcyą ktora Sprawiedliwa bydz moze ile po zmnieyszonych Prowizyach od Summ '
  'funduszowych. Zaczym na mocy wizyty zaleca się teraz aby w Roku pierwszym Imo Wystarał się o tez Redukcyą '
  'Organistę ktorego dotąd nie chował, aby natychmiast przyiął Kociołek do wody chrzcielney pobielić kazał, toz '
  'Wikaryego do pomocy sobie utrzymywał, Okna w Wielkim chorze i w Zakrystyi, podłogę w wielkim Chorze i kraty na'
  ' cmętarzu wraz z parkanem dać i zreperować kazał. w Roku drugim Dzwonicę i dom dla Wikaryego i Organisty '
  'zreperował, wraz z innemi pobudynkami reperacyi konieczney wymagaiącemi. w Trzecim Roku Dzwon zepsuty przelać '
  'lub zaminić kazał. a co naywiększa o wynalezienie Dokumentow ktorych przy Kościele wcale zadnych niema tak '
  'funduszowych iako i innych usilnie starać się. Toż o odzyskanie Xiązek ktore przez niedozor swoy utracił a są '
  'wyrazone w Wizycie S.P. JMci X. Derpowskiego i w Inwentarzu znayduią się.',
 ],
 '0033_b': [
  'go Zakonu Cysterciyenskiego, urodzony w Roku 1742. na Kapłaństwo poświęcony od JWo JMci X. Ignacego '
  'Koziorowskiego Biskupa Adratyńskiego w Roku 1768. Prezentowany na to Beneficium, iako Klasztorowi swemu '
  'Lędzkiemu inkorporowane od S.P. JWo JMci X. Benedykta Lubstowskiego Opata Klaustralnego i całego Konwentu '
  'Lędzkiego a przez Dekret Officij Gnalis Gnezn: instytuowany w Roku 1779. Rzeczony JMci X. Proboszcz mieysca '
  'tuteyszego iako i inni przed nim dawniey będący, utrzymuie dwuch XX. Wikaryuszow zakonu i Klasztoru swego '
  'professow, a ci są X. Bernard Chatmicki[?], Profes: Lędzki urodzony w Roku 1739. na Kapłaństwo poświęcony od '
  'JWo JMci X. Krzysztofa Dobinskiego Suffragana Gniezn: w Ru 1765. lat 10. tu zostaiący. Drugi X. Niward '
  'Zielenski takze Profes: Lędzki urodzony w Ru 1747 na Kapłaństwo poświęcony od JWo JMci X. Jana Karskiego '
  'Suffragana Gnieznin: w Roku 1749 lat 2. takze zostaiący Approbacyą do słuchania spowiedzi JMci X. Proboszcz '
  'iako Przeor na siebie tudziez na XX. Wikaryuszow i na cały Konwent razem corocznie braną okazał względem zaś '
  'nieodprawiania w czasie wymierzonym in Seminario Rekollekcyi z przyczyn przełozonych JO Xcia JMci Prymasowi z '
  'woli wyraźney tegoż JWo Xcia JMci Listem Dnia 24 Decembrie',
  '178:',
 ],
 '0034_a': [
  '1787. Przez JWo JMci X. Zurawskiego Audytora Generalnego pisanym Dyspensę otrzymaną złozył; ktore w Klasztorze'
  ' swym z XX. Wikaryuszami swemi corocznie odprawuie.',
  'Organistę przy tym Kościele swym nakładem utrzymuie, Staw: Teodora Morowilkiego[?] lat 60 i więcey wieku swego'
  ' sobie rachuiącego ktory przeszło lat 30 temu Kościołowi wiernie i pilnie służy.',
  'Innych sług Kościelnych niemasz, sami ubodzy w szpitalu będący posługę czynią.',
  'Szkoła w miasteczku przy Kościele zdawna, nakładem Mieszczan utrzymuie się, w ktorey obojey płci Dzieci '
  '(ktorych zimową porą około 30 bywa:) Bakałarz Swiecki uczy, temu wikt i Zapłatę obmyślaią, na co też maią Roli'
  ' składow 14 staiowych.',
  'Stan Fary.',
  'Kościoł ten w Miasteczku Zagurowie do Opactwa Klaustralnego i Klasztoru Lędzkiego należący, lezy w '
  'Woiewodztwie Kaliskim Powiecie Konin w Archi Diakonacie Gnieznin: w Dekanacie Konińskim Odległe od Gniezna mil'
  ' 6. Łowicza[?] mil 22. Kalisza mil 6. Konina mil 3.',
  'Zamyka w sobie prawem Parafialnym Miasteczko Zagurowo, i Wsie następuiące. Olesnica, Skokom, Kopoyno z Młynem '
  'Tarszewo, Wrąbczyn, Drzewce, i Grądzień Pustkowie, do Opactwa Klaustralnego i Klasztoru Lędzkiego '
  'należące: Łukom, Łomowo, Myszakow,',
  'z Chu:',
 ],
 '0034_b': [
  'z Chutami, Chołędrami, Budami i innemi przyległościami Dziedziczne W Jmci Pana Stanisława Chełmskiego, '
  'Skarbnika Wschowskiego te wszystkie z Miasteczkiem są w Powiecie Konińskim; Wrąbczyno małe z Chołendrami '
  'młynem Białobrzeskim i Adamierz z Przyległościami w Powiecie Pyzdrskim, Królewskie do JWo Mielzyńskiego, '
  'Woiewody Poznańskiego Prawem Emfiteutycznym należące. Wsie te z iedney strony Kościoła na wschod puł mili, z '
  'drugiey strony na zachod na milę 1. rozciągaią się w tey całey Parafij w czasie Wielkonocney spowiedzi i '
  'spisania Parafianow Rachowało się w tym Roku ogułem Dusz 2734. z tych zaś odprawiło spowiedz Wielkanocna i S. '
  'Komunią przyięto 2312. w Rku zaś przeszłym iest 1790 rachuie się według Metrykow Kościelnych zaślubionych par '
  '38. Ochrzczonych Dzieci płci męskiey 60 Niewiesciey 71. Zmarłych Mężczyzn 18. Niewiast 15. Dzieci płci oboiey '
  '55. co wszystko Tabella następuiąca okaże.',
  'Parafia Zagurow | Wypisy z Metryk',
  ' | Par Zaślubionych | Dzieci Ochrzczonych | Zmarłych Pogrzebionych',
  ' | | Płci męskiey | Niewieściey | Mężczyzn | Kobiet | Dzieci Płci oboiey',
  'Roku 1790 | 38. | 60 | 71 | 18 | 15 | 55',
 ],
 '0034_c': [
  'Specyfikacya Liczby Osob do Parafij Zagurowski.',
  'Katolicy | Dyssydenci',
  'Roku 1791. | Męzczyzni | Niewiasty | Chłopcy | Dziewczęta | Męzczyzni | Niewiasty | Chłopcy | Dziewczęta',
  'Miasto Zagurow | 275 | 298 | 58 | 48 | — | — | — | —',
  'Olesnica | 86 | 83 | 16 | 16 | — | — | — | —',
  'Skokom | 77 | 73 | 16 | 16 | — | — | — | —',
  'Kopoyno | 85 | 90 | 32 | 25 | — | — | — | —',
  'Drzewce | 50 | 39 | 9 | 18 | — | — | — | —',
  'Wrąbczyn Wielki | 82 | 99 | 20 | 22 | — | — | — | —',
  'Łukom | 79 | 76 | 22 | 24 | — | — | — | —',
  'Łomow | 53 | 49 | 20 | 19 | 2 | 2 | 3 | 2',
  'Myszakow | 39 | 31 | 6 | 6 | — | — | — | —',
  'Myszakowko | — | — | — | — | 5 | 5 | 2 | 4 | Tamze niewiasta maiąca lat 110. Ktorey prawnuki rozrządzonę.',
  'Smoleniec | 24 | 14 | 5 | 2 | — | — | — | —',
  'Grądzień | 16 | 19 | 4 | 9 | — | — | — | —',
  'Hagrowo | 13 | 12 | 2 | 5 | — | — | — | —',
  'Huta Nowa | 16 | 18 | 6 | 4 | — | — | — | —',
  'Huta stara | 21 | 15 | — | 1 | — | — | — | —',
  'Kościołkowo | 8 | 6 | 4 | — | — | — | — | —',
  'Rościszew | 3 | 3 | — | — | — | — | — | —',
  'Wymysłowo | 5 | 5 | 4 | 2 | — | — | — | —',
  'Bukowe i Budy | 24 | 28 | 14 | 8 | — | — | — | —',
  'Imielno | 8 | 8 | 2 | 3 | 13 | 13 | 9 | 7',
  'Adamierz | 21 | 26 | 14 | 4 | — | — | — | —',
  'Białobrzeg | 3 | 1 | — | — | — | — | — | —',
  'Wrąbczynek | 40 | 47 | 16 | 14 | — | — | — | —',
  'Holendry Wrąbczyn | — | — | — | — | 37 | 35 | 13 | 14 | Sumă Sumar:',
  'Summa | 1028 | 1030 | 270 | 246 | 57 | 55 | 27 | 27 | 2734',
  'Kościoł ten Krzyzowa formą z Kaplicami Wieżą i Chorem figuralnym murowany zasklepiony ponad chorem sklepienie '
  '[...]iswane[?] maiący wewnątrz wytynkowany i pobielony iest zadney skazy niema drzwia: wielkiemi dębowemi od '
  'Wieży, od południa i bocznemi zelaznemi z zamkiem i Kłotkami dwiema, posadzka w tafle niedawna i dobra Ławki '
  'takze nowe, Zakrystya murowana sklepiona, do ktorey drzwi z Kościoła zelazne z zamkiem i Kłotkami w tey '
  '[...]toya[?] z tarcic okno 1. kratą zelazną ubezpieczone toż dwie mensy porządne dębowe,',
  'z szu:',
 ],
 '0034_d': [
  'z szufladami, nad ktoremi szafki do kielichow, Welow, Korporałow &c. z zamkami takze szafy 2 większe, trzecia '
  'i czwarta mnieysze w murze do sprzętu Kościelnego z zamknięciem, gdzie znayduie się tablica porządna Renowacyi'
  ' Smi Sakramenti. z Zakrystyi drzwi dębowe z zamkiem i dwiema Kłotkami do Skarbcu sklepionego i bespiecznego w '
  'ktorym za okno 1. Skrzynie zelazem obite do Argenteryi i innych ozdobnych rzeczy z tego Skarbcu dalsze drzwi '
  'do gornego nad nim i Zakrystyą schowania prowadzą.',
  'Dach Kościoła dachowką karpiowką nakryty; wieżka na środku Kościoła z sygnarkiem i rynny na dachu Krzyzowym, '
  'miedzią obite są. Wielka zaś Wieża z Perspektywą w facyacie Kościoła stoiąca, szkudełkami ozowemi[?] pobita, '
  'reperacyi w Dachu i Wyprostowania Krzyza na niey pochylonego potrzebuie, na tey wieży są 4. Dzwony wdzięczne '
  'Konsekrowane, cmętarz oparkaniony i zamknięty, w ktorym stoi Kapliczka S. Antoniego stara, dach dobry i '
  'zamknięcie dobre maiąca, przy tey obok kosnica razem zbudowana iest.',
  'Kościoł ten przez S.P. JMci X. Antoniego Łukomskiego Opata Lędzkiego Zakonu Cysteryonskiego w Roku 1720. z '
  'fundamentow (: oprocz kaplicy dawney od południa :) wystawiony benedykowany nie konsekrowany długi łokci 46. '
  'szeroki w scianach łokci 14. w Krzyzu łokci 4. Erekcyi pierwszy niema tylko wizyta de Lasko, Kollacyi iego '
  'iest przy Opacie Klaustralnym Lędzkim z całym zgromadzeniem, gdyż to Benefi-',
  'cium',
 ],
 '0035_a': [
  'cium zakonne temuz Konwentowi w Rku 1463. od Piusa drugiego Papieża inkorporowane, a dla niedoszłey exekucyi '
  'tey Bulli Rku dopiero 1473[?] z wyrazney Komissyi Marka Kardynała Patryarchy Alexandryiskiego Sedit Apostolica'
  ' Legata, przez Jana Arcy Biskupa Gnie: uskuteczniona zaś 1490 od Innocentyusza VIII ztwierdzona, i do tąd to '
  'Beneficium posiada pod tytułem SS. App. Piotra i Pawła.',
  'W tym Kościele iest Ołtarzy 7. Wielki z mensą wspaniałą robotą w Rku 1767. wymurowany, biało polerowany z '
  'Kapitelami sztukateryami wyzłoconemi. Tabernaculum drewniane, snycerską kształtną robotą, biało polerowane i '
  'wyzłacane w tym Ołtarzu Obraz Nayswiętszey Maryi Panny iest 1780[?]. in vigilia SS. Ap. Piotra i Pawła z '
  'Kaplicy z strony południowey przeniesiony,* [margin: * Na mieysce tego nowo zmurowany Ołtarz na podobieństwo '
  'Wielkiego w ktorym Obrazy dwa S: Bernarda i Benedykta sukienką srebrną ozdobione.] drugi w części Krzyzowey '
  'Kościoła drewniany staroświecki[?] czerwony nieco wyzłacany, z ktorego wyięty obraz tenże N. M. Panny teraz '
  'iest SS. Ap. Piotra i Pawła, przy tymże Ołtarzu w szafach do muru przysztukowanych[?] były Busta roznych SS. z'
  ' Relikwiami bez autentyku z wizerunku swego bardzo deformuiące dla tego Wizyta ta ie[?] anichilowane i '
  'zniesione. Ten Ołtarz i Kaplica wymurowana Kosztem Jmci X. Krystyana Dybowiusza Proboszcza Zagurowskiego Rku '
  '1606[?] trzeci w drugiey części Krzyzowey Kościoła od',
  'puł',
 ],
 '0035_b': [
  'pułnocy drewniany staroświeckiey snycerskiey roboty malowany po częsci wyzłacany, w tym iest SS Aniołow '
  'Strozow Obraz, po bokach iego są szafy malowane w murze do swiec i lamp Bractwa szewskiego i Pospolitego do '
  'ktorych ten Ołtarz należy. Czwarty w kaplicy marmulizowany S. Benedykta, Piąty podobny kaplicę drewniany '
  'malowany i wyzłacany S. Bernarda wyzey Figura Pana Jezusa ukrzyzowanego. Szosty drewniany w marmurke malowany '
  'i wyzłacany S. Izydora, obok w murze szafa malowana do lamp Kościelnych, Siodmy rowney ozdoby S. Anny a obok '
  'szafa w murze malowana, kazdy z tych 7 Ołtarzy ma swoy portatel cały, Krucyfix Lichtarze z swiecami po trzy '
  'obrazy: Obrazy w nich i na chorągwiach są kształtne i przystoyne iako i inne w Kościele i Zakrystyi. [margin: '
  'Na mieyscu tego Ołtarza iest nowo wymurowany na podobienstwo Wielkiego, w ktorym Obraz Wielki SS: Aniołow '
  'Strozow, pod tymze Obrazem Obraz mały S. Bernarda]',
  'Chrzcielnica naprzeciw Ambony w filar wpuszczona marmurizowana z zamknięciem cum requisitis, przy niey '
  'piscyna, olea Sacra w naczeniach czystych cenowych corocznie brane w szafce dobrze zamknietey chowaią się od '
  'ktorych iako i od tabernaculum Kluczyki w zakrystyi chowane bywaią. Relikwie znaydujące się w tym Kościele są:'
  ' drzewo Krzyża Swiętego Autentyczne w pacyfikale srebrnym i w krzyzyku kryształowym srebrem obwiedzionym, '
  'Ambona przy drugim filarze stara dobrze suknem Haftowanym okryta, pozytew na Chorze o głosach 8.',
 ],
 '0036_b': [
  'chizmy w Swięta i Niedziele procz kazania bywaią, po skończonym Kazaniu mowią się z Parafianami Akty cnot '
  'Teologicznych z pacierzem z Kredem Apostolskim, dziesięciorgiem przykazania i Kościelnym, przez co Parafianie '
  'w rzeczach potrzebnych do zbawienia są wyuczeni, tudziez zapowiadaią się Swięta posty przypadaiące i '
  'Rozrządzenia Pasterskie. Administracya Sakramentow z zupełną wygodą Parafij przez 2. XX. Wikaryuszow '
  'mieyscowych z pilnością ochotą i przystoynością dopełnia się. Chrzest S. bez odkładania iaknaypredzey podług '
  'wprowadzonego zdawna chwalebnego tu zwyczaiu, i ten tylko w Kościele dawany bywa y w metryki zaraz zapisuie '
  'się. Bierzmowanie przed lat 3. u XX. Reformatow w Koninie w Dzień uroczystości wprowadzenia Obrazu S. Pacyfika'
  ' od SP: JWo Mci X. Jozefa Korytowskiego Suffragana Gnieźnieńskiego a przed Rokiem w Piązeniu w Poniedziałek '
  'świąteczny od JWo Mci X. Antoniego Okęckiego Biskupa Poznańskiego około 400. Parafianow wprzod należycie o tym'
  ' S. Sakramencie wyuczonych przyięto. Nayświętszy Sakrament stołu Pańskiego uroczyście przy kratkach podług '
  'przepisu w rytuale przysposobionemu Ludowi osobliwie młodym pierwszy raz do Komunii przystępuiącym '
  'administruie się do Chorych zaś w naczyniach srebrnych wyzłacanych, iezeli blisko chorych przy świetle w '
  'laterni wysokiey noszony iezeli daley z wszelką przystoynością',
  'wozony',
 ],
 '0037_a': [
  'wozony gdzie też przy goreiących swiecach przed Komunią S. na stołach lokowany bywa Sakrament pokuty S. '
  'nietylko w dni uroczyste i Odpustami Bractwa Rozańca S. uprzywilejowane lecz w każde Swięto i Niedziele, '
  'Parafianom i innym przybywaiącym, w Konfessyonatach z łatwością bez tamowania wszelkiego przez XX. Wikaryuszow'
  ' mieyscowych y przy pomocy innych z Klasztoru Lędzkiego, y często na Odpusty zaproszonych administruie się. '
  'Ostatnie Olejem S. Namaszczenie Żądaiącym, lub za perswazyą Duchowną zezwalaiącym Parafianom administruie się,'
  ' y Zaden bez opatrzenia SS. Sakramentami przez zaniedbanie nieumarły. Oleum Infirmorum w Naczyniu srebrnym '
  'wyzłacanym bespiecznie zamkniętym noszone y wozone bywa. Błogosławieństwo Małzenstwa za poprzedzaiącemi podług'
  ' prawa zapowiedziami w Poniedziałki lub inne dni Swięte tegoż Dnia spowiadającym się i Komunią S. uprzod '
  'przyimuiącym dawane bywa, a zabieraiący się do stanu Małzenskiego, o przeszkodach i Nauce Chrześciańskiey '
  'zapytuią się. Śluby zaś takowe natychmiast w Metryki zapisane bywaią. Dyspensy także od zapowiedzi czyli '
  'Indulta przy Metryce znaydują się. Msze Swięte codzień w Swiątyni zas, Jutrznię, Rożaniec, Wotywa, Suma, '
  'Godzinki, Nieszpory, Spiewane bywaią. Msza także Parafialna w Swięta i Niedziele za Parafianow i Dobrodziejow '
  'Kościoła tuteyszego Ofiarowana bywa.',
  'Wysta.',
 ],
 '0037_b': [
  'Wystawienie Nayś. Sakramentu przed wielkim tylko Ołtarzem w Swięta Uroczyste Nayś: Panny, w Niedziele '
  'Miesięczne Bractwa Rożańca S: w Dzień SS. Ap. Piotra y Pawła z przyczyny Odpustow w Dni te nadanych bywa, przy'
  ' paleniu się na Ołtarzu Swiec Woskowych Sześciu, lub Ośmiu, y Assystowaniu z Swiecami goreiącemi Bractwu '
  'będących Osob kilkunastu, na co zezwolenie iest od JP: Andrzeja Arcy Biskupa Gnieznin 19 Lipca Roku 1657[?]. '
  'ktore Originaliter znaydują się w tez Dni bywaią cum Sanctissimo Procesyę po Cmętarzu lub w Kościele z znaczną'
  ' liczbą ludu Assystującego z Swiecami, Proporcami, Obrazami i Chorągwiami, Wynoszenie zas Sanctissimi w zadny '
  'przygodzie niezwykło bywać.',
  'Bractwo Rożańca S. w Roku 1619 Dnia 29 Czerwca cum Consensu Illmi Officyi wprowadzone przez X. Bernarda '
  'Wolskiego Zakonu Kaznodzieyskiego tegoż Bractwa Promotora za zezwoleniem Xa Łukasza Samotulskiego. S. T. D. '
  'Konwentu Poznańskiego Przeora, nakładem JPP. Jchm PP. Piotra i Katarzyny z Łukomia Łukomskich, y innych '
  'utrzymywane było. Teraz Bracia i Siostry z Składkow Jałmuzny Swiatło i na Msze prostuią[?] reszte wydatkow Sam'
  ' Xiądz Proboszcz podeymuie, i iest Promotorem.',
  'Odpusty Bractwu temu są pozwolone w Dzień Rosarii, w Niedziele Pierwszą każdego Miesiąca, y inne Dni Uroczyste'
  ' Nayś: Panny Maryi, także à Sede Aplica Wyrobiony ab Offo Gnieźn dopuszczony odpust zupełny w Dzień i całą '
  'Oktawę. Nawiedzenia Nayś: Panny Perpetuis temporibg. w czasie Obchodzenia tych, ani w Kościele ani na Cmętarzu'
  ' żadney nieprzyz-',
  'zwoi:',
 ],
 '0038_a': [
  'zwoitey Offerty niebywa.',
  'Summy Funduszowe Xiądz Proboszcz ma dwie: Pierwsza Zło 1000. przez Xa Walentego Zagorowiusza Plebana '
  'Kamięzinskiego[?], na Dobrach y Kamienicy, niegdyś Kaspra Niesmiatka, Mieszczanina Kaliskiego w Grodzie '
  'Kaliskim Fa 5ta post Fm S. Petri in Vincutis 1646. po 7 od sta, na potrzeby Kościoła Zagorowskiego zapisane, '
  'poźniey w Roku 1722 Dnia 6 Maia, w Pyzdrach na Synagoge Pyzdrską przeniesiona, teraz po pół czwarta od sta, z '
  'trudnością Prowizyą płaciąc[?] y od lat 3. teraz zatrzymuia. Druga Zło 2000. przez Xa Andrzeja Bieniekiego[?] '
  'Proboszcza Zagorowskiego ex Patrimonio na Wsi Szetlewo Mnieysze w Grodzie Pyzdrskim po 7 od sta 1661. na '
  'odprawienie dwuch Mszy SS. w tydzień e animabus Jego i Rodzicow: Ktory Procent od lat 10 Zatrzymany nie '
  'dany[?] a według Nowelli niedostarczaiący zaczym Onus Dwoch Mszy SS. w każdy tydzień odprawowania na Mszy 36. '
  'w Roku 1703. przez SP. JO Xcia Prymasa Ostrowskiego zredukowane iest: Innych funduszow za Obligi lub Spiewania'
  ' Rozańca niemasz, i ten z samego Nabożeństwa Bracia y Siostry Spiewaią. Exekwie, Pogrzeby &c. podług Rytuału '
  'Rzymskiego odprawuią się, o ktorych y Administracyi SS. Sakramentow, tudziez Sakramentalium żadnego zdzierstwa'
  ' y extorsyi z ludzi ubogich niebywa, owszem',
  'cze-',
 ],
 '0038_b': [
  'Częstokroć takowe usługi Duchowne darmo bez nayminieyszego wziątku odbywaią się.',
  'Obraz N: M: Panny wspomniony wyzey w Wielkim Ołtarzu wotywami iak nizey pod liczbą 3cia z pobozności ludu '
  'licznie zwłaszcza na Swięto Nawiedzenia y przez Oktawę zgromadzaiącego się ozdobiony; pobozność sama ludzi bez'
  ' zadnego dowodu ma go za słynący łaskami, zadne iednak nieprzyzwoitości dziać się nie zwykły, iako tez innych '
  'Obrazow w Kościele dziwacznych, ani Figur przy drodze nie całych, lub w szmaty odzianych niemasz w tey '
  'Parafij.',
  'Inwentarz Sprzętow y Ruchomości Kościoła tego.',
  'Monstrancya mieyscami pozłacana z melchizedechem złoconym 1. Puszka cała złocista srebrna, z Kamykami y '
  'Portrecikami[?] roznemi 1. Kielichow srebrnych Całko wyzłacanych z patenami 3. Pacyfikał srebrny w Promienie '
  'robiony z Reliquią autentyczną Drzewa Krzyza S: 1. Krzyzyk krysztalowy w srebro oprawny takze z Reliquią '
  'autentyczną Drzewa Krzyza S: 1. Krzyz do Ręku srebrny z sztuczkami pozłacanemi 1. Turybularz z łodką srebrny '
  '1. Ampułek z tacą srebrnych 8. Lichtarzy srebrnych pomnieyszych 6. na przystawę talize Srebrnych 2. Na Mszale '
  'w asamit oprawnym sztuczek srebrnych 12. Ad Viaticum, ad Oleum Infirmorum Vascula srebrne wewnątrz',
  'po:',
 ],
 '0039_a': [
  'pozłacane 2. Krzyz czarny z Osobkami dwoma srebrnemi y Figurą 1. Lampa srebrna 1. Na Obrazie N: Panny Sukienka'
  ' srebrna mieyscami złocona z dwiema złoconemi Koronami 1. Około Ramow obwodka Srebrna z Kwiatkami 1. Przy '
  'Obrazie za zasuwą Wotow 36. na Tabernaculum niedawne małe wota 2. Na Obrazie S: Anioła Stroza w Kaplicy na '
  'pułnoc Sukienka 1. Na tymze Obrazie in Effigie Smae Trinitatis Sukienka Srebrna mała 1. Na S: Izydorze w '
  'Kapliczce Promienie, Pług[?] woty, Pasyika[?] y Sukienka Srebrna 1. w Kaplicy S: Antoniego na Cmętarzu w '
  'Obrazie Malenkim, Ramiki, Votum małe srebrne, y Sukienka srebrna 1. Na Obrazie SS: Benedykta y Bernarda w '
  'Ołtarzu będących Sukienki srebrne 2. Na Figurze Pana Jezusa nad S: Bernardem Votum srebrne 1. Kościoł ten ma '
  'więcey sreber ktorych przedaz na Fabrykę Jego za pozwoleniem Illmi Offici Gnezn: danym w Roku 1789 D: 19 '
  '9bris. Jako Calculo dozwolona iest, ktore podobno nie są ieszcze sprzedane, nie były iednak okazane, przeto iz'
  ' się tu nieznayduią. Lichtarzy cenowych Par 13. Mosięznych para 1. Lampa cenowa 1. Lawaterz z nalewką 1. Tace '
  'cenowe 3. Naczka[?] w Chrzcielnicy 1. Kociełek Cenowy w Chrzcielnicy z pokrywą 1. Puzdełko do Chostyi Cenowe '
  '1. Kociełek miedziany do Wody swięconey 1. Wanna[?] miedziana duza z konewką 1. Do lania Swiec Kociełek '
  'miedziany 1. Kapelusz 1. Cyrkuły do Chostyi i Kommunikantow 2. Zelaza do Opłatkow 2 Koło zelazne do swiec 1. '
  'Łyszka',
  'Bla:',
 ],
 '0039_b': [
  'Blaszana 1. Dzwonkow małych do Ołtarzy 10. Kotłow miedzianych chorowych[?] 2. Na szyi N: P: Maryi w Ołtarzu '
  'Wielkim Perel prawdziwych sznurkow 7. Na szyi P: Jezusa Perel prawdziwych Sznurkow 4. Kapa Materyi Złotey z '
  'listwami srebrn: 1. Kapa druga z Kwiatami złotem i listwami zielonemi Parterowemi 1. Ornat złotem suto '
  'haftowany 1. Ornat złotey materyi z Kolumną srebrną 1. Ornat na lamie haftowaney 1. Ornaty nowe w Kwiatki '
  'srebrem przerabiane 2. Ornaty do używania Częstego. 3. Kapa z Axamitu w kwiaty wybijanego 1. Ornat axamitny z '
  'Kolumną haftowana 1. Ornat cały z Kwiatkami srebrnemi 1. Ornat Parterowy 1. Ornaty w rożne Kwiaty 3. Ornaty '
  'Atłasowe do używania częstego 4. Ornaty adamaszkowe Czerwone z srebrnemi Koronkami 2. Kapa z Kwiatkami '
  'zielonemi na tle białym 1. Ornat z złotemi Kwiatkami y Kolumną haftowaną 1. Ornat Parterowy w kwiatki iedwabne'
  ' 1. Ornatow Używanych Kiteykowych 2. Kapa adamaszkowa w białe kwiaty nowa z Klauzurkami srebrnemi 1. Ornat '
  'Parterowy z Kolumną w kwiaty złote 1. Ornat lamowy srebrny z Kolumną złotą 1. Ornatow z rożney materyi '
  'używanych 4. Kapa Adamaszkowa do reperacyi 1. Ornat nowy Manszestrowy 1. Ornat parterowy z kolumną biała 1. '
  'Ornatow z rożney materyi do używania częstego 6. Ornaty na rożne Kolory zdolne 4. Do tych Apparatow opisanych '
  'znayduią się w rownych garniturach, Wela, Stoły y',
  'inne',
 ],
 '0040_a': [
  'inne rekwizyta.',
  'Alba w złote Kwiaty haftowana 1. Alby Rąbkowe 2. Ordynaryinych 8. Alby z szerokiemi Koronkami kiteyką czerwoną'
  ' podbitemi 2. Komzy Rąbkowych 4. Komze z Koronkami szerokiemi 2. z Płotna cienkiego 4. Tuwalni roznych '
  'iedwabiem y złotem haftow: 5. Obrusow 26. Humeratow 15. Ręcznikow wielkich 5. małych do Ołtarzy 13. '
  'Purifikatery 50. Korporatow z Subkorporatami[?] 16. haftowanych 6. Zasłony złotem y Jedwabiem haftowane 2. '
  'Bursy do Chorych Srebrem haftowane 2. Portatelkow[?] Konsekrowanych nienaruszonych 8. Baldachim z Materyi w '
  'Kwiatki złote 1. Chorągwie Czerwone Wielkie 2. Białe wielkie 2. Czarna 1. Małe 2. Proporce Niebieskie 2. '
  'Czerwony 1. Złoty 1. Zielony 1. Feretra do Noszenia Processyi 3. Tych Feretrach y Chorągwiach Obrazy są '
  'przystoyne. Mszałow Wielkich 5. Mszałow rekwialnych 2. Agendy 3. Apostołki 3. Processyonał 1. Graduał 1. '
  'Antyfonarz z Psałterzem 1. Biblioteki mieyscowey tu niemasz poniewaz Xx. Swoie, lub z Klasztorney Biblioteki '
  'miewaią.',
  'Summaryusz Praw y Dokumentow Kościoła tego.',
  '1463. Bulla Inkorporacyi Kościoła tego Farnego Zagurowskiego Klasztorowi Lędzkiemu Zakonu Cysterskiego[?] od '
  'Piusa II Papieza dana przepisana i legalizowana przy',
  'Ko:',
 ],
 '0040_b': [
  'Kościele tymze zostaie.',
  '1473. Bulli niezony[?] exekucya z Komisyi Marka Kardynała Patryarchy Alexandryiskiego stolicy Apostolskiey '
  'Legata na Osobę Jana Arcy Biskupa Gnieznin: zleconą takze przepisana y Legalizowana przy Kościele. 1473. '
  'Instrument wykonywaiący wspomniony Komis przez Jana Arcy Biskupa Gnieznin: przepisany y Legalizowany przy '
  'Kościele.',
  '1490. Bulla Innocentego VIII potwierdzaiąca Inkorporacyą y iey exekucyą przepisana y legalizowana przy '
  'Kościele. Oryginały tychkaterych[?] dowodow tu okazane w Archiwum Klasztornym Lędzkim chowane bywaią i tam się'
  ' znaydować będą. 1521. Extrakt Wizyty Generalney Jana de Lasco, Arcy Biskupa Gnieźn: tu przy Kościele, '
  'Oryginał zaś w Archiwum Gnieznin: znayduie się. 1640. Instrument Oryginalny tenże przepisany i Legalizowany '
  'Jana Madalinskiego Opata Lędzkiego na Dziesięcinę Zagurowską z wolnym Łowieniem Ryb. na ustępie Lubiec zwanym '
  'Xu Proboszczowi Zagurowskiemu dany znayduie się przy Kościele. 1661 Feria 6ta in Crastino Ascensionis Dni Nri '
  'Jesu Xti in Pyzdry Summa 2000 Zło: Pol: po 7 od sta przez Xta Andrzeja Bieniechiego[?] Proboszcza '
  'Zagurowskiego, na dwie Msze w tydzień za Duszę iego y Rodzicow ex Patrimonio na Szetlewku Lokowana y zapisana,'
  ' extrakt tego iest przy Kościele. 1668 Instrument Oryginalny tenże przepisany i Legalizowany Jana Zapolskiego,'
  ' Opata Lędzkiego',
 ],
 '0041_a': [
  '[...]iego Dziesięcinę na Zagurowie, y pozwolenie łowienia ryb przez Jana Madalinskiego potwierdzaiącey, a '
  'robienie piwa y Gorzałki y tych Propinacya na Gruncie Kościelnym Xu Proboszczowi Zagurowskiemu pozwalaiącey. '
  'Co takze znayduie się przy Kościele. 1722. Dnia 6 Maja w Pyzdrach Summa 1000 Zło Pol: przez Xa Walentego '
  'Zagorowicza[?] na Dobrach niegdyś Niemiatka Mieszczanina Kaliskiego na potrzeby Kościoła lokowana na Synagogę '
  'Pyzdrską przeniesiona, Extrakt znayduie się przy Kościele 1730. Dnia 19 Maja Nadanie y opisanie Circumferencyi'
  ' gruntu Kościołkowo zwanego Jeziorka i Łąki przy nim przez Antoniego Mikołaja Łukomskiego Opata Lędzkiego '
  'Proboszczom Zagorowskim danego, Oryginał w Xiędze Kościelney znayduie się. 1754. 20 Czerwca Skrypt reczny WW '
  'Chełmskich Dobr Łukomia Dziedzicow zaspokoienie y ugodzenie się za Dziesięcinę z Łukomia Kościołowi '
  'Zagorowskiemu należącą przyrzekaiącey. 1756 Feria 2da post Dm Sma Trinitatis in Konin Dekret nakazuiący '
  'uproszenie y sprowadzenie JJWW Prałatow Archi katedry Gnieżn: do ułożenia Kompozyty za Dziesięcinę Łukomską. '
  '1783. Redukcya Mszy SS: do liczby 35 z Prowentu od summy 2000 Zło Pol: na Re[...]ku lokowanych od JO. Xcia '
  'Ostrowskiego Prymasa y Arcy Biskupa Gnieznin: uczyniona Originaliter okazana iest.',
 ],
 '0041_b': [
  'Summaryusz Papierow należących do Bractwa Rozańca Swię: 1617 D: 20 Czerwca Konsens wprowadzenia Bractwa '
  'Rozańca S: do Kościoła Farnego Zagorowskiego przez Jmę X. Łukasza Szamotulskiego S.T.D. y Preora[?] Klasztoru '
  'Poznań: Zakonu Kaznodzieyskiego, Jmę Xa Wolskiemu Tegoż Bractwa Promotorowi, dany Oryginalny znayduie się. '
  '1617 D: 29 Czerwca Zaświadczenie wprowadzonego, wyzey rzeczonego[?] Bractwa przez Jmę Xa Bernarda Wolskiego: '
  'dane, także oryginalne znayduie się. 1619 D: 17 Pazdziernika Potwierdzenie wprowadzonego Bractwa tego przez '
  'Jmę Xa Jerzego Trebnica Prowincyała Prowincyi Pol: Zako: Kaznodzieyskiego, oryginalne znayduie się. 1657 D: 15'
  ' Lipca Konsens Illmi Offi Gnalis Gnesnen. na wystawienie Naysw: Sakramentu y czynienia Processyi w dni '
  'uroczyste N: P: Maryi, i w każdą Niedzielę Miesięczną: oryginalny znayduie się.',
  'Stan Ekonomiczny y Dochodowy Kościoła Farnego Zagurowskiego.',
  'Od południa z strony Kościoła z Cmętarza wychodząc iest plac dosyć obszerny, Ogrodzony, y zamknięty na ktorym '
  'są 3 ogrody, sad i 2 sadzawki, y całe tu budowanie Probostwa; a nayprzod. Rezydencya Drewniana[?] stara, lecz '
  'przed lat 5 zu-',
  'pełnie',
 ],
 '0042_a': [
  'pełnie zreperowana, Guntami pobita po iedney stronie z Izby, Alkierz y Komora przystoynie ozdobione dla Xa '
  'Proboszcza, Po drugiey stronie z Czeladnica y dwiema Komorami, po Trzeci stronie idąc do sadu są dwie Izdebki '
  'dla XX. Wikaryuszow wygodne, za ktoremi iest Spizarnia dobra guntami pobita, z komory maiąca od rezydencyi na '
  'zakąt idąc ku sadzawkom iest Gorzalenka nowa za teraznieyszego Proboszcza także z statkami wszystkiemi przy '
  'studni wystawiona, Dranicami pobita, przy tey także są Kamniki[?] wystawione, a przeciwko Gorzalenki iest '
  'piwnica murowana przed lat 2. zreperowana Guntami osowemi[?] pobita, daley nad sadzawką iest Mielcuszek dobry '
  'dranicami pobity w nim Kocieł y inne statki potrzebne, Suszarnia porządna a w Izbie do Zalewu koryto murowane.'
  ' Od tey Rezydencyi na południe są obory w Okolnym z owczarnia Wozownia y Stayniami przed lat 6, z gruntu '
  'wyreperowane, a po większey części nowe; Przy tych w Linij rowney Chlewy[?], Kurniki y Oborki przed rokiem '
  'znowu wystawione, wszystkie te Budynki pod zamknięciem dobrym. Od tych[?] na Zachod prosto iest szpichlerz nie'
  ' zły dobrze poszyty stodoła nowa, y druga stara zreperowana. Od pułnocy i zachodu z drugiey stron Kościoła Ku '
  'Miasteczku iest plac dosyć także obszerny poczynaiący się w Gorze przy Placach Staw:',
  'Kon:',
 ],
 '0042_b': [
  'Konstantego Orczykowskiego, i Jana Szulakowskiego[?] ciągnie się Juz nizinie wedle placu Morowskiego, y '
  'Kamienia na to będącego do rowu czyli strugi ktora daley zwrociwszy ku południowi plac Xięzy od Gruntu '
  'Mieyskiego dzieli czego opis iest w Xięgach Mieyskich. Na tym placu stoi Karczemka z Staynią, wiezna[?] '
  'Kuznica z statkami wszystkiemi potrzebnemi, osobnym regestrem y Kontraktem opisanemi; Cztery Domki Dla Kowala '
  'y Zagrodnikow a piąty dla Organisty: te wszystkie reperacyi osoblliwie w Dachach iakiey kolwiek potrzebuią, '
  'ktora w krotce nastąpi, do tych domkow maią sobie przyłączone Ogrodki przy cmętarzu przy samych domkach y '
  'między ogrodami Mieyskiemi będące. Na tym placu stoi także szpital blisko Kościoła, stary reperacyi potrzebny '
  'z gruntu, w ktorym będących 6 ubogich mieli zdawna 3 Krowy sobie nadane, Łączki pewne na wyżywienie ich także '
  'ogrodki 3. małe, co w Xięgach Mieyskich iest opisane, a wyznaczeni od Bractwa Rozańca S: Dozorcowie szpitala '
  'nad tym wszystkim baczność maią wreście ci ubodzy iałmuzna sobie daną utrzymuią się. Uposażenie Kościoła tego,'
  ' od założenia, aż do inkorporacyi wcale szczupłe było gdyż podług Wizyty de Lasco miał 2. place wyżey opisane '
  'y 2. włoki roli ktore ciągną się za ogrodzeniem',
  'Probo:',
 ],
 '0043_a': [
  'Probostwa na Południe po prawey stronie drogi drzewieckiey aż do przeców Mieyskich, na zachod zaś od teyże '
  'drogi przez dwa staja do rowu czyli strugi przy placach wspomnioney. Lecz po obięciu w Possesya swoie roznemi '
  'czasami Opaci Lędzcy z konwentem na wysadzonych więcey na te mieysce Zakonnikow, ku wygodzie zbiegaiacego się '
  'ludu do Obrazu N: M: Panny na przyzwoitą zywność y Odziez a inne dochody obmyslali y nadali a nayprzod JXX. '
  'Opaci Lędzcy z Konwentem maiąc sobie do Stołu swego od Fulkona Arcy Biskupa Gnieżn: 1242 nadane Dziesięciny na'
  ' Zagurowie i Łukomiu oddali wprzod Kościołowi tuteyszemu Dziesięcine na Łukomiu, o ktorych wzmiankuie wizyta '
  'de Lasco. Lecz ta od lat kilkudziesięciu będąc w kontrowersyi po roznych Processach wypadł Dekret w Ziemstwie '
  'w Koninie 1756 nakazuiący stronom upuszenie y sprowadzenie JJWW Jchm XX. Prałatow Archi katedry Gnieżn: do '
  'ułożenia kompozyty justa Bullam Urbani VIII. Lecz do tąd nieuskuteczniony. Poźniey nadali drugą Dziesięcinę na'
  ' Zagorowie pozwolili wolnego Ryb łowienia na ustępie Lubies zwanym i innych wylewach, Robienie i szynkowanie '
  'Piwa i gorzałki na gruncie Plebańskim i pewne mieysce zarosłe[?] pod Borem, przy granicy Wrabczynskiey '
  'Jeziorkiem blisko będącym, ktore XX Proboszczowie zakonni wyrudo-',
  'wali',
 ],
 '0043_b': [
  'wali a teraznieyszy dokończył rowy odnowił, y nowe wybił, tam Postawili Dom Dla czeladzi Oborkę, chlewy y '
  'stodoły ktore teraz po wyreperowaniu przez teraznieyszego Proboszcza są dobre i nie w złym stanie Oraz '
  'rzeczeni Opaci przyłączyli dwie nowiny do Rol Plebańskich przy drodze do Łukomia idącey a przy drodze do Lędu '
  'takze z Jeziorkiem Płoczne zwanym, inne takze od początku rozmiedzane są: Karczemna Plebańska zprzeczem, '
  'Obonyńska przy drodze Obonyńskiey, Lauretka, Turkowy[?] y Starłowce Wielkie y małe przy graniey Wrąbczyńskiey '
  'z tych wszystkich których rozmiar y opis w Xięgach Mieyskich teraznieyszy X Proboszcz podług opisu nineyszego '
  'używa spokoynie. Podług Wizyty de Lasco Mieszczanie role maiący płacili stołowego po groszy 2 lub 1. dawney '
  'monety 1538. z Wsiow zaś Oleśnicy Łukomia Kopayna, Drzewic, Wrąbczyna Wielkiego y Łomowa procz Łukomia za '
  'iakąś Komplanacyą dotąd dawaią mesznego, Kmiecie wiert: Żyta tylez Owsa, Młyny Tarszewski y Białobrzeski Żyta '
  'po Wiert: 2. Pułrolnicy po pułwiertela Oboyga zboza, co gdy wszyscy oddadzą uczyni Zyta Korcy Circiter 16 '
  'tylez owsa. Adamierz Wieś Krolewczyzna podług prywatney Kompozyty czyli Reversu odwozi Zyta kop: 4. Jęczmienia'
  ' i Owsa po Kopie 1. Wrąbczynek mały Krolewszczyzna nic nie daie, lecz według tradycyi, zamiast należytości, '
  'takze 1. tamze wyznaczył, i tę X. Proboszcz do',
  'tąd',
 ],
 '0044_a': [
  'tąd posiada, biorąc z niey 2 lub 3 Tercyana[?] a zatym niemasz proporcyi do Dziesięciny snopkowey. Inwentarz '
  'gruntowy z przychowkiem tak w Plebanij iako i na gruncie nowo wyrudowanym Kościołkowo zwanym iest takowy: Koni'
  ' 6. Wołow 12. Krow 12. Jałowego bydła rożnego sztuk 15 Owiec 100. Świni starych 10. gęsi starych 20. Kaczek '
  'starych 12. Kur 30. y ten iest dostateczny; Porządki zaś są Wozy wołowe 3. Fornalski 1. dobrze oprawne w '
  'zelazo Pługi 3. Radeł 6. zewszystkiemi żelaznemi należytościami y inne które zawsze bywaią na gruncie '
  'zostawione. gdy Zakonnik po Zakonniku odbiera w Possesya Probostwo; Wysiew wszystkiego na zimę wychodzi Zyta '
  'Korcy 14. mniey lub więcey według Pola. Pszenicy także Korcy 2. nawiozne[?] Jęczminia Korcy 6. Grochu Korcy 2.'
  ' Prosa Korzec 1. Lnu Korzec 1. Owsa i Tatarki rowno po Korcy 2. Siana z łąk zwyz Opisanych podług pory Roku '
  'dobrey sprząta się formiennych Fornalskich 25. lecz w tym Rku ledwo 12. co często dla suchości albo wylewów '
  'rzeki przytrafia się co roku X. Proboszcz dokupuie trawy na for 8. lub więcey. z Dziesięciny Zagorowskiey '
  'przychodzi Zyta Kop 10. lub 20. Jęczmienia Kop 10 Owsa Kop 8. i inney rożney iarzyny potrosze. Adamierza '
  'według umowy wyżey wzmiankowaney termi czasy za Dziesięcinę daie Zyta Kop 4. Jęczmienia i Owsa po Kopie 1. '
  'Propinacya roczna dochodzi piwa Beczek 40. Gorzałki garcy 60. Stołowego z całey Parafij',
  'Zło:',
 ],
 '0044_b': [
  'Zło: 36. a Akcydensu Kościelnego ex Juribus stolae wynosi do Zło Pol. 200. nareście Intrate tego Beneficium '
  'Summaryusz podany na Komissyi Powiatowey Konińskiey podług Tabelli Oryginalney tu nizey wciągnioney okazuie '
  'Opłata zas takowa Ofiary Dziesiątego Grosza Zło Pol 58. gr 26 XX. Wikaryuszom procz Akcydensow minoris stolae '
  'i wiktu przyzwoitego Zło 200. Czopowego od Propinacyi Zło Pol: 166. mniey lub więcey podług ugody z '
  'kontrahentem. Dymowego Zło 40. Organiscie Zło 50 procz ordynaryi. Parobkom dwiema Zło: 174. Dziewkom dwiema '
  'Zło 72. Wołarkom dwiema Zło 60 reszta dochodu na poprawę y Potrzeby Kościoła, rożnych Rzemieślnikow i na '
  'potrzeby Gospodarskie ledwo wystarcza.',
  'Summaryusz Intraty Plebanij Zagorowskiey w Powiecie Konin: leżącey z mocy Prawa w Rku 1789 31 Lipca spisany i '
  'podany.',
  'Plebania Zagur: | Pszenica | Zyto | Jęczmień | Zyto z Mesznego | Owies z Mesznego | Czynsz Pieniezny | '
  'Propinacya',
  'Wrescencya | Korcy | Miedle | Korcy | Miedle | Korcy | Miedle | Korce | Garn: | Korce | Garn | Zło | Grosze | '
  'Piwa Bcz: | Gorzałki garce',
  'Roku 1785 in 1786 | 4 | 1 | 37 | — | 5 | — | 10 | — | 10 | — | 36 | — | 41 | 50',
  '1786 in 1787 | 3 | 3 | 35 | — | 7 | — | 10 | — | 10 | — | 36 | — | 39 | 60',
  '1787 in 1788 | 5 | — | 29 | 1 | 8 | — | 10 | — | 10 | — | 36 | — | 44 | 56',
  'Summa | 13 | 4 | 101 | 1 | 20 | — | 54 | — | 54 | — | 108 | — | 124 | 166',
  'z Dziesięciny Zagorowskiey.',
  '1785 in 1786 | — | — | 21 | 1 | 10 | 1',
  '1786 in 1787 | — | — | 17 | 3 | 8 | 2',
  '1787 in 1788 | — | — | 20 | — | 9 | 1',
  'Suma | — | — | 59 | — | 28 | —',
  'Kompozyty z Adamierza corocznie. | — | — | 4 | — | 1 | 2',
  'Summa Prowentu 588 Zło: 21 gros: z tego wypada grosz 10ty na Podatek Ziemiański sposobem Zło 58 gr 26.',
  'Stefan',
 ],
 '0045_a': [
  'Stefan Zielonacki Podkomorzy Kaliski Kom: Prez: mpp. A. Adam Bętkowski Kanc: Chodz: Kom: Ignacy Rapacki '
  'Komornik Ziemski Kom: mpp. Adam Bronikowski Szamb: Kom: mpp. Franciszek Zabohrzecki Kom: mpp. Ludwik '
  'Zychliński Kom: mpp. Antoni Mierzejewski Kom: mpp.',
  'Decretum Reformationis',
  'Wieloletnie w Kościele S. Prace nio[?] z pochwały Jmu Xu Pawłowi Wybieralskiemu Jegoz usilne w Ekonomice '
  'gospodarskiey wrządzenia się uwinczaią go. Ktorymi gdy znayduie sposob zaszczycić go, znayduie też i nie mniey'
  ' zalecić Jemuz do uskutecznienia w przeciągu lat 3. Nayprzod w Roku pierwszym Ulepszenie zyskowane[?] ponad '
  'Chorem aby zreperowane było, dach na Wieży lub nowo dany lub stary wyreperowany był: toż Krzyz wyprostowany, '
  'Kapa adamaszkowa wyreperowana była, staroswieckie busta bez autentycznemi Relikwiami iakotez i innych roznych '
  'Swiętych Kości niemaiących autentyku, exponowanie ku czci i chwale mocą Wizyty zabrania się. Prowizores podług'
  ' listu JOo Xp: Xcia Mci aby przy Kościele byli do odbierania akcydensow kościelnych [...]ani mocno zaleca się '
  'aby więcey zaskarzenia i zazalenia od Para-',
  'fia:',
 ],
 '0045_b': [
  'fianow na Jmu XX. Wikaryuszow nie było. w Roku Drugim Karczemki i Domkow Mieszkalnych Kowala i Zagrodnikow '
  'wyreperowanie, Szpitala na mieysce starego z gruntu szpustoszałego nowe wystawienie zaleca się, w Roku zas '
  'trzecim prowizyi od Sum na Synagodze Pyzdrskiey i Wsi Szetlewo mnieyszy zwaney lokowanych dochodzenie i woli '
  'fundatorow dosyć uczynienie nakazuie się z Adamierza Wsi Krolewskiey dochodzenie dziesięciny mocno zaleca się.',
  'Konnotacya Sreber Kaplicy w Łukomiu. Parafij Zagurowskiey',
  'Kielich srebrny wewnątrz pozłacany nowey potrzebuiącey pozłoty 1. Patena wewnątrz dobrze złocona 1. Koron '
  'srebrnych na Obrazie M: Boskiey 2. u Pana Jezusa ukrzyzowanego 1. Nro 3. Wotywka mała u Pana Jezusa Ukrzyz: 1.'
  ' Relikwia S. Cecylij z Autentykiem y Admissa 1. Obrazkow szczerozłotych 2. Zausniczkow srebrnych pozłaczanych '
  'z ktorych z iedney kamień z środku wypadł 2. Ornatow do używania białych 1. Czerwony 1 czarny 1 Wszystkich Nro'
  ' 3. Alba płocienna z Koroną iedwabiem szyta 1. Humerał 1. Obrusow na Ołtarzu 3. Korporał 1. Purifikatery 3. '
  'Ręczników 2. Dzwonek na Wieże 1. w Kaplicy Dzwonkow 2. Paska niemasz. Portatyl w ciągu',
  'Wi:',
 ],
 '0046_a': [
  'Wizyty Gney rewidowany podpisany i zapieczętowany 1. Ampułek szklanych para 1. Mszał dobry 1. Capella deserta '
  'in Villa Myszakow 6 Parochia Zagurowien Heredit: Mgci[?] Stanislai Chełmski Thesaurarii Vchoven: in qua nihil '
  'praeter Campanulam reperit: in Villa Drzewce, ac in Kopoyno Capella parva priuata.',
 ],
}
