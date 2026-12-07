# Reconstruit l'image avec l'en-tete ET le kernel d'origine + le ramdisk OrangeFox
import sys,gzip,hashlib,struct
sys.path.insert(0,__file__.rsplit('/',1)[0])
from bootlib import *
built,hdr,kern,out=sys.argv[1:5]
d=open(built,'rb').read(); _,_,rs,_,r=parts(d)
h=bytearray(open(hdr,'rb').read()); k=open(kern,'rb').read()
ps=2048; pg=lambda n:(n+ps-1)//ps*ps
struct.pack_into('<I',h,16,len(r))
sha=hashlib.sha1()
for b in (k,r,b''): sha.update(b); sha.update(struct.pack('<I',len(b)))
h[576:608]=sha.digest()+b'\0'*12
img=bytes(h)+k+b'\0'*(pg(len(k))-len(k))+r+b'\0'*(pg(len(r))-len(r))
assert len(img)<=33554432-65536, 'image trop grosse'
open(out,'wb').write(img+b'\0'*(33554432-len(img)))
print('OK',out,len(r),'octets de ramdisk')
