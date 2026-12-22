# -*- coding: utf-8 -*-
"""The middle of the entry, added 2026-12-22 (to-do t012). Run once; kept as the record.

    python units/app53170koningr136/intake/middle.py

The house-by-house description of Trąbczyn, Osiny, Łazy and Nowa Wieś, with
the farm buildings at Nowa Wieś: the rest of leaf 121 verso, all of leaf 122
and the top of leaf 122 verso. Read by Claude from enlarged strips of the
scans, against the print of the whole entry in Deresiewicz (ed.), Materiały do
dziejów chłopa wielkopolskiego w drugiej połowie XVIII wieku, vol. III, pp.
8-13 (the editor's photographs T01-T03, in their Books folder), which served
as the second reading. The wording is the manuscript's, not the print's: the
print modernises the spelling. Letters lost in the binding are in square
brackets. "Wizyia" is struck through in the three village headings and is not
transcribed. The catchword at the foot of leaf 122 is not transcribed.

The same day, four readings of the first page that the print and the scan
settle (FIXES_PL below).
"""
import csv
import hashlib
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))
UNIT = os.path.dirname(HERE)
SLUG = 'app53170koningr136'

# ----------------------------------------------------------------- the Polish

# leaf 121 verso, after the malthouse (page 0122_a1)
P2 = """Wieś Trąbczyn.
Idąc z Dwora na wieś po prawej ręce są:
1. Hałupa Dwoiaki za nowem Dworem nowa mieszka w jedny izbie Owczarz, w drugiej izbie strycharz.
2. Hałupka dawna bardzo ktorej reparować nie można mieszka w niej Bartłomiej stangret.
3. Hałupa Troiaki Nowa w dyle łupane a słupy budowana izba z izdebką skonczona ze wszystkiem w ktorych mieszkają w jedny Szymon Hałupnik, w izdebce Janek stangryt z żoną komorne robi izba trzecia skonczona tylko niektorych rzeczy potrzebuje.
4. Hałupa Piotra kmiecia dawna z blochow kostkowych stawiana przyciesi zgniłe pod nią pochylona ku Dworowi jedną stroną Budynki zas insze Gospodarskie dobre.
5. Hałupa Woyciecha Pułrolnika w blochy kostkowe budowana dawna nadpusztoszała z wystawą szczytem zabitem Tarcicami insze budynki Gospodarskie dobre.
6. Hałupa Jana kmiecia w blochy rznięte stawiana przyciesi poupadały pod izbą do szczętu wcale ich nie ma zgniłe z wystawą szczytem tarcicami zabitem Budynki insze Gospodarskie dobre.
7. Hałupa Andrzeja kmiecia w blochy rznięte stawiana przyciesiami zgniłemi pod izbą, sien komora w lepiankę z wystawą z szczytem Tarcicami zabitem y inszemi budynkami Gospodarskiemi dobremi.
8. Hałupa Macieja Pułrolnika w blochy rznięte stawiana przyciesi pod izbą nadgnite komora sien w lepiankę wystawą szczyt tarcicami zabity Insze budynki Gospodarskie dobre.
9. Hałupa Ignacego skotarza w dyle łupane a słupy budowana przy ktorej mieszka komornik.
10. Hałupa Dwoiaki nowa w dyle łupane a słupy budowana dobra ze wszystkiem w jedny izbie mieszka stroz Dworski, w drugi izbie Piotr Hałupnik insze Budynki Gospodarskie dobre.
11. Hałupa Jana Pułrolnika w blochy rznięte budowana nie bardzo dobra przyciesi zgniłe y poszycia całego prawie potrzebuje z gruntu, insze budynki Gospodarskie nie dobre y stare.
Druga strona wsi Trąbczyna od Nowy wsi po prawy ręce
12. Hałupa dwoiaki dawna z gruntu zła z blochow kostkowych budowana w jedney izbie mieszka Michał w drugi izbie Woyciech Kuśmirze Budynki insze Gospodarskie dobre.
13. Hałupa Dwoiaki nowe ze wszystkiem w ktorej mieszka Jakub Pułrolnik w jedney w drugi izbie mieszka Hałupnikow 2. Tomasz y Łukasz insze budynki dobre.
14. Hałupa dwoiaki stara z gruntu zła w ktorej mieszka Woźny Hałupnik w drugiej Płociennik Stanisław czynszowy Budynki insze Gospodarskie dobre.""".split('\n')

