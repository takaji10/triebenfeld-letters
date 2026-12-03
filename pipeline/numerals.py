# -*- coding: utf-8 -*-
"""Thousands grouping for the reading text and the English (editor, 2026-10-03).

    316000 -> 316,000      76000 -> 76,000      5000 rt -> 5,000 rt

The diplomatic text and the transcription keep the figures as the page writes
them; only the generated views group them. The comma is the documents' own
separator where they use one ("36,000 rtt", "80,000 écus").

What is grouped:
  - every number of five digits or more;
  - a number of four digits when a currency or measure follows it ("1800 rt",
    "2500 Morgen"), or when it cannot be a year (outside 1500-1999; the
    edition reached 1936 with Breyer's notebooks, 2026-10-14). For the
    medieval holdings the years start at 1100 (YEARS_FROM).
What is not:
  - a four-digit year standing alone ("1797", "in 1805");
  - a year in a Polish date before "r." (roku): "dnia 23 Lipca 1865 r." - the
    month in the genitive, or "dnia", just before it (2026-11-23); "1800 r."
    without one stays a sum (Reichsthaler);
  - a number already grouped, a decimal, a fraction or the "/m" thousands
    ("25/m"), and any number joined to another digit, full stop or comma;
  - a four-digit registry (journal) number at the foot of a line, outside the
    year range and with no unit after it: alone on its line or after a full
    stop and a space, followed by nothing but an optional full stop and closing
    quotes ("4980.", "on the 25th. 4168.") (the editor's report, 2026-11-22:
    registry numbers in Nr. 421); five digits and more keep the rule above;
  - an identifier: after No., Nr., N°, §, Bü, Rep., p., pag., fol., Litt., Kal.,
    line, page, letter, scan, document or article ("Nr. 12765", "Oe 1 Bü 9454",
    "articles 1302 and 2800"; 2026-12-03);
  - a year before 1500 where a date word stands before it or it opens a dated line
    ("in the year 1399", "8 August 1447", "1463. The bull ..."), and one an earlier
    run grouped ("1,399") is given back its digits (t960, 2026-12-03);
  - a four-digit registry number after the office's prefixes C., N., Ad or "c. alt.",
    or before the looped B. ("C. 1094.", "N. 2666.", "5021. B. 2786."; 2026-12-02).
"""
import re

# Units after which a four-digit number is a sum, not a year.
_UNIT = (r'(?:[Rr]\b|[Rr](?:eichs)?t(?:h|t)?(?:a?l)?(?:e?r)?s?\b|[Rr]thl|Thaler\w*|Taler\w*|'
         r'fl\b|[Ff]lorin\w*|[Gg]ulden|[Dd]ucat\w*|[Dd]ukat\w*|écus|Groschen|gg\b|'
         r'Morgen|Morg\b|M\b|Hufen|Pfund|Centz|Ctr|[Mm]ann\b|[Mm]en\b|[Ss]eelen|'
         r'souls|Stück|Klafter|Scheffel|Gr\b|Reichsthaler\w*|Rthaler\w*)')
_ID = re.compile(r'(?:\b(?:No|Nr|Num|N°|Rep|pag|fol|Litt|p|pp)\.?|\bKal\.|§|\bBü|\b(?:line|lines|page|pages|'
                 r'letter|letters|scan|document|documents|Nro|articles?)\b|\bart\.'
                 r'|\barticles?\s+\d+\s+(?:and|or|to)\b)\s*$', re.I)
# Alone on its line, or after a full stop whose word is a short abbreviation
# ("B.", "N.", "c.") or holds a digit (a day, "25." / "25th."): not after a
# word ("Seehausen. 5000", a sum) or an ellipsis ("... 7720"), checked 2026-11-22
# with pipeline/review/verify_numerals_diff.py.
_REG_BEFORE = re.compile(r'(?:^|\n)[ \t]*$|(?:^|[\s(])(?:[A-Za-z]{1,3}|[^\s.]*\d[^\s.]*)\. $')
# ... but not the total under a column of sums: the line above ends in a figure and a
# unit ("zu Gerathe = 800 rt" / "3631.", Oe 1 Bü 14525, doc. 23).
_SUM_ABOVE = re.compile(r'\d\s*' + _UNIT + r'[ .]*\n[ \t]*$')
_REG_AFTER = re.compile(r'\.?["\'’”»]*[ \t]*(?:\r?\n|$)')
# A Polish date: "dnia 23 Lipca 1865 r." (r. = roku, the year), not "1800 r."
# (Reichsthaler). The month in the genitive, or "dnia", just before the year
# (APŁ 39/98/0/-/1333 printed "1,865 r.", found 2026-11-23).
_PL_DATE_BEFORE = re.compile(r'(?:\bdnia\b|\b(?:[Ss]tycznia|[Ll]utego|[Mm]arca|[Kk]wietnia|[Mm]aja|[Cc]zerwca|'
                             r'[Ll]ipca|[Ss]ierpnia|[Ww]rze[sś]nia|[Pp]a[zź]dziernika|[Ll]istopada|[Gg]rudnia))'
                             r'[^\n]{0,25}$')
