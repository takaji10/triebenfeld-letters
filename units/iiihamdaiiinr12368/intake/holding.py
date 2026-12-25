# -*- coding: utf-8 -*-
"""How the scans of III. HA MdA, III. Nr. 12368 become this unit's page images.

    python units/iiihamdaiiinr12368/intake/holding.py            # check only
    ... --sheet    the fold page for the editor (review/iiihamdaiiinr12368/folds/index.html)
    ... --crop     cut the page images (raw_dir/processed/), with the editor's folds if saved

The fold page is courtbook's; the editor's saved folds in intake/folds.json win
over the numbers here, which are first proposals: courtbook.find_fold for the
folds (scans 0014, 0050, 0064 and 0067 corrected by eye on enlarged strips).
Page edges: the GStA scanner's ruler begins 133 px from the right edge on every
scan, so 30 px are kept off the left and 150 px off the right.

The scans. 86, from the editor's order 74416 (Downloads\\74416_Lacko,
2026-12-23). Sides left out are in SKIP, the reason for some scans in WHY; the
fold page shows both so the editor can overrule. All 50 dropped sides inside the
file were checked on contrast-enhanced sheets the same day, after the editor had
approved the folds: blank or ink showing through, apart from 0003 and 0010
(approved by the editor) and the repeat photographs 0053 (= 0054) and 0085
(= 0084). The editor's saved folds are in folds.json.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
UNIT_DIR = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(UNIT_DIR))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'pipeline'))
sys.path.insert(0, os.path.join(ROOT, 'pipeline', 'intake'))
import courtbook  # noqa: E402

SLUG = 'iiihamdaiiinr12368'
REF = 'III. HA MdA, III. Nr. 12368'
PREFIX = 'III_HA_MdA_III_Nr_12368_'
RAW = os.environ.get('NR12368_SCANS') or os.path.join(
    os.path.expanduser('~'), 'Downloads', '74416_Lacko', 'III_HA_MdA_III_Nr_12368')

# Scans that are one page (not an opening), with their width.
SINGLE = {1: 3220, 2: 2963, 86: 3456}

# Fold x of each opening, in pixels of the scan.
FOLDS = {
    3: 2682, 4: 2678, 5: 2700, 6: 2700, 7: 2704, 8: 2693, 9: 2703, 10: 2704,
    11: 2720, 12: 2712, 13: 2715, 14: 2729, 15: 2721, 16: 2726, 17: 2728, 18: 2729,
    19: 2735, 20: 2745, 21: 2749, 22: 2734, 23: 2737, 24: 2737, 25: 2738, 26: 2736,
    27: 2736, 28: 2814, 29: 2746, 30: 2749, 31: 2763, 32: 2763, 33: 2772, 34: 2771,
    35: 2739, 36: 2775, 37: 2778, 38: 2776, 39: 2773, 40: 2772, 41: 2769, 42: 2784,
    43: 2778, 44: 2776, 45: 2768, 46: 2794, 47: 2779, 48: 2802, 49: 2813, 50: 2814,
    51: 2814, 52: 2817, 53: 2823, 54: 2843, 55: 2841, 56: 2842, 57: 2845, 58: 2856,
    59: 2832, 60: 2833, 61: 2835, 62: 2833, 63: 2841, 64: 2830, 65: 2827, 66: 2825,
    67: 2825, 68: 2818, 69: 2832, 70: 2826, 71: 2823, 72: 2815, 73: 2813, 74: 2817,
    75: 2810, 76: 2806, 77: 2834, 78: 2832, 79: 2826, 80: 2826, 81: 2830, 82: 2844,
    83: 2841, 84: 2848, 85: 2811,
}

# Widths of the openings (the right page edge is measured from them).
WIDTHS = {
    3: 5585, 4: 5588, 5: 5599, 6: 5598, 7: 5597, 8: 5598, 9: 5610, 10: 5609,
    11: 5610, 12: 5616, 13: 5611, 14: 5582, 15: 5583, 16: 5615, 17: 5614, 18: 5618,
    19: 5633, 20: 5638, 21: 5635, 22: 5608, 23: 5609, 24: 5592, 25: 5611, 26: 5614,
    27: 5612, 28: 5612, 29: 5612, 30: 5614, 31: 5612, 32: 5612, 33: 5608, 34: 5609,
    35: 5602, 36: 5603, 37: 5603, 38: 5605, 39: 5603, 40: 5604, 41: 5601, 42: 5610,
    43: 5615, 44: 5615, 45: 5612, 46: 5612, 47: 5611, 48: 5611, 49: 5612, 50: 5612,
    51: 5611, 52: 5610, 53: 5605, 54: 5598, 55: 5601, 56: 5601, 57: 5585, 58: 5585,
    59: 5579, 60: 5586, 61: 5585, 62: 5582, 63: 5584, 64: 5582, 65: 5580, 66: 5579,
    67: 5581, 68: 5580, 69: 5570, 70: 5575, 71: 5561, 72: 5560, 73: 5557, 74: 5560,
    75: 5561, 76: 5566, 77: 5566, 78: 5566, 79: 5560, 80: 5551, 81: 5551, 82: 5554,
    83: 5548, 84: 5465, 85: 5443,
}

# Sides left out. Openings: the left side, the right side, or both; single scans whole.
_LEFT = (5, 8, 9, 10, 11, 12, 14, 16, 19, 20, 21, 24, 29, 31, 41, 42, 45, 47, 49,
         52, 54, 56, 72)
_RIGHT = (23, 71, 84)
_BOTH = (3, 4, 7, 13, 18, 28, 46, 48, 51, 53, 55, 85)
_WHOLE = (1, 86)

WHY = {
    1: 'The archive\'s outer folder with the shelfmark, not part of the file.',
    3: 'Proposed to leave out: inside of the cover, only lists of journal numbers and the archive\'s use sheet.',
    4: 'Both sides blank.',
    7: 'Left: ink showing through. Right: the archive\'s slip "Es folgen leere Seiten".',
    10: 'Your call: the left side has one short note written upside down; proposed to leave it out.',
    13: 'Both sides blank.',
    18: 'Both sides blank.',
    28: 'Left: blank. Right: the archive\'s slip "Es folgen leere Seiten".',
    46: 'Left: blank. Right: the archive\'s slip "Es folgen leere Seiten".',
    48: 'A blank leaf lying over the next draft.',
    51: 'Both sides blank.',
    53: 'The same page as scan 0054, partly covered by a blank sheet.',
    55: 'Both sides blank.',
    85: 'The last written page photographed again, under a flap.',
    86: 'Back cover.',
}


def _f(n):
    return '%s%04d.jpg' % (PREFIX, n)


def _p(n, side):
    return '%s%04d_%s' % (PREFIX, n, 'a' if side == 0 else 'a%d' % side)


SCANS = [(_f(n), None, _p(n, 0), None) if n in SINGLE
         else (_f(n), FOLDS[n], _p(n, 1), _p(n, 2)) for n in range(1, 87)]

SKIP = ({_p(n, 1) for n in _LEFT + _BOTH}
        | {_p(n, 2) for n in _RIGHT + _BOTH}
        | {_p(n, 0) for n in _WHOLE})

EDGES = {_f(n): (30, w - 150) for n, w in list(WIDTHS.items()) + list(SINGLE.items())}

NOTE = 'A side left out is not staged; the green lines are the page edges kept.'


def pages():
    """The pages kept, in file order."""
    return [p for _, _, left, right in SCANS for p in (left, right) if p and p not in SKIP]


def check():
    assert len(SCANS) == 86
    assert set(FOLDS) == set(WIDTHS) == set(range(3, 86))
    missing = [name for name, *_ in SCANS if not os.path.isfile(os.path.join(RAW, name))]
    assert not missing, 'scans missing: %s' % missing
    print(len(SCANS), 'scans;', len(pages()), 'pages kept;', len(SKIP), 'sides or scans left out')


if __name__ == '__main__':
    check()
    scans = courtbook.placed(HERE, SCANS, EDGES)
    if '--crop' in sys.argv:
        courtbook.cut(RAW, scans, SKIP, keep_skipped=False)
    if '--sheet' in sys.argv:
        courtbook.fold_sheet(ROOT, SLUG, REF, RAW, scans, SKIP, note=NOTE,
                             why={_f(n): t for n, t in WHY.items()})
