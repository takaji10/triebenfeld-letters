# -*- coding: utf-8 -*-
"""APP 53/17/0/-/Konin Gr.150: from the editor's scan to the edition.

    python units/app53170koningr150/intake/holding.py [--crop] [--write] [--english] [--cache] [--summaries]

The steps are courtbook.holding_main's (pipeline/intake/courtbook.py). This
file is the record of what was done to this holding.

One scan (0294.jpg), one page, leaf 294 of "Relationes-oblatae [protocollon]
1781", from the archive's online unit
(https://www.szukajwarchiwach.gov.pl/en/jednostka/-/jednostka/982237); page id
0294_a. The editor has no other image (2026-11-29). One document.

The text. No transcription existed. Claude read the page from enlarged bands
(first_pass.txt); a blind Sonnet reader read it from enlarged half-width strips
and agreed on every figure, name and word of weight (21000, 1781, "adora"). The
editor answered all thirteen questions of the spot sheet and read through every
line (first_pass_spec.py; first_pass_answers.json): everything as it stood but
"Prusimskie" for "Pruzimskie". text.txt is the first pass with that answer and
the line ends marked; from it --write makes corpus.txt.

The clerk's p: a straight stroke is per, a tail pro, a loop round the p prae.
The marks at the right edge of lines 2 to 4 ("ij", "r a") belong to the leaf
behind; the brown strokes across lines 9 to 11 and the brown dashes lower down
are no deletion (the editor).
"""
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(ROOT, 'pipeline', 'intake'))
import courtbook  # noqa: E402

SLUG = 'app53170koningr150'
REF = 'APP 53/17/0/-/Konin Gr.150'
RAW = r"J:\Documents\Archive\Genealogy\References\Poznań State Archives\Relationes-oblatae [protocollon] 1781 (53.17.0.-.Konin Gr.150)"
SCANS = [('0294.jpg', None, '0294_a', None)]
SKIP = ()
LEAF = {'0294_a': '294'}
DOCS = [(1, ['0294_a'])]
ROWS = []


def read_source():
    out = []
    for ln in io.open(os.path.join(HERE, 'text.txt'), encoding='utf-8').read().splitlines():
        if ln.strip() and not ln.startswith(('#', '@')):
            out.append(ln.split(' ', 1)[1])
    assert len(out) == 33
    return {(1, '0294_a'): out}


EN = '\n\n'.join([
    'Stanisław August, by the Grace of God King of Poland, etc.',
    'To you, the Illustrious Right Honourable Antoni Prusimski, Starost of Niszczewice, Knight of the Order of Saint Stanislaus, '
    'heir of the estates of Trąbczyn and others, concerning all your estates generally, we command that you appear in person and '
    'peremptorily before the court of the field inspection which is to come onto the ground of the estates of Grab by force of a '
    'decree of the Tribunal, at the term of the field inspection to be held on the Monday after the solemn feast of holy Pentecost, '
    'at the instance of the Right Honourable Stefan Zielonacki, Judge of the Kalisz Land Court, the Plaintiff, who, adhering to his '
    'documents, cites, or rather summons, you to attend the term of the field inspection adjudged by the decree of the Tribunal on '
    'the ground of the estates of Grab, and to pay to him, the Plaintiff, the sum of 21,000 Polish złoty, contracted from himself, the '
    'Plaintiff, by the late Right Honourable Katarzyna, born Rozdrażewska, by her last marriage Prusimska, your uncle\'s wife, to '
    'discharge the burden due to the late Right Honourable Zakrzewska, born Prusimska, wife of the Judge of the Land Court of Brześć in Kujawy, your aunt, and '
    'paid to your said aunt by means of a decree of the Tribunal, together with the interest withheld; and to bring the jewels, stock '
    'and grain seized beforehand by you at her death in the estates of Trąbczyn into the mass of the estate of the said late Right '
    'Honourable Prusimska, born Rozdrażewska, by means of a proof on oath, to be furnished by you, that they have been brought in.',
    'You are cited, therefore, or summoned, to see and hear yourself bound to the payment of the above-mentioned sum with the interest '
    'withheld, and compelled to bring in and restore the jewels, stock and grain seized beforehand at her death, and the rest to be '
    'decreed, established and adjudged against you as the law, justice and the present matter require; you shall obey and answer in '
    'court. Given at Piotrków, on the Monday next after the Palm Sunday of Lent, in the year of the Lord 1781.'])


def english():
    return {1: [EN]}


S = {
 1: ('Im Namen König Stanisław Augusts, am 9. April 1781 in Petrikau, lädt Stefan Zielonacki, Richter am Landgericht Kalisch, Antoni Prusimski, Starost von Niszczewice und Erbherrn von Trąbczyn, vor das Gericht, das auf ein Dekret des Krontribunals hin am Montag nach Pfingsten auf dem Grund des Gutes Grab tagen soll. Er erhebt zwei Forderungen. Prusimski soll ihm mit den vorenthaltenen Zinsen 21.000 Złoty zahlen, die nach Zielonackis Darstellung Katarzyna Prusimska, geborene Rozdrażewska, die verstorbene Frau von Prusimskis Onkel, bei ihm aufgenommen hatte, um eine Forderung von Prusimskis verstorbener Tante Zakrzewska, geborener Prusimska, abzulösen, und die der Tante aufgrund eines Dekrets des Tribunals ausgezahlt worden waren. Außerdem soll Prusimski den Schmuck, das Inventar und das Getreide, die er, so Zielonacki, bei Katarzynas Tod auf Trąbczyn an sich genommen hatte, ihrem Nachlass zurückgeben und das beeiden.',
     'In the name of King Stanisław August, at Piotrków on 9 April 1781, Stefan Zielonacki, judge of the land court at Kalisz, cites Antoni Prusimski, Starost of Niszczewice and heir of Trąbczyn, before the court that a decree of the Crown Tribunal had ordered to sit on the ground of the estate of Grab on the Monday after Pentecost. He makes two claims. Prusimski is to pay him, with the interest kept back, 21,000 złoty that, by Zielonacki\'s account, Katarzyna Prusimska, born Rozdrażewska, the late wife of Prusimski\'s uncle, had borrowed from him to discharge a claim of Prusimski\'s late aunt Zakrzewska, born Prusimska, and that had been paid to the aunt by a decree of the Tribunal. Prusimski is also to restore to Katarzyna\'s estate, and to swear to it, the jewels, stock and grain that, Zielonacki says, he had taken at Trąbczyn at her death.'),
}
HOW = ('written in the working session from the Latin\n# (intake/holding.py, 2026-11-29).')

if __name__ == '__main__':
    courtbook.holding_main(globals())
    if '--english' in sys.argv:         # write_doc_yml counts only the old "[uncertain: ...]" mark
        import yaml
        f = os.path.join(HERE, 'translation', 'doc1.yml')
        d = yaml.safe_load(io.open(f, encoding='utf-8'))
        for pg in d['pages']:
            pg['marker_count'] = len(re.findall(r'\[\?\]|\[\.\.\.\]', pg['en']))
        with io.open(f, 'w', encoding='utf-8', newline='\n') as out:
            yaml.safe_dump(d, out, allow_unicode=True, sort_keys=False, width=100)
