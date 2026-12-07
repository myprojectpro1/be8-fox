import struct,gzip,hashlib
PG=2048
def parts(d):
    ks,ka,rs=struct.unpack('<3I',d[8:20]); ps=struct.unpack('<I',d[36:40])[0]
    pg=lambda n:(n+ps-1)//ps*ps
    return ps,ks,rs,d[ps:ps+ks],d[ps+pg(ks):ps+pg(ks)+rs]
def cpio(c):
    i=0;out=[]
    while c[i:i+6]==b'070701':
        g=lambda k:int(c[i+6+8*k:i+14+8*k],16)
        m,fz,nz=g(1),g(6),g(11); n=c[i+110:i+110+nz-1].decode()
        ds=(i+110+nz+3)&~3; out.append((n,m,c[ds:ds+fz])); i=(ds+fz+3)&~3
        if n=='TRAILER!!!':break
    return out
