# Seli script v0.2 — glyph prototypes + automated legibility audit
# Canvas per glyph: 100 x 140 units. Baseline y=120. Consonant top y=20 (full height).
# Vowels occupy x-height band y=60..120. Right-Side Rule: all manner marks attach top/right.
import math, itertools, os
from PIL import Image, ImageDraw
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')

def quad(p0, p1, p2, n=16):
    return [( (1-t)**2*p0[0] + 2*(1-t)*t*p1[0] + t*t*p2[0],
              (1-t)**2*p0[1] + 2*(1-t)*t*p1[1] + t*t*p2[1]) for t in [i/n for i in range(n+1)]]

def circle(c, r, n=32):
    return [(c[0]+r*math.cos(2*math.pi*i/n), c[1]+r*math.sin(2*math.pi*i/n)) for i in range(n+1)]

# ---- base shapes ----
ARCH   = [(22,120),(22,55)] + quad((22,55),(22,22),(50,22)) + quad((50,22),(78,22),(78,55)) + [(78,120)]
STEM   = [(30,22),(30,120),(72,120)]                       # coronal: stem + right foot
CANE   = [(36,120),(36,48)] + quad((36,48),(36,22),(58,22)) + quad((58,22),(76,22),(80,38))  # dorsal hook
BAR    = [(14,45),(98,45)]            # voiced crossbar (top-right)
def LOOP(c): return circle(c, 15)     # nasal loop
SLASH  = [(40,12),(98,72)]            # fricative slash (falls right)

GLYPHS = {
 # vowels (x-height)
 'a': [[(25,90),(75,90)]],
 'e': [[(25,82),(75,82),(75,110)]],
 'i': [[(50,68),(50,116)], quad((50,68),(60,58),(72,66))],
 'o': [circle((50,90),27)],
 'u': [[(26,66),(26,98)] + quad((26,98),(26,118),(50,118)) + quad((50,118),(74,118),(74,98)) + [(74,66)],
       [(50,86),(50,112)]],
 # labials
 'p': [ARCH],
 'b': [ARCH, BAR],
 'm': [ARCH, LOOP((90,33))],
 'f': [ARCH, SLASH],
 'w': [ARCH, quad((34,40),(50,8),(66,40)) + quad((66,40),(82,72),(98,40))],
 # coronals
 't': [STEM],
 'd': [STEM, [(22,45),(98,45)]],
 'n': [STEM, LOOP((80,33))],
 's': [STEM, [(36,12),(94,72)]],
 'c': [STEM, [(22,45),(98,45)], [(44,12),(96,72)]],          # affricate: bar + slash
 'x': [STEM, [(36,12),(80,62)], [(56,12),(98,58)]],          # double slash
 'l': [STEM, quad((72,116),(85,86),(98,116))],               # low right wave
 'r': [STEM, [(30,78),(70,56)]],                             # mid right tick
 'z': [STEM, [(36,12),(94,72)], [(40,90),(98,90)]],          # s-form + low bar (ext)
 'j': [STEM, [(22,45),(98,45)], [(44,12),(96,72)], circle((88,28),10)],  # c-form + loop (ext)
 'v': [ARCH, SLASH, [(10,104),(98,104)]],                      # f-form + voice bar (ext, NEW v0.2)
 'y': [STEM, quad((60,26),(70,10),(80,26)) + quad((80,26),(90,42),(100,26))],  # glide: stem + HIGH right wave (l = LOW wave)
 # dorsals
 'k': [CANE],
 'g': [CANE, [(20,48),(98,48)]],
 'h': [CANE, [(46,12),(98,70)]],
 'q': [CANE, circle((84,46),15)],                                 # ext
 # sentence bar
 '.': [[(50,20),(50,120)], [(38,120),(62,120)]],
}
# digits: baseline bar + tally system (1-4 ticks; 5 = pi-roof; 6-9 = roof + ticks; 0 = barred circle)
BASE = [(12,120),(88,120)]
TICK = lambda x, y0=70: [(x,y0),(x,120)]
DIGITS = {
 '0': [BASE, circle((50,92),20), [(34,92),(66,92)]],
 '1': [BASE, TICK(50)],
 '2': [BASE, TICK(38), TICK(62)],
 '3': [BASE, TICK(30), TICK(50), TICK(70)],
 '4': [BASE, TICK(26), TICK(42), TICK(58), TICK(74)],
 '5': [BASE, [(26,70),(26,120)], [(26,70),(74,70)], [(74,70),(74,120)]],
}
XPOS = {'6':[50], '7':[34,66], '8':[24,50,76], '9':[20,40,60,80]}
for d in '6789':
    DIGITS[d] = DIGITS['5'] + [[(x,22),(x,70)] for x in XPOS[d]]
GLYPHS.update(DIGITS)

