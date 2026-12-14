#!/usr/bin/env python3
"""Generates the four animated SVG graphics of the README (standard library only).
Run:  python3 make_assets.py   ->  banner.svg, dominator-tree.svg, flash-map.svg, web-chains.svg"""
import os, random
HERE = os.path.dirname(os.path.abspath(__file__))
MONO = "Consolas,'SFMono-Regular','Courier New',monospace"
SANS = "'Segoe UI','Helvetica Neue',Arial,sans-serif"
YEL, CYAN, STEEL, RED, GRN, WHITE = '#facc15', '#22d3ee', '#94a3b8', '#ef4444', '#4ade80', '#f8fafc'

STYLE = '''<style>
@keyframes twinkle{0%,100%{opacity:.12}50%{opacity:.8}}
@keyframes pulse{0%,100%{opacity:.35}50%{opacity:1}}
@keyframes flow{to{stroke-dashoffset:-56}}
@keyframes sweep{0%{transform:translateX(-260px)}100%{transform:translateX(1500px)}}
@keyframes stripes{to{transform:translateX(56px)}}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}
.t1{animation:twinkle 3s ease-in-out infinite}.t2{animation:twinkle 4.1s ease-in-out -1.2s infinite}.t3{animation:twinkle 3.6s ease-in-out -2.2s infinite}
.pulse{animation:pulse 1.7s ease-in-out infinite}
.flow{stroke-dasharray:10 8;animation:flow 1.5s linear infinite}
.sweep{animation:sweep 10s linear infinite}
.stripes{animation:stripes 2.2s linear infinite}
.bob{animation:bob 3s ease-in-out infinite}.bob2{animation:bob 3s ease-in-out -1s infinite}.bob3{animation:bob 3s ease-in-out -2s infinite}
</style>'''

def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
def text(x, y, s, size=14, fill='#e5e7eb', weight='normal', anchor='start', family=SANS, spacing=0, cls=''):
    sp = ' letter-spacing="%s"' % spacing if spacing else ''
    c = ' class="%s"' % cls if cls else ''
    return '<text x="%.1f" y="%.1f" font-family="%s" font-size="%s" font-weight="%s" fill="%s" text-anchor="%s"%s%s>%s</text>' % (x, y, family, size, weight, fill, anchor, sp, c, esc(s))