# leaf 122 (page 0122_a2), a page new to the holding
P3 = """15. Hałupa Antoniego Pułrolnika y ta reparacyi potrzebuje z blochow kostkowych stawiana izba, sien y komora w dyle łupane z wystawą y szczytem snopkami zabitem insze budynki Gospodarskie dobre.
16. Hałupa Stefana kołodzieja z blochow kostkowych stawiana zła z gruntu nahilona jedną stroną ku kosciołowi także y wirzchem złym y Budynkami Gospodarskiemi złe[mi].
17. Hałupa wedle Xiężego Domku w ktorej mieszka JP. Modlibowski z blochow kostkowych stawiana z gruntu zła począwszy od spodu y z wirzchem.
18. Karczma wielka z izbą wielką z blochow kostkowych, komora y sien w lepiankę pod ktorą przyciesi złe, y poszycia na całym budynku potrzebuje z wystawą szczytem Tarcicami zabitem. Insze budynki Gospodarskie dobre.
19. Hałupa Marcina Hałupnika z blochow kostkowych stawiana ktore pouchodziły z słupow sciany y przyciesi pogniły insze budynki Gospodarskie dobre.
20. Hałupa Dwoiaki na przeciwko karczmy nowa z blochow kostkowych jedna izba w ktorej mieszka Woyciech Hałupnik Druga izba z dylow łupanych w słupy ze wszystkiem gotowa lecz w niej nikt nie mieszka, insze budynki Gospodarskie do[bre].
21. Hałupa Matyasza kmiecia z blochow kostkowych budowana komorą y sienią stare z gruntu złe tak sciany tak y wirzch Insze budynki Gospodarskie dobre.
Kuźnia Kowalska w lepiankę stawiona szkudłami pobita stara pohiliła się na drogę z statkami co potrzebniejszemi Kowalowi y nie wszystkiemi.
22. Hałupa kowalska w ktorej mieszka szwiec teras w dyle a słupy stawiana, nachylona ku Dworowi sciana jedna, także komora, sien y wirzch na niej złe, Insze budynki Gospodarskie y te złe.
23. Hałupa Mielcarza Matyasza z blochow stawiana stara przyciesiami złemi pod izbą komorą y sienią. Insze budynki Gospodarskie dobre.
wsi Osiny
1. Hałupa Stefana Pułrolnika stara nadpusztoszała. Insze budynki dobre gospodarskie.
2. Hałupa Franciszka Hałupnika także dawna zła y reparować się nie da z ktorym mieszka Szczepan komornik. Insze budynki Gospodarskie dobre.
3. Hałupa Franciszka drugiego Hałupnika z blochow stawiane także bardzo zła ze wszystkiem Insze budynki Gospodarskie dobre.
4. Hałupa Andrzeja Pułrolnika z blochow stawiana stara z gruntu zła y prędk[o] reparacyi potrzebuje. Insze budynki Gospodarskie dobre.
5. Hałupa Pawła kmiecia z blochow kostkowych stawiana dobra y insze budynki Gospodarskie dobre.
6. Karczma lub Goscieniec wiezny w ktorym mieszka Jozef, w blochy kostkowe stawiany nie bardzo dawny lecz potrzebuje reparacyi gdyz przyciesi pod izbą pogniły do szczętu komorą y sienią, Stania przy nim wiezna dylami rzniętemi pierzona, wrotami, lecz pod nią prawie przyciesi nie ma pogniły y poszycia całego potrzebuje nad stanią.
wsi Łazow.
1. Hałupa Dwoiaki z blochow kostkowych stara z komorami dwiema pod ktorą przyciesi nie masz bo zgniły y drzewo zprzuchniałe w niej z poszyciem także złym w ktorych w jedny Izbie mieszka Woyciech Hałupnik,""".split('\n')

