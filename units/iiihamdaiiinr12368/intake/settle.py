# -*- coding: utf-8 -*-
"""The settled page texts of III. HA MdA, III. Nr. 12368, made from the readers' files.

    python units/iiihamdaiiinr12368/intake/settle.py

Each page is reader r1's file (intake/readers/<page>_r1.txt) with the changes
below, each decided on the image where the two readers differed (compare.py)
or where Claude saw a slip. Written to units/iiihamdaiiinr12368/transcriptions/.
A change must be found exactly once on its line; the script stops otherwise.
"""
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
UNIT = os.path.dirname(HERE)

# page: [(line number in r1, old, new)]
SETTLED = {
    '0074_a2': [(16, 'ausgedrückte', 'ausgedruckte'),       # the u has only its bow
                (20, 'Curators', 'Kurators'), (22, 'Curators', 'Kurators'),
                (28, 'Curators', 'Kurators')],
    '0075_a1': [],
    '0075_a2': [],
    '0076_a1': [],
    '0076_a2': [(14, 'sollen —:', 'sollen.:'), (23, 'im Verfolge', '[im?] Verfolge'), (26, 'haben sich', 'haben Sich')],
    '0077_a1': [(5, '[Fürsten?]', 'Fürsten'), (23, '[Fürsten?]', 'Fürsten')],   # so written; "Fürstin" is meant
    '0077_a2': [(12, '[Fürsten?]', 'Fürsten'), (30, 'Rücksichten', 'Rüksichten')],
    '0078_a1': [],
    '0068_a2': [(36, '[3374. 9543 B d41?]', '3374. 9543 B [d41?]')],
    '0069_a1': [],
    '0069_a2': [],
    '0070_a1': [(9, 'Prinzipien', 'Principien'), (19, 'Haupt-Locatoria', 'Haupt-Locatoria,')],
    '0070_a2': [(7, '[Biehling?]', 'Brehling')],
    '0071_a1': [],
    '0078_a2': [(28, 'Pariscenten', 'Paciscenten')],
    '0079_a1': [(31, 'Die', 'die')],
    '0079_a2': [],
    '0080_a1': [],
    '0072_a2': [(17, 'dazu', 'Dazu'), (26, 'publ:', 'publ.')],
    '0073_a1': [(13, '[einmüthigen?]', 'einmüthigen')],
    '0073_a2': [(3, 'Testaments¬', 'Testaments-'), (10, '[Fürsten?]', 'Fürsten'), (16, 'Zinsen,', 'Zinsen;'),
                (25, '2, daß', '2) daß')],
    '0074_a1': [(21, '[G?]Dankelman', 'GDankelman')],        # G and D joined; "G[raf]" is likely but not written
    '0054_a2': [(42, '[Intraß?]. [Kalin?]. [Li?]', '[?]')],
    '0056_a2': [(15, 'Prozeß', 'Proceß'), (20, 'zurückgezogen', 'zurükgezogen'), (30, '[Letztere?]', 'Letztere'),
                (34, '9543[Bde?]41', '9543 Bde 41')],
    '0057_a1': [],
    '0057_a2': [(6, '[nähern?]', 'nähern'), (8, '[+?]', '[?]'), (15, '2,541,813', '2,541,[873?]')],
    '0058_a1': [],
    '0058_a2': [],
    '0059_a1': [],
    '0059_a2': [(3, 'geschwebten', 'geschwebter')],
    '0060_a1': [],
    '0060_a2': [],
    '0061_a1': [],
    '0061_a2': [],
    '0062_a1': [],
    '0062_a2': [(7, '[Bauner?]', '[Brauner?]'), (8, '[Oltmeer?]', '[Oltm…?]')],
    '0063_a1': [],
    '0063_a2': [(10, '[Stoesselschen?]', 'Stoesselscher')],
    '0064_a1': [(5, '[Schlijpaliussche?]', 'Schlipaliussche')],
    '0064_a2': [(2, '[Ottenfusser?]', '[Ottenfohrer?]')],
    '0065_a1': [],
    '0065_a2': [],
    '0066_a1': [(3, 'Scheffler¬', '[Scheffle…?]¬')],
    '0066_a2': [],
    '0067_a1': [(7, '[6310?]', '6370'), (12, 'b. 590 rt', 'b. 590. rt')],   # 7990 less 1620
    '0067_a2': [(6, '[Mussow?]', '[Mu…?]'), (14, '[Grottkger?]', 'Grottkyer'), (16, '[22506?]', '22506'),
                (25, 'Roschdorff [M. G.?]', 'Raschdorff M. [9?]')],
    '0068_a1': [(9, '[Mussow?]', '[Mu…?]')],
    # batch 1; the pencil note's middle word reads "Interess:" or "Intercess:", left in doubt,
    # and the estate's "ą" is made like a "z"
    '0041_a2': [(3, 'Trzbczy¬', 'Trąbczy¬'), (4, '[Lichnow?]¬', 'Lichnow¬'),
                (44, 'Interesse Polen', '[Interess:?] Polen')],
    '0042_a2': [(10, '[Lichnowski?]', 'Lichnowski'), (13, 'Trzbczyn', 'Trąbczyn'), (15, '52. Folus', '32. Folus'),
                (17, '[5?]. May', '[?]. May'), (31, 'Trzbczyn', 'Trąbczyn'), (33, 'Trzbczyn', 'Trąbczyn'),
                (36, '[1830?].', '1830.')],
    '0043_a1': [(12, 'Trzbczyn', 'Trąbczyn')],
    '0045_a2': [(25, 'Interesse Polen', '[Interess:?] Polen')],
    '0047_a2': [(2, 'hochgeneigt[?]', 'hochgeneigt[en?]'), (3, 'pol[n?]ische', 'polnische'),
                (16, 'Hinsicht', 'Rücksicht'), (38, 'Interesse Polen', '[Interess:?] Polen')],
    '0052_a2': [(39, 'Interesse Polen', '[Interess:?] Polen')],
    # batch 2. The capital of „Commission“ on 0029-0033 is the copyist's C (as in „Curator“, unlike the
    # K of „König“), so the word stands with a C
    '0029_a2': [(4, '[Lichnowsky?]', 'Lichnowsky'), (5, '[Grotowskische?]', 'Grotowskische'),
                (9, 'Kommission', 'Commission'), (24, '[c. a.?]', 'e. a.'), (25, 'B [p?]', 'B p[r?]'),
                (28, '[3. g. R?]', 'z. g. R.'), (32, '[De…?] Polen. 23.', '[Interess:?] Polen. 23.\nH')],
    '0030_a1': [(20, '[nowski?]', 'nowski')],
    '0030_a2': [(12, '[Niederst…?]', 'Niederstetter')],
    '0031_a2': [(29, 'Prozesse,', 'Prozeße,')],
    '0032_a1': [],
    '0032_a2': [(15, 'Prozesse', 'Prozeße'), (25, 'müsse,', 'müße,')],
    '0033_a1': [],
    # batch 3
    '0014_a2': [(19, '[c?] a.', 'e. a.'), (22, '[vorgel?]', 'vorgel'), (27, 'Interess:', '[Interess:?]')],
    '0015_a1': [],
    '0015_a2': [],
    '0019_a2': [(39, 'c. a.', 'e. a.'), (44, 'Interess:', '[Interess:?]')],
    '0020_a2': [(2, '[81079?].', '81,079.'), (8, 'Miaczynska', 'Miączynska'), (9, '4000', '42000'),
                (10, '2000', '20000'), (19, '[10?]', '10')],
    '0024_a2': [(18, 'c. a.', 'e. a.'), (26, 'Interess:', '[Interess:?]')],
    '0025_a1': [],
    # batch 4. The consul's copyist writes K as in „Kammerherrn“ („Kommißion“, „Konsulat“); the clerk of 0008
    # writes C („Capita¬lien“), unlike the K of „Königlich“
    '0002_a': [(8, 'Prusimska und', 'Prusimska, und')],
    '0005_a2': [(25, 'No 263.', 'e. a.\nNo 263.'),
                (32, 'v. Miączinska — [Foder…?] S. [Rekm?]: Bevorwortung',
                 'v. Miączinska — [Interess:?] Polen. 23.\n{catchword} Bevorwortung')],
    '0006_a1': [(8, '[Lubowidzki?]', 'Lubowidzki'), (12, '[Niederstetter?]', 'Niederstetter')],
    '0008_a2': [(6, '[Trąp?]¬', 'Trąp¬'), (15, 'Kapita¬', 'Capita¬'), (16, 'preussischer', 'preußischer'),
                (25, '[Niederstetter?]', 'Niederstetter'), (27, '[e. a. M. II u III?]', 'e. a. Vol. II u III'),
                (37, '[P?].', 'F.'), (42, '[Foder…?] S. [Rubm?]:', '[Interess:?] Polen: 23.')],
    '0009_a2': [],
    '0010_a2': [(29, '[Niederstetter?]', 'Niederstetter'), (31, '[e. a. Ab. II u III?]', 'e. a. Vol. II u III'),
                (47, '[Vorgelegt?]', 'Vorgelegt'), (53, '[Foder…?] S. [Rubm?]: 23.', '[Interess:?] Polen. 23.')],
    '0011_a2': [],
}
# Lines of r1 left out: the three dates struck through on the cover, the archive's modern label, and a
# second line of a pencil note now written on one
DROP = {
    '0002_a': [1, 2, 3, 15, 16, 17, 18, 19, 20, 21],
    '0005_a2': [33],
    '0008_a2': [43],
}
# A second look, when the spot sheet was prepared (2026-12-23). The first version of these changes was made
# from views that had returned no picture; every one was checked again the same day on images that showed, and
# those the page does not support were taken back (the pencil note's middle word, „Oltmann“, „M. G.“).
# (old, new), each found exactly once in the page's settled text.
# Draft pages, batch D1 (2026-12-25): the May 1836 draft to Niederstetter
SETTLED.update({
    '0080_a2': [(5, 'Hochwohlgebohren', 'Hochwohlgebohrn'), (7, 'betr.', 'betrf.'), (12, 'Kommission', 'Commission'),
                (13, 'Hochwohlgebohren', 'Hochwohlgebohrn'), (16, '31sten gedt.', '31tn gedtn'), (20, 'Tr\u0105bczyn', 'Trapczyn'),
                (41, 'Staats\u00ac', 'Staats-'), (52, '[K?]. d.', 'K. d.'), (60, 'Nr. 156 B.', 'Nr. 1[6?]6 B.')],
    '0081_a1': [(28, 'bigern', 'biger[n?]'), (43, 'Gem\u00e4\u00dfheit', 'Gem\u00e4sheit')],
    '0081_a2': [(7, 'vorhandenen,', 'vorhandene,'), (20, 'Slawentzitzsch', 'Slawentzit[zsch?]'), (21, 'Kommi\u00df', 'Commi\u00df'),
                (25, 'zweite', 'Zweite'), (37, 'Fideikommisses', 'Fideicommisses'), (48, '[respec?]', 'respec')],
    '0082_a1': [(1, 'respz', 'resp.'), (4, 'Reven\u00fcen', 'Revenuen'), (7, 'Reven\u00fcen', 'Revenuen'), (14, 'la\u00dfen', 'lassen'),
                (15, 'Reven\u00fcen, respz', 'Revenuen, resp.'), (19, 'Commi\u00dfes', 'Commisses'), (39, 'Gemeinschuldner', 'Gemein Schuldner'),
                (41, 'gela\u00dfen', 'gelassen'), (46, 'ven\u00fcen des Fideicommi\u00dfes', 'venuen des Fideicommisses')],
    '0082_a2': [(3, 'respz', 'resp.'), (5, '27ten M\u00e4rz', '27tn May'), (7, '1ten', '1tn'), (13, '1ten', '1tn'),
                (17, '15ten Octobr', '15tn Octbr'), (18, '1ten', '1tn'), (23, 'respz', 'resp.'), (37, 'beschlo\u00dfen', 'beschlossen'),
                (39, 'Proze\u00dfes', 'Prozesses')],
    '0083_a1': [(6, 'Oberlandes', 'Ober Landes'), (7, '16ten', '16tn'), (13, 'Verla\u00dfenschafts', 'Verlassenschafts'),
                (18, 'dan ', 'dann '), (20, '7ten', '7tn'), (23, 'ausgedehnt', 'ausgedehnt,'), (25, 'hat;', 'hat,')],
})


