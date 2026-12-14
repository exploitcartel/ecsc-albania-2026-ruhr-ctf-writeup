"""Find the gzip streams in the flash dump, unpack them and print the settings asked in the challenge."""
import sys, re, zlib, io, tarfile
fw = open(sys.argv[1], 'rb').read()
print('header:', fw[:6].decode(), ' size:', len(fw))
files = {}
for m in re.finditer(rb'\x1f\x8b\x08', fw):
    d = zlib.decompressobj(31); data = d.decompress(fw[m.start():m.start() + 65536])
    names = []
    with tarfile.open(fileobj=io.BytesIO(data)) as tf:
        for ti in tf: names.append(ti.name); files.setdefault(ti.name, {})[hex(m.start())] = tf.extractfile(ti).read().decode()
    print(f'gzip stream at {hex(m.start())}: {", ".join(names)}')
act = lambda n: files[n][max(files[n], key=lambda k: int(k, 16))]
print()
print('OS         :', re.search(r'NAME="(.*)"', act('etc/os-release')).group(1), re.search(r'VERSION="(.*)"', act('etc/os-release')).group(1))
print('Kernel     :', act('etc/kernel-version').strip())
print('root hash  :', act('etc/shadow').split(':')[1][:18] + '...')
print('PPPoE user :', act('etc/ppp/chap-secrets').split()[0])
w = act('etc/config/wireless'); print('WiFi SSID  :', re.search(r'ssid (\S+)', w).group(1)); print('WiFi pass  :', re.search(r'key (\S+)', w).group(1))
print('Forwarded  :', ','.join(re.findall(r'redirect (\d+)', act('etc/config/firewall'))))
print('Crontab    :', re.search(r'/dev/tcp/(\S+)/(\d+)', act('etc/crontabs/root')).expand(r'\1:\2'), '(reverse shell)')
