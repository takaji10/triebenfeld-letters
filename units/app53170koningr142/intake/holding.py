# -*- coding: utf-8 -*-
"""APP 53/17/0/-/Konin Gr.142: from the editor's scans to the edition.

    python units/app53170koningr142/intake/holding.py [--crop] [--sheet] [--write]
                                                      [--english] [--cache] [--summaries]

The steps are courtbook.holding_main's (pipeline/intake/courtbook.py). This
file is the record of what was done to this holding.

The images. Four scans of leaves 105a to 105d of "Relationes-oblatae
[protocollon] 1770-1773", from the archive's online unit
(https://www.szukajwarchiwach.gov.pl/en/jednostka/-/jednostka/982228):

    105a.jpg   leaf 105a recto, one page                  0105_a1
    105b.jpg   leaf 105a verso | leaf 105b recto          0105_a2  0105_b1
    105c.jpg   leaf 105b verso | leaf 105c recto          0105_b2  0105_c1
    105d.jpg   leaf 105c verso | leaf 105d recto          0105_c2  0105_d1

There is no image of 105d verso (the editor, 2026-11-29). 105b verso is the
outside of the folded paper, with two words written across it; it is turned a
quarter to the left after the cut (the editor), by turn_endorsement() below,
each time --crop runs.

Two documents (the editor, 2026-11-29): two separately written and signed
copies of one act, the delivery of possession of the Lusnia wood of 4 November
1771 (a third, Kalisz Gr.414, was in the edition already), each with the Konin
office's note of its entry on 2 December 1771 set apart (office_notes.yml).

The text. No transcription existed. Claude read the seven pages from enlarged
bands (first_pass.txt), with a led Sonnet reader; blind Sonnet readers read
the same pages, and could not read the fast hand of document 1 (WORKING_NOTES,
"Konin Gr.142"). The editor answered a spot sheet of the doubtful places
(first_pass_spec.py; first_pass_answers.json) and read through part of the
whole text; they did not read the rest ("it looks very good overall",
2026-11-29). text.txt is the first pass with the answers put in and the line
ends marked; from it --write makes corpus.txt.

How the answers were taken:
- "Effthman", "Wetner", "Tulka", "Fulwarskie / Fulwierskie", "Łomowa",
  "Elapso 1771" and "1771", "p[er]", "WWJMci", "Hollandes ... Actaq[ue]",
  "Appostoli", "Lusnie ... Hollendos possese", "pænaru[m]" (and so "pænam"):
  as answered.
- "Klinczpor, not Klinczpon": in both documents.
- "Kinos": document 1 so; document 2 has the letters "Kines", the same man (the
  editor), and the text keeps them.
- Bedka: the name is Betka, sometimes written Bedka (the editor): the letters
  stay, the man is noted in notes.md. The same for Frynderberk = Frinderberg
  and Klinczpor = Klingspor.
- The starost's title: "should be Nieszczevice~ (this is an alternate spelling
  here)": the clerks' spelling stays.
- The two flourished A's in the margin of 105a, and the slanted note in the
  margin of 105c ("ob. / 1771 Andr oblata / Conin"), are left out (the editor).
- Not answered, or "can't tell": the text stands as on the sheet (S[?]arnawski,
  the editor's own reading of the name; Decret~, specificat~, publicat~,
  obten~; reliqsien~[?]; G[e]n[er]anibus, the clerks' letters in the place of
  "Generalibus", the Tribunal's "ordinary general sessions").
"""
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(ROOT, 'pipeline', 'intake'))
import courtbook  # noqa: E402

SLUG = 'app53170koningr142'
REF = 'APP 53/17/0/-/Konin Gr.142'
RAW = r"J:\Documents\Archive\Genealogy\References\Poznań State Archives\Relationes-oblatae [protocollon] 1770-1773 (53.17.0.-.Konin Gr.142)"