_BARE_R = re.compile(r'\s*[Rr]\.?(?![\w])')
_NUM = re.compile(r'(?<![\d.,/])(\d{4,})(?![\d/]|[.,]\d)')
# A registry mark's number after the office's own prefixes ("C. 1094.", "N. 2666.", "Ad 1094. C.",
# "c. alt. 1094.") or before the looped B. ("5021. B. 2786."): four digits, case as written
# (the scan check of 2026-12-02, Nr. 12765 and Nr. 3709).
_REG_PREFIX = re.compile(r'(?:(?<![A-Za-z])(?:C|N|Ad)\.?|\balt\.)\s*$')
# ... or before "Anl:" (Anlagen, the enclosures: "3719. Anl: von A. bis H.", Nr. 3705, 2026-12-03)
_REG_B_AFTER = re.compile(r'\.\s+(?:B\.|Anl[.:]|Encl\.)')


# A year before 1500 outside the medieval holdings (t960, 2026-12-03: the Ląd
# copy-book's "in the year 1,399", the Zagórów visitation's bulls of 1463-1490,
# the deed "of 1,443" recited in the boundary decree, the summaries). From 1100
# to 1499 a four-digit number with no unit after it is a year when a date word
# stands just before it (English, German, Latin or Polish, or a month name and
# day), or when it opens a line followed by a full stop, as in a list of deeds
# ("1463. The bull ..."). Never in a table cell.
_MONTHS = (r'January|February|March|April|May|June|July|August|September|October|November|December|'
           r'Januar|Februar|März|Juni|Juli|Oktober|Dezember|'
           r'stycznia|lutego|marca|kwietnia|maja|czerwca|lipca|sierpnia|wrze[sś]nia|pa[zź]dziernika|'
           r'listopada|grudnia')
_EARLY_BEFORE = re.compile(r'(?:\b(?:[Yy]ears?|[Ii]n|of|from|since|until|till|before|after|about|circa|'
                           r'ca\.|c\.|[Aa]nno|Domini|Lord|same|Jahre?|im|vom|seit|roku|w|z|od|do|as|'
                           + _MONTHS + r')|\b(?:' + _MONTHS + r')\s+\d{1,2},?)\s*$')
_EARLY_LINE = re.compile(r'(?:^|\n)[ \t]*$')
_GROUPED_EARLY = re.compile(r'(?<![\d.,])1,([1-4]\d\d)(?!\d|[.,]\d)')


def _early_year(text, start, end, v):
    if not 1100 <= v <= 1499:
        return False
    before = text[max(0, start - 40):start]
    if '<td' in before or '|' in before[-6:]:
        return False
    if _EARLY_BEFORE.search(before):
        return True
    return bool(_EARLY_LINE.search(before) and re.match(r'\.\s', text[end:end + 2]))


def _group(s):
    return re.sub(r'(?<=\d)(?=(?:\d{3})+$)', ',', s)


# Holdings of medieval documents, where a four-digit number from this year on
# is a year: the Kodeks's texts and notes are full of years such as 1145 or
# 1411, and have no tables of sums (2026-10-16). Everywhere else the floor stays
# 1500, so that a figure such as 1302 in a table of the 1860s is still grouped.
YEARS_FROM = {'kdw': 1100}


def years_from(doc):
    """The first year expected in a document (`doc` a document id "kdw-016",
    or a holding's slug); 1500 when it is not given."""
    slug = (doc or '').rsplit('-', 1)[0] if '-' in (doc or '') else (doc or '')
    return YEARS_FROM.get(slug, 1500)


def group_digits(text, doc=None):
    """`text` with its sums grouped by thousands, as the module says. `doc`
    (document id or holding slug) sets the first year expected (YEARS_FROM)."""
    first_year = years_from(doc)
    if not text or not (re.search(r'\d{4}', text) or _GROUPED_EARLY.search(text)):
        return text

    def f(m):
        num = m.group(1)
        if num.startswith('0') or _ID.search(text[max(0, m.start() - 24):m.start()]):
            return num
        if len(num) == 4 and (_REG_PREFIX.search(text[max(0, m.start() - 8):m.start()])
                              or _REG_B_AFTER.match(text, m.end())):
            return num
        if len(num) == 4:
            v = int(num)
            unit = re.match(r'\s*' + _UNIT, text[m.end():])
            if first_year <= v <= 1999 and not unit:
                return num
            if not unit and _early_year(text, m.start(), m.end(), v):
                return num
            if first_year <= v <= 1999 and _BARE_R.match(text, m.end()) and \
                    _PL_DATE_BEFORE.search(text[max(0, m.start() - 40):m.start()]):
                return num
            before = text[max(0, m.start() - 400):m.start()]
            if (not unit and _REG_AFTER.match(text, m.end())
                    and _REG_BEFORE.search(before) and not _SUM_ABOVE.search(before)):
                return num
        return _group(num)
    text = _NUM.sub(f, text)

    # A year before 1500 that an earlier run grouped ("in the year 1,399") is
    # given back its four digits, by the same test (t960, 2026-12-03).
    def g(m):
        v = int('1' + m.group(1))
        if re.match(r'\s*' + _UNIT, text[m.end():]):
            return m.group(0)
        return str(v) if _early_year(text, m.start(), m.end(), v) else m.group(0)
    return _GROUPED_EARLY.sub(g, text)