# the top of leaf 122 verso (page 0123_a1); it follows the last line of P3
P4_TOP = """w drugiej mieszka Łukasz Hałupnik. Insze budynki Gospodarskie do[bre] do obydwu gospodarzy należące.
2. Hałupa Jana Hałupnika nowa z kostkowego drzewa stawiana. Insze [budyn]ki Gospodarskie dobre.
3. Hałupa Kazimierza Kmiecia w blochy stawiana z gruntu zła jak p[rzycie]si tak blochy pognite. Insze budynki Gospodarskie dobre.
Nowywsi folwarczyk.
Folwarczek o dwuch izbach y komorach kuchenką z kosskowego drzewa st[awiany] z wystawką posową z dylow łupanych nad obiema izbami y komorami w [puł] dranicami pobity w puł snopkami poszyty z drzwiami na biegun[ach] wszystkiemi oknami w drewno w jedny izbie dwiema w drugiej tak[ież] jedno tylko drugiego nie masz.
Wozownia z dylow łupanych w słupy stawiana nowa z stanią z jednego [?] z drugiego chlewem z drzwiami u wozowni zas wrot nie masz.
Stodoła z dylow łupanych w słupy stawiana o jednym boiowisku stara w k[torej] się sciany pohiliły ze wsząd poszycia y wrot potrzebuje.
Obory koliste stare w dyle łupane a słupy budowane, niewielkie y te repara[cyi] potrzebują znaczny y wirzchu.""".split('\n')

# after "Wieś Nowa:", before "Olędrów 15" (page 0123_a1)
P4_COTTAGES = """1. Hałupa Grzeska Pułrolnika w blochy kostkowe stawiana z gruntu zła od [spo]du y wirzchem. Insze Budynki Gospodarskie dobre.
2. Hałupa Dwoiaki nowa w ktorych mieszka w jedney Szymek Pułrolnik, w drugiej połowie Rymarz z żoną komornik, także Matusz z żoną kom[ornik].
3. Hałupa Dwoiaki nowa z dylow łupanych w słupy stawiana puł wypirzon[y] dylami, poszyty, puł komina wylepiona y drzwiami do połowy a puł ni[j] dla Hałupnika Karola a w puł ma bydz dla komornika.""".split('\n')

# (page, as it stood, as the scan has it, why)
FIXES_PL = [
    ('0121_a2', 'Stodoły [?]oga od dworu', 'Stodoły Idąc od dworu',
     'the scan has "Idąc", as the print of Deresiewicz reads it: "going from the new manor house"'),
    ('0121_a2', 'Czwarta tukasz i tyta', 'Czwarta takaż y tyla',
     'the scan and the print: the fourth barn is like the third and as much collapsing'),
    ('0121_a2', 'w notami fortkami', 'wrotami fortkami', 'the scan and the print: gates and wickets'),
    ('0121_a2', 'W Tej Gorzalni Garce do[20.?]', 'W Tej Gorzalni Garce 2,',
     'the scan has the figure 2, "one larger, the other smaller", as the print reads it'),
]

# ---------------------------------------------------------------- the English

E2 = """Village of Trąbczyn.

Going from the manor to the village, on the right hand are:

1. A double cottage behind the new manor, new; in one room lives the shepherd, in the other room the brickmaker.

2. A small cottage, very old, which cannot be repaired; in it lives Bartłomiej, the coachman.

3. A triple cottage, new, built of split planks into posts; a room with a small room, finished in every respect, in which live, in one, Szymon, a cottager, and in the small room Janek, the coachman, with his wife, who works as a lodger; the third room finished, only it needs some things.

4. The cottage of Piotr, full farmer, old, built of squared logs; the sill beams rotted under it; leaning toward the manor on one side; the other farm buildings good.

5. The cottage of Wojciech, half-farmer, built of squared logs, old, somewhat dilapidated, with a porch, the gable fastened with boards; the other farm buildings good.

6. The cottage of Jan, full farmer, built of sawn logs; the sill beams under the room have given way entirely, there are none at all, rotted; with a porch, the gable fastened with boards; the other farm buildings good.

7. The cottage of Andrzej, full farmer, built of sawn logs, with rotted sill beams under the room; the vestibule and storeroom of daub; with a porch, the gable fastened with boards, and with the other farm buildings good.

8. The cottage of Maciej, half-farmer, built of sawn logs; the sill beams under the room partly rotted; storeroom and vestibule of daub; with a porch, the gable fastened with boards; the other farm buildings good.

9. The cottage of Ignacy, the cowherd, built of split planks and posts, at which a lodger lives.

10. A double cottage, new, built of split planks and posts, good in every respect; in one room lives the manor's watchman, in the other room Piotr, a cottager; the other farm buildings good.

11. The cottage of Jan, half-farmer, built of sawn logs, not very good; the sill beams rotted, and it needs almost the whole thatch renewed from the bottom; the other farm buildings not good, and old.

The other side of the village of Trąbczyn, from Nowa Wieś, on the right hand:

12. A double cottage, old, bad from the ground up, built of squared logs; in one room lives Michał, in the other room Wojciech Kuśmirze; the other farm buildings good.

13. A double cottage, new in every respect, in which lives Jakub, half-farmer, in one; in the other room live 2 cottagers, Tomasz and Łukasz; the other buildings good.

14. A double cottage, old, bad from the ground up, in which lives the court summoner, a cottager; in the other, Stanisław, a linen weaver, who pays rent; the other farm buildings good."""