# Draft pages, batch D2 (2026-12-25): the drafts of 23 December 1835, 19 January and May 1836
SETTLED.update({
    '0083_a2': [(27, 'de novo', 'de Novo')],
    '0084_a1': [(12, '15t ', '15tn '), (21, '14t vor. Mts.', '14tn vor Mts.'), (31, 'che an', 'che an,'),
                (34, '15t ', '15tn ')],
    '0049_a2': [(10, '150000', '180000'), (44, 'betrl.', 'betrf.'), (51, '[Ftg.?]', '[Stz.?]'), (53, 'p.', 'p:'),
                (60, '[ium?]', '[?]'), (61, '[Ent.?]', '[Jnb.?]')],
    # 0050: short cross strokes delete "speziellen" and "sonst dazu geeignet erscheinen"; the margin note
    # "solches gestatten" takes their place (lines 32-33 are dropped below)
    '0050_a1': [(2, 'speziellen Verh\u00e4ltni\u00dfe sonst dazu', 'Verh\u00e4ltni\u00dfe solches gestatten,'),
                (3, 'geeignet erscheinen, ', ''), (37, '[Gf.?]', '[Pf?].')],
    '0043_a2': [(1, 'Hochwohlgebohren', 'Hochwohlgebohrn'), (16, '150000', '180000'), (24, 'dar\u00fcber', '\u00fcber'),
                (39, 'Hochwohlgebohren', 'Hochwohlgebohrn'), (46, '[K\u00f6nigs?]', 'K\u00f6nigl.'), (60, '[Grf.?]', '[Jnb.?]')],
    '0044_a1': [(29, 'Betreff', 'betreff')],
    '0044_a2': [(11, 'berichtigt ', 'berichtiget '), (30, '[Gr.?] [23?]/12', '[Gr?]. 23/12'), (32, 'F. 23/12.', '[Pf?]. 23/12.')],
})
DROP.update({'0050_a1': [32, 33]})