ORDER = list('aeiou') + list('pbmfw') + list('tdnscx') + list('lr') + list('kgh') + list('y') + list('zjvq') + ['.'] + list('0123456789')

# ---- SVG specimen sheet ----
def stroke_svg(pts):
    d = 'M ' + ' L '.join(f'{x:.1f},{y:.1f}' for x,y in pts)
    return f'<path d="{d}" fill="none" stroke="#1a1a2e" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'

cols, cell_w, cell_h = 8, 130, 200
rows = math.ceil(len(ORDER)/cols)
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{cols*cell_w+20}" height="{rows*cell_h+70}" viewBox="0 0 {cols*cell_w+20} {rows*cell_h+70}">',
         '<rect width="100%" height="100%" fill="#fdfcf8"/>',
         f'<text x="20" y="40" font-family="sans-serif" font-size="26" fill="#1a1a2e">Seli Script v0.2 — Glyph Prototype Specimen (letters, sentence bar, digits)</text>']
names = {'p':'pa','b':'ba','m':'ma','f':'fa','w':'wa','t':'ta','d':'da','n':'na','s':'sa','c':'ca (ch)','x':'xa (sh)','l':'la','r':'ra','k':'ka','g':'ga','h':'ha','z':'za*','j':'ja*','v':'va*','q':'qa (ng)*','.':'sent. bar'}
for idx, ch in enumerate(ORDER):
    gx, gy = 15 + (idx % cols)*cell_w, 60 + (idx // cols)*cell_h
    parts.append(f'<g transform="translate({gx},{gy})">')
    parts.append('<rect x="0" y="0" width="100" height="140" fill="none" stroke="#ddd" stroke-width="1"/>')
    parts.append('<line x1="0" y1="120" x2="100" y2="120" stroke="#c9c9e0" stroke-width="1"/>')
    parts.append('<line x1="0" y1="60" x2="100" y2="60" stroke="#eee" stroke-width="1"/>')
    for s in GLYPHS[ch]: parts.append(stroke_svg(s))
    label = names.get(ch, ch)
    parts.append(f'<text x="50" y="168" text-anchor="middle" font-family="monospace" font-size="18" fill="#444">{ch}  {label if label!=ch else ""}</text>')
    parts.append('</g>')
parts.append('<text x="20" y="%d" font-family="sans-serif" font-size="14" fill="#777">* = extended letter. Vowels are x-height (short); consonants full height; all manner marks attach top/right (Right-Side Rule). Digits sit on a drawn baseline bar.</text>' % (rows*cell_h+55))
parts.append('</svg>')
open(os.path.join(OUT,'seli-specimen.svg'),'w').write('\n'.join(parts))

# ---- PNG render + small-size confusion audit ----
def render(ch, size=200):
    img = Image.new('L', (size, int(size*1.4)), 255)
    dr = ImageDraw.Draw(img)
    sc = size/100
    for s in GLYPHS[ch]:
        pts = [(x*sc, y*sc) for x,y in s]
        dr.line(pts, fill=0, width=max(2,int(7*sc)), joint='curve')
    return img

import numpy as np
LETTERS = list('aeiou')+list('pbmfw')+list('tdnscx')+list('lr')+list('kgh')+list('yzjvq')
DIGS    = list('0123456789')
PUNCT   = ['.']
def confusion(group, label, small=(12,17)):
    vecs = {}
    for ch in group:
        v = np.asarray(render(ch).resize(small, Image.LANCZOS), float).flatten()
        vecs[ch] = (v - v.mean()) / (v.std() + 1e-9)
    pr = sorted(((float(np.dot(vecs[a],vecs[b])/len(vecs[a])), a, b)
                 for a,b in itertools.combinations(group,2)), reverse=True)
    if pr:
        print(f'[{label}] worst: {pr[0][1]}~{pr[0][2]}={pr[0][0]:.3f} | >0.90: '
              f'{[f"{a}{b}" for c,a,b in pr if c>0.90]} | >0.85: {sum(1 for c,_,_ in pr if c>0.85)}')
    return pr
print('=== Small-size (~9px class) confusion audit, per category ===')
confusion(LETTERS, 'letters')
confusion(DIGS, 'digits')
print('[punctuation] single mark in scope (sentence bar); cross-checked against letters below')
confusion(LETTERS + PUNCT, 'letters+sentence-bar')
# specimen PNG (composite)
sheet = Image.new('L', (cols*120, rows*180), 255)
for idx, ch in enumerate(ORDER):
    g = render(ch, 100).resize((100,140))
    sheet.paste(g, (10 + (idx%cols)*120, 15 + (idx//cols)*180))
sheet.save(os.path.join(OUT,'seli-specimen.png'))
print('\nWrote seli-specimen.svg and seli-specimen.png')