# (file, x of the fold, left page, right page). First proposals; the editor's
# saved folds (folds.json beside this file) are used instead where they exist.
SCANS = [
    ('105a.jpg', None, '0105_a1', None),
    ('105b.jpg', 2448, '0105_a2', '0105_b1'),
    ('105c.jpg', 2408, '0105_b2', '0105_c1'),
    ('105d.jpg', 2442, '0105_c2', '0105_d1'),
]
SKIP = ()
LEAF = {'0105_a1': '105a', '0105_a2': '105a verso', '0105_b1': '105b', '0105_b2': '105b verso',
        '0105_c1': '105c', '0105_c2': '105c verso', '0105_d1': '105d'}
PAGE_OF = {'105a': '0105_a1', '105av': '0105_a2', '105b': '0105_b1', '105bv': '0105_b2',
           '105c': '0105_c1', '105cv': '0105_c2', '105d': '0105_d1'}
DOCS = [(1, ['0105_a1', '0105_a2', '0105_b1', '0105_b2']), (2, ['0105_c1', '0105_c2', '0105_d1'])]
FOLD_NOTE = '105b verso (on the left of 105c.jpg) is turned a quarter to the left after the cut.'
ROWS = []


def read_source():
    """text.txt by page; a page's margin lines (M) go to its end, where office_notes.yml finds them."""
    pages, cur = {}, None
    for ln in io.open(os.path.join(HERE, 'text.txt'), encoding='utf-8').read().splitlines():
        if not ln.strip() or ln.startswith('#'):
            continue
        if ln.startswith('@'):
            cur = PAGE_OF[ln[1:].strip()]
            pages[cur] = ([], [])
            continue
        k, t = ln.split(' ', 1)
        pages[cur][1 if k.startswith('M') else 0].append(t)
    return {(n, pid): pages[pid][0] + pages[pid][1] for n, ids in DOCS for pid in ids}


def turn_endorsement():
    """105b verso a quarter to the left (the editor); runs after every cut, which writes it unturned."""
    from PIL import Image
    p = os.path.join(RAW, 'processed', '0105_b2.jpg')
    im = Image.open(p)
    assert im.height > im.width, 'already turned?'
    im = im.rotate(90, expand=True)
    im.save(p, quality=92)
    print('turned', os.path.basename(p), im.size)


def english():
    import english_text
    return {n: [english_text.PAGES[p] for p in ids] for n, ids in DOCS}