# Draft pages, batch D3 (2026-12-25): the drafts of 5 December 1835 to Count Lottum and to Altenstein
SETTLED.update({
    '0035_a2': [(4, 'Trapczyn', 'Tr\u0105pczyn'), (32, 'u. General', 'ud General')],
    '0036_a1': [(19, 'Trapczyner', 'Tr\u0105pczyner')],
    '0036_a2': [(3, 'Regier\u016dgs', 'Regierungs'), (19, 'Jurisdictionsstreit', 'Juririctionsstreit'),
                (32, 'Trapczyn', 'Tr\u0105pczyn'),
                (34, 'fiat [A\u2026?], jung. [wp?]. d[?]', 'fiat [Adjung.?] [wp?]. dr')],
    '0037_a1': [(25, 'da ihrer', 'da, ihrer')],
    '0037_a2': [(16, '[unt.?]', 'unt.')],
    # 0038_a1: the margin passage stands after "d\u00fcrfte." where its sign is; the second after "gehet,"
    '0038_a1': [(21, ', aus', 'aus'), (27, '[Balin?]', '[Balan?]'), (52, 'geistlichen', 'Geistlichen'),
                (54, '[Klh?]', '[Kl\u2026?]')],
    '0038_a2': [(14, 'letzteren', 'lezteren'), (28, 'u. In', 'ud In')],
    '0039_a2': [(18, 'handle,', 'handele,')],
    '0039_a1': [(10, 'da\u00df', 'd\u00df')],
    '0040_a1': [(18, 'Verthei\u00acdigungsschrift', 'Vertheidigungsschrift'),
                (18, 'Juris\u00acdictionsstreite', 'Jurisdictionsstreite'), (20, 'letztere', 'leztere')],
    '0040_a2': [(2, 'Letzteren', 'Lezteren'), (8, '[nun?]', 'nun')],
})

