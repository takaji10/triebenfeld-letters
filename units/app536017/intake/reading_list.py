# -*- coding: utf-8 -*-
"""The three further entries of APP 53/6/0/-/17: the spot sheet of their useful passages.

    python units/app536017/intake/reading_list.py
    python pipeline/review/queries.py --unit app536017 --sheet reading_list_2026-12-01.csv

The editor (2026-12-01, to-do t926): show only the parts of the entries that are
unique, not the standard formulas. Each row is one passage cut from the raw
scans (BOX: the leaf's side of the opening, then the crop, in pixels of the
original), Claude's reading of it at high zoom (2026-12-01, against the two
readers of intake/test_reading_2026-11-28/) and what it says. Writes into
review/app536017/ (not in the repository). Nothing here is the edition's text
until the editor has answered.
"""
import csv, io, os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
RAW = ('J:/Documents/Archive/Genealogy/References/Poznań State Archives/'
       'Inscriptiones, relationes, decreta [inducta] 1589 (53.6.0.-.17)/53_6_0_-_17_762568%s.jpg')
LEAF = {'27v': ('65', 0), '28': ('65', 1700), '28v': ('66', 0), '29': ('66', 1700)}
F = 1.273
E1, E2, E3 = ('Entry 1, "Lukomski Visionem" (leaf %s)', 'Entry 2, "Thrampczinskich Visio" (leaf %s)',
              'Entry 3, "Eorundem Visio" (leaf %s)')
