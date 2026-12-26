# -*- coding: utf-8 -*-
"""Cut the pictures of the court-books guide out of the page images.

    python pipeline/guide/guide_crops.py

Reads pages/ (the edition's page images) and writes site/assets/guide/<name>.jpg. Each
picture is a box on one page image, given in fractions of the page's width and height, so
a page image made again at another size still gives the same picture. The one whole page
(`page`) carries numbered marks, which the guide's text explains.
Free; no model. docs/COURT_RECORDS_GUIDE_PLAN.md.
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PAGES = os.path.join(ROOT, 'pages')
OUT = os.path.join(ROOT, 'site', 'assets', 'guide')

K120 = 'APP_53_17_0_Konin_Gr_120_0063_a2-L1_01.jpg'
K115 = 'APP_53_17_0_Konin_Gr_115_0186_a1-L4_01.jpg'
K116 = 'APP_53_17_0_Konin_Gr_116_0079_a1-L2_01.jpg'
K116V = 'APP_53_17_0_Konin_Gr_116_0175_a2-L9_01.jpg'
K116T = 'APP_53_17_0_Konin_Gr_116_0267_a1-L11_01.jpg'
K142A = 'APP_53_17_0_Konin_Gr_142_0105_a1-L1_01.jpg'
K142B = 'APP_53_17_0_Konin_Gr_142_0105_b1-L1_03.jpg'
Z40 = 'APP_53_6_0_40_0368_a2-L1_01.jpg'

# name: (page image, left, top, right, bottom, width of the picture in pixels)
CROPS = {
    'actum-feast': (K115, .39, .775, .955, .813, 1100),
    'actum-both': (K116, .490, .622, .975, .708, 1100),
    'actum-day': (K120, .345, .540, .850, .593, 1100),
    'actum-land': (Z40, .205, .070, .835, .365, 1000),
    'note': (K115, .035, .775, 1.0, .925, 1300),
    'vacuum': (K116V, .045, .235, .800, .510, 1000),
    'triduum': (K116T, .245, .278, .965, .396, 1100),
    'entry': (K120, .050, .535, .865, .795, 1400),
    'w-per': (K142A, .100, .592, .275, .620, 420),
    'w-pro': (K142B, .435, .218, .785, .254, 520),
    'w-prae': (K120, .190, .694, .310, .721, 420),
    'w-um': (K142A, .030, .388, .410, .424, 520),
    'w-ibus': (K142A, .580, .388, .840, .420, 520),
    'w-que': (K142B, .340, .288, .455, .320, 420),
    'w-gnalis': (K142A, .535, .307, .680, .336, 420),
    'w-anno': (K115, .755, .789, .895, .812, 420),
    'w-mfici': (K115, .205, .873, .320, .901, 420),
    'w-traditionis': (K115, .320, .851, .475, .878, 420),
    'w-ensis': (K142B, .505, .187, .745, .234, 420),
    'w-personaliter': (K120, .062, .590, .180, .617, 420),
}
# the whole page, with its marks: number, x, y (fractions of the page)
PAGE = (K120, 1000, [(1, .075, .165), (2, .035, .300), (3, .325, .553),
                     (4, .035, .585), (5, .040, .665), (6, .075, .860)])


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, (f, x0, y0, x1, y1, width) in CROPS.items():
        im = Image.open(os.path.join(PAGES, f)).convert('RGB')
        w, h = im.size
        c = im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
        c = c.resize((width, round(c.height * width / c.width)), Image.LANCZOS)
        c.save(os.path.join(OUT, name + '.jpg'), quality=86)
    f, width, marks = PAGE
    im = Image.open(os.path.join(PAGES, f)).convert('RGB')
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    try:
        font = ImageFont.truetype('arialbd.ttf', 30)
    except OSError:
        font = ImageFont.load_default(30)
    r = 23
    for n, x, y in marks:
        cx, cy = x * im.width, y * im.height
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(150, 40, 30), outline='white', width=3)
        d.text((cx, cy), str(n), font=font, fill='white', anchor='mm')
    im.save(os.path.join(OUT, 'page.jpg'), quality=84)
    print('guide: %d pictures in site/assets/guide/' % (len(CROPS) + 1))


if __name__ == '__main__':
    main()