# Draft pages, batch D4 (2026-12-25): the drafts of October and December 1835 on the Lichnowsky claim
SETTLED.update({
    '0025_a2': [(44, '[Wri?]:', 'bei:'), (49, 'Polen 13', 'Polen [23?]')],
    '0026_a1': [(5, '[erw\u00e4hnter?]', 'erw\u00e4hnter'), (7, 'Chrysto[w?]\u00ac', 'Chrystow\u00ac'),
                (16, 'letzterer', 'lezterer'), (30, "[in'trg.?]", "[u'trz.?]")],
    '0026_a2': [(23, 'Erkanntni\u00dfe', '[Erkanntni\u00dfe?]')],
    '0027_a1': [(5, 'bei welcher', '[bei?] welcher'), (9, 'von auf', '[von?] auf'),
                (11, 'angetasteten[?]', 'an[getasteten?]'), (21, '[einem?]', 'einem'),
                (26, 'einestheils', 'einertheils')],
    '0027_a2': [(3, 'derntheils', 'dertheils'), (9, 'gleichendes[?]', '[gleichendes?]'),
                (11, 'Lichnowsky[?]', 'Lichnowsky'), (27, 'Ei[?]', '[Ei?]')],
    '0033_a2': [(1, 'Generalkonsul', 'Generalconsul'), (10, 'darinen[?]', '[darinen?]'),
                (35, 'Tr\u0105pczyn[?]', 'Tr\u0105pczyn'), (39, 'Sky. n.', '[Stg.?] v.'), (42, '2[3?]', '23')],
    '0034_a1': [(3, 'und des', 'ud des'), (8, 'worden', '[worden?]'), (10, 'Juni', 'Juny'),
                (14, 'Schulden und', 'Schulden ud'), (22, 'und demnach', 'ud demnach')],
    '0034_a2': [(7, '[fraz?]', '[frag.?]'), (18, 'Commission,', 'Kommission,'),
                (21, '[nach?]', '[g\u2026?]')],
    '0035_a1': [(2, 'zu stellen', 'zustellen'), (5, 'hiedurch', 'hierdurch'),
                (28, 'er und', 'er ud')],
})