def pill(x, y, w, h, label, fill, tc='#0b0f14', size=12):
    return '<rect x="%d" y="%d" width="%d" height="%d" rx="%d" fill="%s"/>' % (x, y, w, h, h // 2, fill) + text(x + w / 2, y + h / 2 + size * 0.35, label, size, tc, 'bold', 'middle', MONO)
def stars(n, w, h, seed):
    r = random.Random(seed)
    return '\n'.join('<circle cx="%d" cy="%d" r="%.1f" fill="#e2e8f0" class="t%d"/>' % (r.randint(8, w - 8), r.randint(8, h - 8), r.choice((0.8, 1.1, 1.5)), 1 + i % 3) for i in range(n))
def defs():
    return ('<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b0f14"/><stop offset="1" stop-color="#162030"/></linearGradient>'
            '<linearGradient id="sw" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#facc15" stop-opacity="0"/><stop offset="0.5" stop-color="#facc15" stop-opacity="0.09"/><stop offset="1" stop-color="#facc15" stop-opacity="0"/></linearGradient>'
            '<pattern id="haz" width="56" height="28" patternUnits="userSpaceOnUse" patternTransform="skewX(-35)"><rect width="28" height="28" fill="#facc15"/><rect x="28" width="28" height="28" fill="#0b0f14"/></pattern>'
            '<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#94a3b8"/></marker>'
            '<filter id="blur"><feGaussianBlur stdDeviation="7"/></filter></defs>')
def svg(w, h, body):
    return '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" role="img">\n%s\n%s\n<rect width="%d" height="%d" rx="18" fill="url(#bg)"/>\n%s\n</svg>\n' % (w, h, w, h, STYLE, defs(), w, h, body)
def hazard_bar(y, w, h=14):
    """A strip of hazard stripes that slowly slides."""
    return ('<clipPath id="c%d"><rect x="0" y="%d" width="%d" height="%d"/></clipPath><g clip-path="url(#c%d)"><rect class="stripes" x="-56" y="%d" width="%d" height="%d" fill="url(#haz)" opacity=".85"/></g>' % (y, y, w, h, y, y, w + 112, h))

def banner():
    W, H = 1200, 440
    b = [stars(40, W, H, 3)]
    b.append(hazard_bar(0, W, 14)); b.append(hazard_bar(H - 14, W, 14))
    b.append('<rect x="0" y="0" width="260" height="%d" fill="url(#sw)" class="sweep"/>' % H)
    b.append(text(58, 96, 'OPERATION', 40, STEEL, '800', 'start', SANS, 9))
    b.append(text(58, 160, 'RUHR-OF-ENGAGEMENT', 58, YEL, '800', 'start', SANS, 2))
    b.append(text(60, 202, 'Six challenges, one industrial water utility: a graph problem, a boot log,', 18, '#b6c2d3'))
    b.append(text(60, 227, 'a DNS leak, a firmware dump and two web portals taken to root.', 18, '#b6c2d3'))
    b.append(text(1140, 108, '3200', 74, WHITE, '800', 'end', SANS, 3))
    b.append(text(1140, 136, 'POINTS', 16, YEL, 'bold', 'end', MONO, 6))
    # the pipe with six stations
    st = [(120, 'CODING', '500'), (320, 'HARDWARE', '200'), (520, 'FORENSICS', '400'), (720, 'ICS-SCADA', '450'), (920, 'WEB', '800'), (1110, 'WEB', '850')]
    b.append('<line x1="40" y1="340" x2="1170" y2="340" stroke="#1e3a52" stroke-width="16" stroke-linecap="round"/>')
    b.append('<line x1="40" y1="340" x2="1170" y2="340" stroke="%s" stroke-width="3" class="flow" opacity=".8"/>' % CYAN)
    b.append('<circle r="8" fill="#fff"><animateMotion dur="9s" repeatCount="indefinite" path="M40,340 L1170,340"/></circle>')
    for i, (x, cat, pts) in enumerate(st):
        cls = ('bob', 'bob2', 'bob3')[i % 3]
        b.append('<g class="%s"><circle cx="%d" cy="340" r="30" fill="%s" opacity=".35" filter="url(#blur)"/><circle cx="%d" cy="340" r="24" fill="#0b0f14" stroke="%s" stroke-width="3"/>' % (cls, x, YEL if i < 4 else RED, x, YEL if i < 4 else RED) + text(x, 345, str(i + 1), 16, YEL if i < 4 else RED, 'bold', 'middle', MONO) + '</g>')
        b.append(text(x, 292, cat, 12.5, STEEL, 'bold', 'middle', MONO))
        b.append(text(x, 392, pts + ' pts', 14, WHITE, 'bold', 'middle', MONO))
    b.append(text(60, 270, 'exploitcartel', 14, '#52627a', 'bold', 'start', MONO))
    return svg(W, H, '\n'.join(b))

def dominator_tree():
    W, H = 1100, 500
    b = [stars(26, W, H, 9)]
    b.append(text(40, 50, 'DOMINATOR TREE IN ONE PICTURE', 24, WHITE, '800', 'start', SANS, 3))
    b.append(text(40, 78, 'a vertex dominates another when every path from the root to it goes through the first', 14.5, '#7d8ba1'))
    b.append(text(40, 124, 'flow graph (input)', 15, CYAN, 'bold', 'start', MONO))
    b.append(text(610, 124, 'dominator tree (output)', 15, YEL, 'bold', 'start', MONO))
    P = {1: (90, 270), 2: (230, 270), 3: (370, 190), 4: (370, 350), 5: (510, 270)}
    def node(x, y, n, col, extra=''):
        return '<circle cx="%d" cy="%d" r="24" fill="#0b0f14" stroke="%s" stroke-width="3"/>' % (x, y, col) + text(x, y + 6, str(n), 17, col, 'bold', 'middle', MONO) + extra
    def edge(a, c, col=STEEL, curve=None):
        (x1, y1), (x2, y2) = P[a], P[c]
        import math
        d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
        sx, sy, ex, ey = x1 + ux * 25, y1 + uy * 25, x2 - ux * 29, y2 - uy * 29
        if curve:
            return '<path d="M %.1f %.1f Q %.1f %.1f %.1f %.1f" fill="none" stroke="%s" stroke-width="2.5" class="flow" marker-end="url(#arr)"/>' % (sx, sy, curve[0], curve[1], ex, ey, col)
        return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2.5" class="flow" marker-end="url(#arr)"/>' % (sx, sy, ex, ey, col)
    b.append(edge(1, 2)); b.append(edge(2, 3)); b.append(edge(3, 4, curve=(440, 270)))
    b.append(edge(4, 2, curve=(250, 360)))
    b.append(edge(2, 5, curve=(370, 260))); b.append(edge(1, 5, curve=(300, 150)))
    for n, (x, y) in P.items(): b.append(node(x, y, n, CYAN if n != 1 else GRN))
    b.append(text(90, 322, 'root', 12, GRN, 'bold', 'middle', MONO))
    b.append(text(40, 440, 'edges: 1>2  2>3  3>4  4>2  2>5  1>5', 13, '#7d8ba1', 'normal', 'start', MONO))
    # the tree
    T = {1: (860, 170), 2: (760, 270), 5: (960, 270), 3: (760, 360), 4: (760, 450)}
    SZ = {1: 5, 2: 3, 3: 2, 4: 1, 5: 1}
    for a, c in ((1, 2), (1, 5), (2, 3), (3, 4)):
        (x1, y1), (x2, y2) = T[a], T[c]
        b.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3" class="flow"/>' % (x1, y1 + 24, x2, y2 - 24, YEL))
    for n, (x, y) in T.items():
        b.append('<circle cx="%d" cy="%d" r="24" fill="#0b0f14" stroke="%s" stroke-width="3"/>' % (x, y, GRN if n == 1 else YEL) + text(x, y + 6, str(n), 17, GRN if n == 1 else YEL, 'bold', 'middle', MONO))
        b.append(pill(x + 30, y - 12, 54, 24, 'size %d' % SZ[n], YEL, '#0b0f14', 11))
    b.append('<rect x="880" y="380" width="190" height="86" rx="14" fill="#10202e" stroke="%s"/>' % GRN)
    b.append(text(975, 410, 'answer = sum of sizes', 12.5, '#b6c2d3', 'normal', 'middle', MONO))
    b.append(text(975, 440, '5 + 3 + 2 + 1 + 1 = 12', 17, GRN, 'bold', 'middle', MONO))
    return svg(W, H, '\n'.join(b))

def flash_map():
    W, H = 1100, 330
    b = [stars(22, W, H, 13)]
    b.append(text(40, 50, 'INSIDE THE 8 MB FLASH DUMP', 24, WHITE, '800', 'start', SANS, 3))
    b.append(text(40, 78, 'two gzip streams: the OS base and the overlay that overrides it (schematic, not to scale)', 14.5, '#7d8ba1'))
    segs = [(40, 120, 'RUHRFW header', '0x00, 64 bytes', STEEL), (170, 270, 'gzip stream: OS base', '0xa0', CYAN), (450, 250, 'padding / other data', '...', '#3a4b63'), (710, 300, 'gzip stream: overlay', '0x85f', YEL)]
    for x, w, t, s, col in segs:
        b.append('<rect x="%d" y="110" width="%d" height="78" rx="10" fill="#10202e" stroke="%s" stroke-width="2.5"/>' % (x, w, col))
        b.append(text(x + w / 2, 142, t, 14, col, 'bold', 'middle', MONO)); b.append(text(x + w / 2, 168, s, 13, '#b6c2d3', 'normal', 'middle', MONO))
    b.append('<line x1="40" y1="206" x2="1060" y2="206" stroke="#3a4b63" stroke-width="2"/>')
    for x, lab in ((40, '0x0'), (170, '0xa0'), (710, '0x85f'), (1060, '8 MB')):
        b.append('<line x1="%d" y1="200" x2="%d" y2="212" stroke="#94a3b8" stroke-width="2"/>' % (x, x)); b.append(text(x, 230, lab, 12, '#94a3b8', 'normal', 'middle', MONO))
    # merge
    b.append('<path d="M 305 188 L 305 262 L 560 262" fill="none" stroke="%s" stroke-width="3" class="flow" opacity=".7"/>' % CYAN)
    b.append('<path d="M 860 188 L 860 262 L 700 262" fill="none" stroke="%s" stroke-width="3" class="flow" opacity=".9"/>' % YEL)
    b.append('<rect x="560" y="240" width="140" height="62" rx="12" fill="#0f2a1d" stroke="%s" stroke-width="2"/>' % GRN)
    b.append(text(630, 267, 'active config', 13, GRN, 'bold', 'middle', MONO)); b.append(text(630, 288, 'overlay wins', 12, '#b6c2d3', 'normal', 'middle', MONO))
    b.append(text(40, 300, 'the answers come from the overlay when both have the file', 13, '#7d8ba1', 'normal', 'start', MONO))
    return svg(W, H, '\n'.join(b))

def web_chains():
    W, H = 1100, 470
    b = [stars(26, W, H, 21)]
    b.append(text(40, 50, 'TWO WEB PORTALS, TWO ROUTES TO ROOT', 24, WHITE, '800', 'start', SANS, 3))
    b.append(text(40, 78, 'a template injection gives a low user, a root helper that trusts its input gives the rest', 14.5, '#7d8ba1'))
    def chain(y, title, col, steps):
        out = [text(40, y - 20, title, 16, col, 'bold', 'start', MONO)]
        n = len(steps); w = 188; gap = (1020 - n * w) / (n - 1)
        for i, (t1, t2, c2) in enumerate(steps):
            x = 40 + i * (w + gap)
            out.append('<rect x="%.1f" y="%d" width="%d" height="84" rx="12" fill="#10202e" stroke="%s" stroke-width="2.5"/>' % (x, y, w, c2))
            out.append(text(x + w / 2, y + 34, t1, 13.5, c2, 'bold', 'middle', MONO)); out.append(text(x + w / 2, y + 58, t2, 11.5, '#b6c2d3', 'normal', 'middle', MONO))
            if i < n - 1:
                out.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="3" class="flow" marker-end="url(#arr)"/>' % (x + w + 4, y + 42, x + w + gap - 8, y + 42, col))
        return '\n'.join(out)
    b.append(chain(150, 'Ruhr Flutschutz Portal  (Flask, Jinja2)', CYAN, [
        ('POST /report', 'station={{7*7}}  ->  49', CYAN), ('RCE as portal', 'uid=portal', CYAN),
        ('sudo -l', 'NOPASSWD diag.py', YEL), ('portal_config.py', 'writable, imported by root', YEL), ('ROOT', 'cat /root/root.txt', RED)]))
    b.append(chain(330, 'Lippe Schleuse  (Node.js, EJS)', GRN, [
        ('POST /preview', 'EJS template injection', GRN), ('RCE as www-data', 'uid=www-data', GRN),
        ('schleusd.py', 'root, 127.0.0.1:7891', YEL), ('DIAG LOG', "quote closed in a shell", YEL), ('ROOT', 'cp /root/root.txt /tmp/r', RED)]))
    return svg(W, H, '\n'.join(b))

if __name__ == '__main__':
    for n, f in (('banner.svg', banner), ('dominator-tree.svg', dominator_tree), ('flash-map.svg', flash_map), ('web-chains.svg', web_chains)):
        open(os.path.join(HERE, n), 'w', encoding='utf-8').write(f()); print('wrote', n)