E3 = """15. The cottage of Antoni, half-farmer; this one too needs repair; built of squared logs; the room, vestibule and storeroom of split planks; with a porch and the gable closed with bundles of thatch; the other farm buildings good.

16. The cottage of Stefan, the wheelwright, built of squared logs, bad from the ground up, leaning on one side toward the church, also with a bad roof and bad farm buildings.

17. A cottage beside the priest's little house, in which Mr Modlibowski lives, built of squared logs, bad from the ground up, from the bottom and with the roof.

18. A large inn with a large room, of squared logs; storeroom and vestibule of daub, under which the sill beams are bad, and the whole building needs thatch; with a porch, the gable fastened with boards. The other farm buildings good.

19. The cottage of Marcin, a cottager, built of squared logs, whose walls have slipped out of the posts and whose sill beams have rotted; the other farm buildings good.

20. A double cottage opposite the inn, new, of squared logs; one room, in which Wojciech, a cottager, lives; the other room of split planks into posts, ready in every respect, but no one lives in it; the other farm buildings good.

21. The cottage of Matyasz, full farmer, built of squared logs, with storeroom and vestibule, old, bad from the ground up, both walls and roof; the other farm buildings good.

The smithy, built of daub, covered with shingles, old, leaning out toward the road, with the more necessary tools for a smith, and not all of them.

22. The smith's cottage, in which a shoemaker now lives, built of split planks and posts, leaning toward the manor on one wall; also the storeroom, vestibule and roof on it are bad; the other farm buildings, those too, bad.

23. The cottage of Matyasz, the maltster, built of logs, old, with bad sill beams under the room, storeroom and vestibule. The other farm buildings good.

Village of Osiny

1. The cottage of Stefan, half-farmer, old, somewhat dilapidated. The other farm buildings good.

2. The cottage of Franciszek, a cottager, also old, bad and past repair, with whom lives Szczepan, a lodger. The other farm buildings good.

3. The cottage of the second Franciszek, a cottager, built of logs, also very bad in every respect. The other farm buildings good.

4. The cottage of Andrzej, half-farmer, built of logs, old, bad from the ground up, and it soon needs repair. The other farm buildings good.

5. The cottage of Paweł, full farmer, built of squared logs, good; and the other farm buildings good.

6. The inn or hostelry with a through passage, in which Józef lives, built of squared logs, not very old, but it needs repair, for the sill beams under the room have rotted entirely; with storeroom and vestibule; the stabling by it, with a through passage, boarded with sawn planks, with gates, but under it there are almost no sill beams, they have rotted, and the whole thatch over the stabling needs renewing.

Village of Łazy

1. A double cottage of squared logs, old, with two storerooms, under which there are no sill beams, for they have rotted, and the timber in it is decayed, with the thatch also bad; in which, in one room, lives Wojciech, a cottager,

[Translator's note: "Wiezny" (the inn and its stabling) is taken as "wjezdny", with a way through for wagons.]"""

E4_TOP = """in the other lives Łukasz, a cottager. The other farm buildings good, belonging to both householders.

2. The cottage of Jan, a cottager, new, built of squared timber. The other farm buildings good.

3. The cottage of Kazimierz, full farmer, built of logs, bad from the ground up, the sill beams and the logs alike rotted. The other farm buildings good.

The small manor farm at Nowa Wieś.

A small farmhouse of two rooms and storerooms, with a little kitchen, built of squared timber, with a small porch; the ceiling of split planks over both rooms and storerooms; half covered with laths, half thatched with bundles; with doors on pivots, all windows in wood, two in one room, in the other the like, only one, the second is missing.

A carriage house of split planks into posts, new, with stabling on one [?] and on the other a sty with a door; but the carriage house has no gates.

A barn of split planks into posts, with one threshing floor, old, whose walls have leaned on every side; it needs thatch and gates.

Round cowsheds, old, built of split planks and posts, not large, and these need considerable repair, and of the roof."""