ROWS = [
 ('e1-parties', E1, '27v', (640, 850, 540, 1340),
  'In causa et actione iudiciaria huc in iudicium presens terrestre Coninense ex citatione literali terrestri iudicialiter introducta, qua Nobilis Albertus Orsza Thrampczinsky ex interesse suo Actor Nobilem Stanislaum Lukomsky citatione secunda post penam contumacie citavit, pro eo quia ipse',
  'Albertus Orsza Trąmpczyński sues Stanislaus Łukomski, summoned a second time after a penalty for not appearing.'),
 ('e1-pond', E1, '27v', (830, 930, 540, 1340),
  'anno presenti constructo stagno cum certis vicinis suis, cum quibus sibi salvam actionem agendi reservavit, in hereditate ville Lukom',
  'Łukomski built a pond at Łukom this year with certain neighbours of his, against whom Albertus keeps the right to sue separately. (The earlier readers had "anno proximo" and "certis viris".)'),
 ('e1-flood', E1, '27v', (925, 1075, 540, 1340),
  'quo stagno eidem Actori, quantum ad interesse eius pertinet, ingentem quantitatem sylve et borre, pascuorum sterilium necnon pratorum per nimiam detentionem aque in eisdem hereditatibus villarum Thrampczino, Nowawiesz et Oszini in districtu Coninensi sitis, alias',
  'By holding back too much water the pond flooded forest, pine wood, barren pastures and meadows on Trąbczyn, Nowa Wieś and Osiny.'),
 ('e1-polish', E1, '27v', (1030, 1185, 540, 1340),
  'zalial drzewa pospolithego rodzaynego, dembiny, buchiny, jeszyeniny, them zalyewkyem poszuszel, do budowania y do barczi godnego',
  'The Polish: he flooded common fruit-bearing trees, oak, beech and ash, and by that flooding dried them out, timber fit for building and for beehives in trees (barć). Especially "jeszyeniny" (ash), "poszuszel" and "barczi".'),
 ('e1-damages', E1, '27v', (1150, 1265, 540, 1340),
  'Faciendo premissa in grave damnum et iniuriam Actoris, Estimationis ad Decem millia florenorum [struck out: pecunie polonicalis] Hungaricalium puri auri et iusti ponderis, et totidem damni',
  'Valued at 10,000 florins, "of Polish money" struck out and "Hungarian, of pure gold and just weight" written; the same again in damages.'),
 ('e2-parties', E2, '28', (695, 890, 120, 860),
  'Super citationem literalem terrestrem Coninensem, qua Nobiles Nicolaus et Joannes Thrampczinsczy, fratres germani[s], Nobilem Albertum Thrampczinski Orsza in Thrampczino sortis eius heredem citaverunt secundo post penam contumacie, pro eo quia ipse',
  'The full brothers Nicolaus and Joannes Trąmpczyński sue Albertus Trąmpczyński Orsza, heir of his share in Trąbczyn.'),
 ('e2-pond', E2, '28', (885, 1045, 120, 860),
  'stagnum commune et indivisum in fluvio seu gurgite inter villas Thrampczino et minus Sethliewo antiquitus consistens, quam tam pater suus quam ipsorum Actorum commune et indivisum habuerunt et eodem communiter et indivise per medium utifruebantur, nuper',
  'A pond of old standing, common and undivided, in the stream between Trąbczyn and Lesser Szetlewo, held by his father and the plaintiffs\' father alike, each with half the use.'),
 ('e2-seizure', E2, '28', (1035, 1150, 120, 860),
  'temere, rebelliter ac violenter solusmet ipse totalem et integram medietatem ipsorum eiusdem stagni indivisi occupavit, occupat, possedit, et eisdem Actoribus deoccupare de bono esse non vult',
  'Albertus alone has lately seized by force the plaintiffs\' whole half of the pond and will not give it up.'),
 ('e2-damages', E2, '28', (1120, 1225, 120, 860),
  '[?] occupationem eiusdem stagni taxantes ad Mille Marcas polonicales, et totidem damni',
  'The brothers put the seizure at 1,000 Polish marks, and the same again in damages. The word before "occupationem" (end of the line above) is not read: "Quam", "Quandam"?'),
 ('e3-parties', E3, '28v', (655, 960, 670, 1410),
  'Exortis partium infrascriptarum Controversiis super citationem literalem terrestrem Coninensem, qua Nobiles Nicolaus et Joannes Thrampczinscze Orszowie de minori Sethliewo sortium suarum heredes, fratres germani, filii vero et successores legitimi olim Nobilis Nicolai Thrampczinski Orsza, Actores, Nobilem Albertum Thrampczinski Orsza in Thrampczino et alibi sortis eius heredem citaverunt secundo post penam contumacie, pro eo quia ipse temere, rebelliter ac violenter predii Drzezgi',
  'The brothers are heirs of their shares in Lesser Szetlewo, sons of the late Nicolaus Trąmpczyński Orsza; the suit is over the manor farm of Drzezgi.'),
 ('e3-division', E3, '28v', (930, 1180, 670, 1410),
  'proprii Actorum patris ipsorum, inter patrem suum ac Actorum necnon tertium patruum divisione perpetua cessi, non modicam quantitatem aratorum agrorum et pratorum, zaroszly, bene notabilium sulcorum, in eisdem zaroszliach, predium Drzezgi semper in hereditate Thrampczino consistens antiquitus pertinens et patrem Actorum vigore divisionis perpetue spectans et pacifice possessorum, videlicet in longitudinem',
  'Drzezgi fell to the plaintiffs\' father in a perpetual division between his (Albertus\'s) father, the plaintiffs\' father and a third, an uncle. Ploughland, meadows and thickets (zarośla). Especially "tertium patruum": a third brother.'),
 ('e3-bounds', E3, '28v', (1150, 1330, 670, 1410),
  'incipiendo a granitie Kurowo, Sethlyewo et Biskupicze, tendendoque per fluvium qui cadit in lacum dictum Harmyn, et ex lacu Harmyn dicto usque in stagnum commune et indivisum in hereditate Trampczino iacens, a stagno vero usque ad granities minoris et maioris',
  'The bounds: from the boundary of Kurowo, Szetlewo and Biskupice along the river that falls into the lake called Harmyn (or Garmyn?), from the lake to the common pond, from the pond to the bounds of Lesser and Greater Szetlewo. Are "Kurowo", "Biskupicze" and "Harmyn" right?'),
 ('e3-breadth', E3, '28v', (1290, 1460, 670, 1410),
  'Sethliewo, pratis paratis y zaroslimy laukamy predii dicti Drzezgi; ad latitudinem vero ab agris eiusdem predii per Actores hucusque aratis et cultis usque ad stagnum prefatum commune,',
  'Cleared meadows and overgrown ones (the Polish "zarosłymi łąkami"); in breadth from the fields the plaintiffs have ploughed until now to the common pond.'),
 ('e3-taken', E3, '29', (270, 405, 120, 860),
  'in eadem hereditate Trampczino iacens, nuper, ut premissum est, actoribus eiusdem predii illorum proprii antiquitus pacifice possessi violenter occupavit, ademit et possedit, et sibi Actorum fundum appropriat; quam suam huiusmodi violentam predii suprascripti cum pratis Actorum occu-',
  'Albertus has lately taken the farm and its meadows by force and makes the plaintiffs\' land his own.'),
 ('e3-damages', E3, '29', (365, 485, 120, 860),
  '-pationem et ademptionem ipsi Actores taxarunt sibi ad quatuor millia florenorum pecunie polonicalis, et totidem damni',
  'The plaintiffs put it at 4,000 florins of Polish money, and the same again in damages. The figure is written "quor", read as "quatuor": is it?'),
]
KEEP = 'The reading is right'


def main():
    rev = os.path.join(ROOT, 'review', 'app536017')
    os.makedirs(os.path.join(rev, 'spot_img'), exist_ok=True)
    out = []
    for key, head, leaf, (y0, y1, x0, x1), la, sense in ROWS:
        scan, dx = LEAF[leaf]
        im = Image.open(RAW % scan)
        im = im.crop((dx + int(x0 * F), int(y0 * F), min(im.width, dx + int(x1 * F)), int(y1 * F)))
        im.resize((im.width * 3 // 2, im.height * 3 // 2)).save(
            os.path.join(rev, 'spot_img', key + '.jpg'), quality=88)
        out.append({'key': key, 'unit': 'app536017', 'letter': '1', 'line': '1', 'word': '',
                    'summary': head % leaf + ': ' + la, 'options': KEEP, 'note': sense, 'image': key + '.jpg'})
    with io.open(os.path.join(rev, 'reading_list_2026-12-01.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, list(out[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(out)
    print(f'{len(out)} passages: review/app536017/reading_list_2026-12-01.csv')


if __name__ == '__main__':
    main()
