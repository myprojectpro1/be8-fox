import sys,gzip
sys.path.insert(0,__file__.rsplit('/',1)[0])
from bootlib import *
d=open(sys.argv[1],'rb').read()
ps,ks,rs,k,r=parts(d)
print('header version',struct.unpack('<I',d[40:44])[0],'ramdisk',rs,'kernel',ks)
files=cpio(gzip.decompress(r)); names={n for n,_,_ in files}
print(len(files),'entrées dans le ramdisk')
need=['system/bin/init','system/bin/recovery','system/bin/linker','system/bin/adbd','system/bin/fastbootd']
miss=[n for n in need if n not in names]
for n in need: print(('OK     ' if n in names else 'ABSENT ')+n)
if miss: print('ERREUR: ramdisk incomplet, NE PAS FLASHER'); sys.exit(1)