E4_COTTAGES = """1. The cottage of Grześko, half-farmer, built of squared logs, bad from the ground up, from below and with the roof. The other farm buildings good.

2. A double cottage, new, in which live, in one, Szymek, half-farmer; in the other half a saddler with his wife, a lodger; also Matusz with his wife, a lodger.

3. A double cottage, new, built of split planks into posts, half boarded with planks, thatched, half the chimney plastered and with doors as to one half; and one half of it for Karol, a cottager, and the other half is to be for a lodger."""

FIXES_EN = [
    ('the remainder lightly strewn with bundles of thatch', 'the remainder thatched with bundles'),
    ('The barns are [away] from the new manor, in the farmyard.',
     'The barns. Going from the new manor into the farmyard, there are these.'),
    ('The fourth, likewise also collapsing to the ground.', 'The fourth, the like, and as much also collapsing to the ground.'),
    ('with [new] gates, good', 'with gates and wickets, good'),
    ('still-pots — one larger, one\nsmaller', 'still-pots: 2, one larger, one\nsmaller'),
]
# translator's notes on readings that are settled now, by the words they open with
DROP_NOTES_EN = ["[Translator's note: 'Lightly strewn", "[Translator's note: '[Away].'", "[Translator's note: 'The fourth, likewise",
                 "[Translator's note: '[New] gates.'", "[Translator's note: Still-pots."]


def paragraphs(text):
    return [p for p in text.split('\n\n')]


def english_pages(pages):
    """The editor's four pages of English (the old list with GAP at the end of the second) -> five pages."""
    first, second, third, fourth = [p.split('\n\n') for p in pages]
    for old, new in FIXES_EN:
        old_flat = ' '.join(old.split())
        hits = [i for i, p in enumerate(first) if old_flat in ' '.join(p.split()) and not p.startswith("[Translator")]
        assert len(hits) == 1, old
        first[hits[0]] = ' '.join(first[hits[0]].split()).replace(old_flat, ' '.join(new.split()))
    for start in DROP_NOTES_EN:
        hits = [i for i, p in enumerate(first) if p.startswith(start)]
        assert len(hits) == 1, start
        del first[hits[0]]
    assert second[-1].startswith('[The description of the village houses'), second[-1][:60]
    second = second[:-1] + E2.split('\n\n')
    at = [i for i, p in enumerate(third) if p.startswith('Fifteen ol')]
    assert len(at) == 1
    third = E4_TOP.split('\n\n') + third[:at[0]] + E4_COTTAGES.split('\n\n') + third[at[0]:]
    return ['\n\n'.join(x) for x in (first, second, E3.split('\n\n'), third, fourth)]


def main():
    corpus = os.path.join(UNIT, 'corpus.txt')
    s = io.open(corpus, encoding='utf-8', newline='').read()
    assert '[PAGE 0122_a2]' not in s, 'already run'
    for pid, old, new, _why in FIXES_PL:
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    a = s.index('[PAGE 0123_a1]')
    s = s[:a].rstrip('\n') + '\n' + '\n'.join(P2) + '\n[PAGE 0122_a2]\n' + '\n'.join(P3) + '\n' + s[a:]
    head = '[PAGE 0123_a1]\nWieś Nowa:\n'
    assert s.count(head) == 1
    s = s.replace(head, '[PAGE 0123_a1]\n' + '\n'.join(P4_TOP) + '\nWieś Nowa:\n' + '\n'.join(P4_COTTAGES) + '\n')
    io.open(corpus, 'w', encoding='utf-8', newline='\n').write(s)

    pages = {'0121_a2': 1, '0122_a1': 2, '0122_a2': 3, '0123_a1': 4, '0123_a2': 5}
    with io.open(os.path.join(UNIT, 'transcription_decisions.csv'), 'a', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        for pid, old, new, why in FIXES_PL:
            key = hashlib.md5(('%s|%s|%s' % (pid, old, new)).encode()).hexdigest()[:8]
            w.writerow([key, SLUG + '-001', pages[pid], old, new, '%s: %s -> %s' % (pid, old, new), 'read on the scan: ' + why])
    print('corpus.txt: %d new paragraphs, %d readings corrected' % (len(P2) + len(P3) + len(P4_TOP) + len(P4_COTTAGES), len(FIXES_PL)))


if __name__ == '__main__':
    main()
