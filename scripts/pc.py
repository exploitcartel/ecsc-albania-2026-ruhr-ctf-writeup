import struct
def packets(path):
    d = open(path, 'rb').read()
    magic, = struct.unpack_from('<I', d, 0)
    i = 24; n = 0
    while i + 16 <= len(d):
        ts, us, cap, orig = struct.unpack_from('<IIII', d, i); i += 16
        fr = d[i:i + cap]; i += cap; n += 1
        yield n, ts + us / 1e6, fr
def parse(fr):
    if len(fr) < 34 or fr[12:14] != b'\x08\x00': return None
    ihl = (fr[14] & 15) * 4; pr = fr[23]
    src = '.'.join(map(str, fr[26:30])); dst = '.'.join(map(str, fr[30:34]))
    o = 14 + ihl
    if pr == 6 and len(fr) >= o + 20:
        sp, dp, seq, ack = struct.unpack('>HHII', fr[o:o + 12]); off = (fr[o + 12] >> 4) * 4
        tl = struct.unpack('>H', fr[16:18])[0]
        pl = fr[o + off:14 + tl]
        return dict(p='tcp', src=src, dst=dst, sp=sp, dp=dp, seq=seq, ack=ack, fl=fr[o + 13], pl=pl)
    if pr == 17:
        sp, dp = struct.unpack('>HH', fr[o:o + 4]); return dict(p='udp', src=src, dst=dst, sp=sp, dp=dp, pl=fr[o + 8:])
    return dict(p=pr, src=src, dst=dst, pl=b'')
