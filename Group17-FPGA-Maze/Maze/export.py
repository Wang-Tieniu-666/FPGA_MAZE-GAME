"""Losslessly expand the captured RGB565 bus into PNG. No scene drawing."""
from pathlib import Path
import zlib,struct,hashlib
from collections import Counter
def word(i):return struct.pack('>I',i)
def chunk(tag,b):return word(len(b))+tag+b+word(zlib.crc32(tag+b))
def expand(n):
 r=n>>11;g=n>>5&63;b=n&31
 return bytes([r<<3|r>>2,g<<2|g>>4,b<<3|b>>2])
for f in sorted(Path(__file__).parent.glob('*.raw')):
 data=f.read_bytes()
 assert len(data)==640*480*2
 pix=[x for x, in struct.iter_unpack('>H',data)]
 hist=Counter(pix);lut={n:expand(n) for n in hist}
 assert all(((c[0]>>3)<<11|(c[1]>>2)<<5|c[2]>>3)==k for k,c in lut.items())
 raw=b''.join(b'\x00'+b''.join(lut[n] for n in pix[j:j+640]) for j in range(0,len(pix),640))
 f.with_suffix('.png').write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',word(640)+word(480)+bytes([8,2,0,0,0]))+chunk(b'IDAT',zlib.compress(raw,9))+chunk(b'IEND',b''))
 pts=[(i%640,i//640) for i,n in enumerate(pix) if n==0xffe0]
 print(f.name,'yellow',len(pts),'red',hist[0xfb29],'exit',hist[0x0760],'bounds',[(min(a),max(a)) for a in zip(*pts)],hashlib.sha256(data).hexdigest()[:12])