# Draft pages, batch D5 (2026-12-25): the last six, 0006_a2 to 0022_a1
SETTLED.update({
    '0006_a2': [(34, '[mdg?]/[1?]:', '[md H?]:'), (41, '[H\u2026?]', '[\u2026?]'), (42, '& folg.', '& [jung?].'),
                (46, '[Im III/7?]', '[En?] III/7')],
    '0016_a2': [(1, '11ten September 1831', '11sten September 1834'), (44, 'ferzert?', 'Herz[\u2026?]'),
                (45, '[wersch.?] [Lin?] d.', 'warsch. [Liq?]. S.')],
    '0017_a1': [(15, 'Wunsche', 'W\u00fcnsche[n?]')],
    '0017_a2': [(3, 'neralKonsuls', 'neralConsuls')],
    '0021_a2': [(11, 'GeneralKonsul', 'GeneralConsul'), (15, '[?]', '[jen?]'), (19, 'in der in', 'in der, in'),
                (36, '[Ft?]', '[Jkt?]'), (51, 'vorgeleg[t?]', 'vorgelegt')],
    '0022_a1': [(15, '[Kn?]', '[En?]')],
})
# the cross strokes under a finished draft and a single paraph stroke are not words
DROP.update({'0006_a2': [47], '0017_a1': [9]})

