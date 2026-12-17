from pathlib import Path
s=Path('mesh.py').read_text()
s=s.replace('def check(a):','''cached={}
def check(a):
 lo=a.bounds[0]-.11;hi=a.bounds[1]+.11''').replace('vv=v[f]\n   filt=((vv.min(1)<=a.bounds[1]+.12).all(1))&((vv.max(1)>=a.bounds[0]-.12).all(1))\n   if not filt.any():continue\n   vv=vv[filt].reshape(-1,3);','''if i not in cached:
    vv=v[f];cached[i]=(vv.min(1).T.copy(),vv.max(1).T.copy())
   mi,ma=cached[i]
   filt=(mi[0]<hi[0])&(ma[0]>lo[0])&(mi[1]<hi[1])&(ma[1]>lo[1])&(mi[2]<hi[2])&(ma[2]>lo[2])
   if not filt.any():continue
   vv=v[f[filt]].reshape(-1,3);''')
Path('mesh.py').write_text(s)
