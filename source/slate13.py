"""HUDdy Themes 1.3: the HUDdy Slate palette (Ops-Brief-S24 section 2, approved by David Nov 30, 2026), the VS Code icon,
and the two guards every Slate file and screenshot must pass.

  python3 source/slate13.py icon <out.png>          draw the 128x128 Marketplace icon (same design as icon-huddy.png)
  python3 source/slate13.py guard <file|png> ...    hue guard + #ffffff guard; exit 1 on any FAIL

Hue guard (text files): every colour must be a Slate palette colour (alpha variants allowed), or sit within 4 degrees
of the HSL hue of a palette colour of similar saturation (shadow black is allowed). #ffffff guard: no #ffffff / #fff /
rgb(255, 255, 255) / 'white' colour value. Screenshots: no pure #ffffff pixel in the image, and the colours covering
90% of the pixels sit within 4 degrees of a palette hue or are near-neutral greys (saturation < 12%).
"""
import colorsys, io, re, sys
from collections import Counter
from pathlib import Path

FRAME = '#06090f'; BG = '#090e18'; SURFACE = '#10192b'; PANEL2 = '#16233c'; FG = '#d9e4f1'; INK_HIGH = '#e2ebf6'
MUTED = '#7d93ad'; SECONDARY = '#93a8bf'; ACCENT = '#78c8dc'; ON_ACCENT = '#090e18'; PANE = '#355866'
BRACKET = '#5c9aab'; HAIRLINE = '#162139'; SEL = '#1a2a3d'; DISABLED = '#2e3744'; OK = '#3dffa8'; WARN = '#ffb547'
ERR = '#ff5470'; NEON = '#a0d8e6'; GLASS = '#0e1727'
ANSI = ['#2e3744', '#ff5470', '#3dffa8', '#ffb547', '#64d2ff', '#c792ff', '#78c8dc', '#93a8bf',
        '#7d93ad', '#ff879b', '#77ffc2', '#ffcb7e', '#92e0ff', '#d8b3ff', '#a0d8e6', '#e2ebf6']
PALETTE = sorted({FRAME, BG, SURFACE, PANEL2, FG, INK_HIGH, MUTED, SECONDARY, ACCENT, ON_ACCENT, PANE, BRACKET,
                  HAIRLINE, SEL, DISABLED, OK, WARN, ERR, NEON, GLASS, *ANSI})
HUE_TOL = 4.0


def rgb(c):
    c = c.lstrip('#'); return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def hls(c):
    r, g, b = (v / 255 for v in rgb(c)); h, l, s = colorsys.rgb_to_hls(r, g, b); return h * 360, l, s


def dhue(a, b):
    d = abs(a - b) % 360; return min(d, 360 - d)


def nearest(c):
    return min(PALETTE, key=lambda p: sum((x - y) ** 2 for x, y in zip(rgb(c), rgb(p))))


def icon(out):
    from PIL import Image, ImageDraw
    S = 4; N = 128 * S
    im = Image.new('RGBA', (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, N - 1, N - 1], radius=22 * S, fill=BG, outline=HAIRLINE, width=2 * S)
    L, m, wdt = 26 * S, 14 * S, 5 * S
    for (x, y, sx, sy) in [(m, m, 1, 1), (N - m, m, -1, 1), (m, N - m, 1, -1), (N - m, N - m, -1, -1)]:
        d.line([(x, y), (x + sx * L, y)], fill=ACCENT, width=wdt); d.line([(x, y), (x, y + sy * L)], fill=ACCENT, width=wdt)
    c = N // 2; r = 34 * S
    d.ellipse([c - r, c - r, c + r, c + r], outline=PANE, width=3 * S)
    r2 = 22 * S; d.arc([c - r2, c - r2, c + r2, c + r2], 200, 340, fill=OK, width=4 * S)
    d.arc([c - r2, c - r2, c + r2, c + r2], 20, 160, fill=WARN, width=4 * S)
    for a, b in [((c - r - 8 * S, c), (c - r + 10 * S, c)), ((c + r - 10 * S, c), (c + r + 8 * S, c)),
                 ((c, c - r - 8 * S), (c, c - r + 10 * S)), ((c, c + r - 10 * S), (c, c + r + 8 * S))]:
        d.line([a, b], fill=ACCENT, width=3 * S)
    d.ellipse([c - 6 * S, c - 6 * S, c + 6 * S, c + 6 * S], fill=ERR)
    im.resize((128, 128), Image.BOX).save(out, optimize=True)  # BOX: no ringing, so no off-palette halo