LATER = {
    # 0014 to 0032: the integrity check (2026-12-25)
    '0014_a2': [('[5853?]', '5853')],
    '0020_a2': [('unterm 10 September', 'unterm 1[0?] September')],
    '0032_a1': [('hierselbst', 'hieselbst')],
    # 0042 to 0052: the integrity check (2026-12-25)
    '0042_a2': [('No 90187.', 'No 90,187.'), ('und 32. Folus', 'und [32?]. Folus')],
    '0043_a1': [('in Hinsicht ihres', 'in Rücksicht ihres'), ('Orłowski.', '[Orłowski?].')],
    '0047_a2': [('4/16t', '4/[16?]t'), ('N. 166 B pr 7', 'N. 166 B p d 7')],
    '0052_a2': [('N. 3783 B pr 6', 'N. 3783 B p d 6')],
    '0005_a2': [('pr. 1e Januar', 'pr. 1[2?] Januar')],
    # 0009, 0010: the integrity check against the blind reading (2026-12-25), each seen on the page image
    '0009_a2': [('[Niderstetter?]', 'Niderstetter'), ('Hochwohlgeboren.', 'Hochwohlgeborn.'),
                ('Euer Hochwohlgeboren Schrei', 'Euer Hochwohlgeborn Schrei')],
    '0010_a2': [('Acten und w.', 'Acten und ev.')],
    '0045_a2': [('[Altmann?]', 'Altmann'), ('20000. Rthlr:', '20000. Rrthlr:'),
                ('N. 11 B pr 2', 'N. 11 B p d 2')],
    '0054_a2': [('[Ps.?] pr:', 'B. pr:'), ('[e. a.?] vol. III', 'e. a. vol. III'),
                ('[Miaczinska?] — [?]', 'Miączinska — [Interess:?] Polen: 23.')],
    '0057_a2': [('[873?]', '873')],
    '0059_a1': [('[13?]t', '13t')],
    '0060_a2': [('[Slawentzitz?]', 'Slawentzitz'), ('[Ruprechtschen?]', 'Ruprechtischen')],
    # the readings answered on the spot sheet by the editor (2026-12-23) are applied here
    '0061_a1': [('[tawsky?]', 'tawsky')],
    '0062_a1': [('[Panofnasche?]', 'Panofnasche'), ('[Siebert?]', 'Siebert'), ('[Sinne?]', 'Sinne')],
    '0062_a2': [('[Fürst?]', 'Fürst'), ('[Brauner?]', 'Bruner'), ('[2220?]', '2220')],
    '0063_a2': [('[Kaffetier?]', 'Kaffetier')],
    '0064_a2': [('[5900?]', '5900'), ('[Ottenfohrer?]', 'Ottenfosser')],
    '0065_a1': [('[Wegl?]', 'Weyl')],
    '0065_a2': [('[Kuchsche?]', 'Kuchsche'), ('[26791?]', '76791')],
    '0066_a1': [('[Scheffle…?]', 'Scheffler')],
    '0067_a1': [('[2?] 1/2', '2 1/2'), ('[Grottk?]', 'Grotta')],
    '0067_a2': [('[Kühschmalz?]', 'Kühschmalz')],
}
# The integrity check against the blind reading, from page 0058 on (2026-12-25), applied after LATER.
CHECK = {
    '0058_a2': [('geradehin', 'gradehin')],
    '0059_a1': [('Slawencitz', 'Slawenc[z?]itz')],
    '0060_a1': [('Fascicul ist am', 'Fascicel ist am'), ('ab agnitionem', '[ab?] agnitionem')],
    '0060_a2': [('Slawentzitz', 'Slawen[t?]zitz')],
    '0063_a1': [('Fascicul ist in', 'Fascicel ist in')],
    '0063_a2': [('Breitnersche', '[Breitnersche?]')],
    '0065_a1': [('[?] Giesche', '[v?] Giesche')],
    '0065_a2': [('6 proc.', '6 proCt')],
    '0066_a1': [('Namen der Liquidanten', 'Namen des Liquidanten')],
    '0076_a2': [('Schuldtilgungsfond', 'Schuldentilgungsfond')],
    '0074_a2': [('der Fürst\nHohenloheschen Liquidations', 'der Fürst\nv Hohenloheschen Liquidations'), ('Friedrich Ludwig Hohenlohe,\nsondern', 'Friedrich Ludwig v Hohenlohe,\nsondern')],
    '0075_a2': [('zu dem Hohenlohe', 'zu dem v Hohenlohe')],
}
# The signature stands under the date on the page; the reader put it after the address.
# page: (line number of the signature, the line it follows)
MOVE = {
    '0041_a2': (36, 29),
    '0045_a2': (18, 7),
    '0047_a2': (28, 22),
    '0052_a2': (24, 17),
    '0019_a2': (37, 30),
}


def settled(page):
    with io.open(os.path.join(HERE, 'readers', page + '_r1.txt'), encoding='utf-8-sig') as f:
        lines = f.read().replace('\r', '').rstrip('\n').split('\n')
    for n, old, new in SETTLED[page]:
        hits = lines[n - 1].count(old)
        assert hits == 1, '%s line %d: %r found %d times in %r' % (page, n, old, hits, lines[n - 1])
        lines[n - 1] = lines[n - 1].replace(old, new)
    for n in sorted(DROP.get(page, []), reverse=True):
        del lines[n - 1]
    if page in MOVE:
        n, after = MOVE[page]
        lines.insert(after, lines.pop(n - 1))
    # the dashes of the money columns and of punctuation are the edition's long dash, the taler sign is one
    # form ("rt"), a ditto mark is „ and y with two dots is written y, as elsewhere in the edition
    lines = [re.sub(r'(?<=[\s|])"(?=[\s|]|$)', '„', re.sub(r'\brtl\b', 'rt', l.replace(' – ', ' — ').replace('ÿ', 'y')))
             for l in lines]
    text = '\n'.join(lines)
    for old, new in LATER.get(page, []) + CHECK.get(page, []):
        assert text.count(old) == 1, '%s: %r found %d times' % (page, old, text.count(old))
        text = text.replace(old, new)
    return text.split('\n')


if __name__ == '__main__':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    out = os.path.join(UNIT, 'transcriptions')
    os.makedirs(out, exist_ok=True)
    for page in SETTLED:
        with io.open(os.path.join(out, page + '.txt'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(settled(page)) + '\n')
    print(len(SETTLED), 'page(s) written')