S = {
 1: ('Wawrzyniec Wstowski, vereidigter Generalkommissar der Woiwodschaften Posen und Kalisz, weist am 4. November 1771 Stanisław Ścibor Chełmski, den Erbherrn von Łukomia, in den Wald Lusnia ein. Er handelt auf Chełmskis Verlangen und gestützt auf Urteile aus dem Grenzstreit zwischen Łukomia und Trąbczyn: eine Acht von 1761, Urteile des Krontribunals von 1766, 1767 und 1768, deren erstes eine Grenze zwischen Łukom und Trąbczyn anordnete, und ein drittes Versäumnisurteil, hier auf 1771 datiert, gegen Antoni Prusimski, Starost von Niszczewice und Erbherrn von Trąbczyn, wegen Zuwiderhandlung. Zugegen sind Kajetan Grabski, Antoni und Konstanty Fulwarski, Vater und Sohn, Józef Jaroszewski, der Verwalter von Trąbczyn, und der Gerichtsbote Joannes Bykierski. Chełmski erhält den Wald mit der vor nicht langer Zeit darin gegründeten Olęder-Siedlung: ein Schankhaus mit neuem Stall, ohne Wirt, und zwölf mit Namen genannte Siedler, unter ihnen Bogusław Zelmer. Niemand widerspricht, ein Inventar wird aufgenommen, und den Siedlern wird auferlegt, Chełmski zu gehorchen. Am 2. Dezember 1771 wurde der Akt für Chełmski beim Burggericht Konin eingetragen.',
     'Wawrzyniec Wstowski, sworn general commissioner of the provinces of Poznań and Kalisz, puts Stanisław Ścibor Chełmski, heir of Łukomia, in possession of the Lusnia wood on 4 November 1771. He acts at Chełmski\'s request and on the strength of judgments from the boundary dispute between Łukomia and Trąbczyn: a sentence of outlawry of 1761, judgments of the Crown Tribunal of 1766, 1767 and 1768, the first of which ordered a boundary to be drawn between Łukom and Trąbczyn, and a third judgment by default, dated here to 1771, against Antoni Prusimski, Starost of Niszczewice and heir of Trąbczyn, for contravention. Present are Cajetan Grabski, Antoni and Konstanty Fulwarski, father and son, Józef Jaroszewski, the steward of Trąbczyn, and the court summoner Joannes Bykierski. Chełmski receives the wood with the Olęder settlement founded in it not long before: a tavern house with a new stable and no keeper, and twelve settlers, who are named, among them Bogusław Zelmer. No one objects, an inventory is drawn up, and the settlers are ordered to obey Chełmski. On 2 December 1771 the act was entered for Chełmski at the municipal court of Konin.'),
 2: ('Ein zweites Exemplar der Einweisung Stanisław Ścibor Chełmskis von Łukomia in den Wald Lusnia am 4. November 1771, unterzeichnet von Marcin Starza S[?]arnawski, Kommissar und vereidigtem Subdelegaten des Burggerichts Kalisz, und ebenfalls am 2. Dezember 1771 in Konin eingetragen. Es führt dieselben Urteile an, eine Acht von 1761, Urteile des Krontribunals von 1766, 1767 und 1768 und ein drittes Versäumnisurteil, hier auf 1771 datiert, gegen Antoni Prusimski, Starost von Niszczewice und Erbherrn von Trąbczyn, und übergibt den Wald mit dem Schankhaus und denselben zwölf Olęder-Siedlern, unter ihnen Bogusław Zelmer, denen Gehorsam gegenüber Chełmski auferlegt wird. Einige Wörter sind verschrieben, und zwei der Siedler heißen hier Kines und Frinderberg, wo das von Wstowski unterzeichnete Exemplar Kinos und Frynderberk hat.',
     'A second copy of the delivery of the Lusnia wood to Stanisław Ścibor Chełmski of Łukomia on 4 November 1771, signed by Marcin Starza S[?]arnawski, commissioner and sworn subdelegate of the municipal court of Kalisz, and likewise entered at Konin on 2 December 1771. It recites the same judgments, a sentence of outlawry of 1761, judgments of the Crown Tribunal of 1766, 1767 and 1768 and a third judgment by default, dated here to 1771, against Antoni Prusimski, Starost of Niszczewice and heir of Trąbczyn, and hands over the wood with the tavern house and the same twelve Olęder settlers, among them Bogusław Zelmer, who are ordered to obey Chełmski. A few words are miswritten, and two of the settlers are Kines and Frinderberg, where the copy signed by Wstowski has Kinos and Frynderberk.'),
}
HOW = ('written in the working session from the Latin and Polish\n# (intake/holding.py, 2026-11-29).')

if __name__ == '__main__':
    courtbook.holding_main(globals())
    if '--crop' in sys.argv:
        turn_endorsement()
    if '--english' in sys.argv:         # write_doc_yml counts only the old "[uncertain: ...]" mark
        import yaml
        for n, _ids in DOCS:
            f = os.path.join(HERE, 'translation', 'doc%d.yml' % n)
            d = yaml.safe_load(io.open(f, encoding='utf-8'))
            for pg in d['pages']:
                pg['marker_count'] = len(re.findall(r'\[\?\]|\[\.\.\.\]', pg['en']))
            with io.open(f, 'w', encoding='utf-8', newline='\n') as out:
                yaml.safe_dump(d, out, allow_unicode=True, sort_keys=False, width=100)