WHITE = re.compile(r'#ffffff(?:[0-9a-f]{2})?\b|#fff\b|rgba?\(\s*255\s*,\s*255\s*,\s*255\b|:\s*white\b', re.I)
HEX = re.compile(r'#([0-9a-fA-F]{6})([0-9a-fA-F]{2})?\b')
RGBF = re.compile(r'rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)')
TRIPLE = re.compile(r'-rgb:\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)')


def guard_text(p):
    s = p.read_text(encoding='utf-8'); out = []; ok = True
    w = WHITE.findall(s)
    if w: ok = False; out.append(f'#ffffff guard FAIL: {sorted(set(w))}')
    cols = Counter('#' + m.group(1).lower() for m in HEX.finditer(s))
    for m in list(RGBF.finditer(s)) + list(TRIPLE.finditer(s)):
        cols['#' + ''.join(f'{int(v):02x}' for v in m.groups())] += 1
    off = []
    for c in sorted(cols):
        if c in PALETTE or c == '#000000': continue
        h, l, sat = hls(c)
        fam = [q for q in PALETTE if abs(hls(q)[2] - sat) <= 0.30] or PALETTE
        n = min(fam, key=lambda q: (dhue(h, hls(q)[0]), abs(hls(q)[1] - l))); hn = hls(n)[0]
        if dhue(h, hn) > HUE_TOL: ok = False; off.append(f'{c} hue {h:.1f} vs nearest-hue {n} {hn:.1f} FAIL')
        else: off.append(f'{c}~{n} (dHue {dhue(h, hn):.1f})')
    out.append(f'{len(cols)} colours, {sum(1 for c in cols if c in PALETTE)} in the Slate palette'
               + (f'; derived: {", ".join(off)}' if off else ''))
    return ok, out


def guard_png(p):
    from PIL import Image, ImageCms
    im = Image.open(p); icc = im.info.get('icc_profile')
    if im.mode in ('RGBA', 'LA', 'P'):  # transparent pixels have no colour: show the image on the Slate background
        im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, rgb(BG) + (255,)); bg.alpha_composite(im); im = bg
    im = im.convert('RGB')
    if icc:
        im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), ImageCms.createProfile('sRGB'),
                                       renderingIntent=ImageCms.Intent.RELATIVE_COLORIMETRIC)
    c = Counter(im.get_flattened_data() if hasattr(im, 'get_flattened_data') else im.getdata()); tot = sum(c.values()); white = c.get((255, 255, 255), 0)
    acc = 0; bad = []
    for col, n in c.most_common():
        if acc / tot >= 0.90: break
        acc += n; hx = '#%02x%02x%02x' % col; h, l, s = hls(hx)
        if s < 0.12 or l < 0.03: continue
        if min(dhue(h, hls(q)[0]) for q in PALETTE if hls(q)[2] >= 0.12) > HUE_TOL: bad.append(f'{hx} ({n / tot:.1%})')
    top = ', '.join('#%02x%02x%02x %.0f%%' % (k + (v * 100 / tot,)) for k, v in c.most_common(3))
    ok = white == 0 and not bad
    return ok, [f'{im.size[0]}x{im.size[1]}; top {top}; #ffffff pixels {white}; off-hue colours in the top 90%: '
                + (', '.join(bad[:6]) if bad else 'none')]


def main(argv):
    if argv[:1] == ['icon']: icon(argv[1]); return 0
    if argv[:1] != ['guard']: print(__doc__); return 2
    rc = 0
    for a in argv[1:]:
        p = Path(a); ok, lines = (guard_png if p.suffix.lower() == '.png' else guard_text)(p)
        print(f"{'PASS' if ok else 'FAIL'}  {a}: {'; '.join(lines)}"); rc |= 0 if ok else 1
    return rc


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
