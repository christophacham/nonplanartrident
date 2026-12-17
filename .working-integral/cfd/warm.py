import re,sys,numpy as np
from pathlib import Path
from analysis import read
n=Path(sys.argv[1]);src=Path(sys.argv[2])
t=max(int(v.name) for v in src.glob('[1-9]*') if (v/'phi').exists())
old=np.load(src/'mesh.npz');new=np.load(n/'mesh.npz')
m,nf=old['fluid'],new['fluid']
assert np.array_equal(new['x'],old['x']) and m.shape==nf.shape
f0=np.zeros(nf.shape,np.int32);f0[m]=np.arange(m.sum())
for fld in ['p','U','k','omega','nut']:
 v=read((src/str(t)/fld).read_bytes())
 init=v[f0[nf]]
 init[~m[nf]]={'U':0,'p':0,'k':.15,'omega':500,'nut':0}[fld]
 file=n/'0'/fld
 data=file.read_bytes().replace(b'format ascii',b'format binary')
 sub=b'nonuniform List<'+(b'vector' if fld=='U' else b'scalar')+b'>\n%d\n('%len(init)+init.tobytes()+b')'
 file.write_bytes(re.sub(rb'(?<=internalField )uniform [^;]+',lambda a:sub,data))
print('initial',src,t)
