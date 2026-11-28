# -*- coding: utf-8 -*-
"""ADWł 85: from the editor's photographs and transcript to the edition.

    python units/adwl85/intake/holding.py            # check only
    ... --crop        copy the nine page images into raw_dir/processed/ under their page ids
    ... --write       page files and corpus.txt from intake/text85.py
    ... --english     write translation/doc<N>.yml from intake/english85.py
    ... --cache       put them into the translation cache
    ... --summaries   write the summaries S everywhere they are kept

This file is the record of what was done to this holding. The steps are
those of courtbook.holding_main (pipeline/intake/courtbook.py).

The unit is the volume of the visitation of the Konin deanery of 1790 and
1791 in the Diocesan Archive in Włocławek, sygn. 85. The editor has fifty
photographs of it, one page each, named by leaf (Wizytacja_0385_k_24.jpg,
..._k_24v.jpg, ..._k_25_v.jpg), and a transcript of parts of nine pages
(intake/editor_transcript.md, copied from their folder). At first only those
nine pages were in the edition (the editor, 2026-10-15). Two documents, at the
editor's word the same day: the parish of Trąbczyn and the table of the souls
of the parish of Zagórów (leaf 34a). On 2026-11-28 the rest of Trąbczyn was
added (leaves 26 to 28 and 30 to 33, now leaves 23v to 33 in all) and the
visitation of Zagórów (leaves 33 to 46, document 2; leaf 33 is shared),
transcribed by two readers and settled by Claude (text85.py says how).

The text. The editor's transcript left out parts of the pages it covers:
the foot of leaf 24 and the head of 24v (the souls of the parish and the
baptisms, marriages and burials of 1790), the small table of 1790 on 24v,
the second half of 25 (from the measurements of the porch) and of 25v (the
bells, the ossuary, the patronage, the altars), the head of 28v, the second
half of 29 and the head of 29v (the foundations of 1668 to 1694 and the
decree of 1692), the end of 29v (the parsonage), and the margin note beside
the Zagórów table. The editor asked for these to be transcribed in session
(2026-10-15), and they were. Every page was then read against the scans,
the editor's text with it, and the edition's text is intake/text85.py,
which says what is left out and how the text is written. The editor's
expansions of the abbreviations are not kept: "JWo Mści" is not "Jego
Wysokość Magnifici" but Jaśnie Wielmożnego Mości, and the edition gives the
abbreviation as written (EDITORIAL_RULES). What changed is listed in
intake/changes.yml for the page of changes.

Not transcribed: the leaf numbers in the top right corners (in pencil and
ink) and the pencil 34 a on leaf 34a.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(ROOT, 'pipeline', 'intake'))
sys.path.insert(0, HERE)
import courtbook  # noqa: E402
import text85  # noqa: E402

SLUG = 'adwl85'
REF = 'ADWł 85'
RAW = r"J:\Documents\Archive\Genealogy\References\Archiwum Diecezjalne we Włocławku\Wizytacja"

# (file, fold, page id, -): every photograph is one page.
# Leaves 38, 43 and 44 were photographed upside down: turned before they are cut.
# Leaf 36 recto was not photographed; Wizytacja_0385_k_36.jpg and _36_v.jpg are both
# leaf 36 verso (the first is used).
TURN = {'Wizytacja_0385_k_38.jpg': 180, 'Wizytacja_0385_k_43.jpg': 180,
        'Wizytacja_0385_k_44.jpg': 180}

SCANS = [
    ('Wizytacja_0385_k_23v.jpg', None, '0023_b', None),
    ('Wizytacja_0385_k_24.jpg', None, '0024_a', None),
    ('Wizytacja_0385_k_24v.jpg', None, '0024_b', None),
    ('Wizytacja_0385_k_25.jpg', None, '0025_a', None),
    ('Wizytacja_0385_k_25_v.jpg', None, '0025_b', None),
    ('Wizytacja_0385_k_26.jpg', None, '0026_a', None),
    ('Wizytacja_0385_k_26_v.jpg', None, '0026_b', None),
    ('Wizytacja_0385_k_27.jpg', None, '0027_a', None),
    ('Wizytacja_0385_k_27_v.jpg', None, '0027_b', None),
    ('Wizytacja_0385_k_28.jpg', None, '0028_a', None),
    ('Wizytacja_0385_k_28_v.jpg', None, '0028_b', None),
    ('Wizytacja_0385_k_29.jpg', None, '0029_a', None),
    ('Wizytacja_0385_k_29_v.jpg', None, '0029_b', None),
    ('Wizytacja_0385_k_30.jpg', None, '0030_a', None),
    ('Wizytacja_0385_k_30_v.jpg', None, '0030_b', None),
    ('Wizytacja_0385_k_31.jpg', None, '0031_a', None),
    ('Wizytacja_0385_k_31_v.jpg', None, '0031_b', None),
    ('Wizytacja_0385_k_32.jpg', None, '0032_a', None),
    ('Wizytacja_0385_k_32_v.jpg', None, '0032_b', None),
    ('Wizytacja_0385_k_33.jpg', None, '0033_a', None),
    ('Wizytacja_0385_k_33_v.jpg', None, '0033_b', None),
    ('Wizytacja_0385_k_34.jpg', None, '0034_a', None),
    ('Wizytacja_0385_k_34_v.jpg', None, '0034_b', None),
    ('Wizytacja_0385_k_34a.jpg', None, '0034_c', None),
    ('Wizytacja_0385_k_34a_v.jpg', None, '0034_d', None),
    ('Wizytacja_0385_k_35.jpg', None, '0035_a', None),
    ('Wizytacja_0385_k_35_v.jpg', None, '0035_b', None),
    ('Wizytacja_0385_k_36.jpg', None, '0036_b', None),
    ('Wizytacja_0385_k_37.jpg', None, '0037_a', None),
    ('Wizytacja_0385_k_37_v.jpg', None, '0037_b', None),
    ('Wizytacja_0385_k_38.jpg', None, '0038_a', None),
    ('Wizytacja_0385_k_38_v.jpg', None, '0038_b', None),
    ('Wizytacja_0385_k_39.jpg', None, '0039_a', None),
    ('Wizytacja_0385_k_39_v.jpg', None, '0039_b', None),
    ('Wizytacja_0385_k_40.jpg', None, '0040_a', None),
    ('Wizytacja_0385_k_40_v.jpg', None, '0040_b', None),
    ('Wizytacja_0385_k_41.jpg', None, '0041_a', None),
    ('Wizytacja_0385_k_41_v.jpg', None, '0041_b', None),
    ('Wizytacja_0385_k_42.jpg', None, '0042_a', None),
    ('Wizytacja_0385_k_42_v.jpg', None, '0042_b', None),
    ('Wizytacja_0385_k_43.jpg', None, '0043_a', None),
    ('Wizytacja_0385_k_43_v.jpg', None, '0043_b', None),
    ('Wizytacja_0385_k_44.jpg', None, '0044_a', None),
    ('Wizytacja_0385_k_44_v.jpg', None, '0044_b', None),
    ('Wizytacja_0385_k_45.jpg', None, '0045_a', None),
    ('Wizytacja_0385_k_45_v.jpg', None, '0045_b', None),
    ('Wizytacja_0385_k_46.jpg', None, '0046_a', None),
]
LEAF = {'0023_b': 'leaf 23 verso', '0024_a': 'leaf 24', '0024_b': 'leaf 24 verso', '0025_a': 'leaf 25',
        '0025_b': 'leaf 25 verso', '0026_a': 'leaf 26', '0026_b': 'leaf 26 verso', '0027_a': 'leaf 27',
        '0027_b': 'leaf 27 verso', '0028_a': 'leaf 28', '0028_b': 'leaf 28 verso', '0029_a': 'leaf 29',
        '0029_b': 'leaf 29 verso', '0030_a': 'leaf 30', '0030_b': 'leaf 30 verso', '0031_a': 'leaf 31',
        '0031_b': 'leaf 31 verso', '0032_a': 'leaf 32', '0032_b': 'leaf 32 verso', '0033_a': 'leaf 33',
        '0034_c': 'leaf 34a', '0034_d': 'leaf 34a verso', '0035_a': 'leaf 35',
        '0033_b': 'leaf 33 verso', '0034_a': 'leaf 34', '0034_b': 'leaf 34 verso', '0035_b': 'leaf 35 verso', '0036_b': 'leaf 36 verso', '0037_a': 'leaf 37', '0037_b': 'leaf 37 verso', '0038_a': 'leaf 38', '0038_b': 'leaf 38 verso', '0039_a': 'leaf 39', '0039_b': 'leaf 39 verso', '0040_a': 'leaf 40', '0040_b': 'leaf 40 verso', '0041_a': 'leaf 41', '0041_b': 'leaf 41 verso', '0042_a': 'leaf 42', '0042_b': 'leaf 42 verso', '0043_a': 'leaf 43', '0043_b': 'leaf 43 verso', '0044_a': 'leaf 44', '0044_b': 'leaf 44 verso', '0045_a': 'leaf 45', '0045_b': 'leaf 45 verso', '0046_a': 'leaf 46'}
DOCS = text85.DOCS
ROWS = []          # the text is read whole against the scans: text85.py is the record


def read_source():
    return {(n, pid): text85.SHARED.get((n, pid), text85.TEXT[pid]) for n, ids in DOCS for pid in ids}


def english():
    import english85
    return {n: [english85.SHARED.get((n, pid), english85.ENGLISH[pid]) for pid in ids] for n, ids in DOCS}


def _summaries():
    try:
        import english85
        return english85.S, english85.HOW
    except ImportError:
        return {}, ''


S, HOW = _summaries()

if __name__ == '__main__':
    courtbook.holding_main(globals())
