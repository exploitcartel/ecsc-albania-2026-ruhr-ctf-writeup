"""Rebuild the PDF exfiltrated over DNS: queries <seq>.<b64>.<b64>.exfil.ruhrscada-cdn.de, sorted by <seq>."""
import sys, re, zlib, base64
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import pc
chunks = {}
for n, ts, fr in pc.packets(sys.argv[1]):
    x = pc.parse(fr)
    if not x or x['p'] != 'udp' or x['dp'] != 53: continue
    d = x['pl']; i = 12; labels = []
    while d[i]: labels.append(d[i + 1:i + 1 + d[i]].decode()); i += 1 + d[i]
    if labels[-3:] == ['exfil', 'ruhrscada-cdn', 'de'] and labels[0].isdigit(): chunks[int(labels[0])] = ''.join(labels[1:-3])
print(f'{len(chunks)} chunks, sequence {min(chunks)}..{max(chunks)}')
b = ''.join(chunks[k] for k in sorted(chunks)).replace('-', '+').replace('_', '/')
pdf = base64.b64decode(b + '=' * (-len(b) % 4)); open(sys.argv[2], 'wb').write(pdf)
print(f'{sys.argv[2]}: {len(pdf)} bytes, starts with {pdf[:8]!r}')
for m in re.finditer(rb'stream\r?\n(.*?)\r?\nendstream', pdf, re.S):
    try: txt = zlib.decompress(m.group(1))
    except zlib.error: continue
    for s in re.findall(rb'\((.*?)\) Tj', txt): print('text:', s.decode())
