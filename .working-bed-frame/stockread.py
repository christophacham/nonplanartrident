from pars import *
import pickle,os
def triple(n):
 return np.array([float(x) for x in line(n).split(b',(')[-1].split(b')')[0].replace(b'\n',b'').split(b',')])
def frame(n):
 o,z,x=[triple(i) for i in refs(n)]
 T=np.eye(4);T[:3,:3]=np.array([x,np.cross(z,x),z]).T;T[:3,3]=o
 return T
def transform(n):
 a,b=refs(refs(refs(ctx[pds[n]])[0])[-1])
 return frame(b)@np.linalg.inv(frame(a))
def leaf(n):
 p=Path(f'part{n}.step')
 if not p.exists():
  todo=[sdr[pds[n]],sr[refs(sdr[pds[n]])[1]]];picked=set()
  while todo:
   k=todo.pop()
   if k not in picked:picked.add(k);todo.extend(refs(k))
  with open(p,'wb') as out:
   out.write(f[0]+b'\nDATA;\n')
   for k in sorted(picked):out.write(line(k)+b'\n')
   out.write(b'ENDSEC;\nEND-ISO-10303-21;\n')
 return cq.importers.importStep(str(p)).val()
def top(a,T=np.eye(4),tag=''):
 if a==2547916:return T
 match=[(n,u)for n,(u,v)in edges.items() if v==a]
 n,u=match[0]
 return top(u,transform(n)@T)
from scipy.spatial.transform import Rotation
out={}
for n,(u,v) in edges.items():
 if n not in [6471,6472,6479,6473,6474,6475,6476,6477,7430,7433,7435,7436,7437,7438,7439,7440] and not (b'T-nut' in line(n) and u==2548441) and not (b'M5x16' in line(n) and u==2548441): continue
 T=top(u,transform(n));g=leaf(v)
 vec=Rotation.from_matrix(T[:3,:3]).as_rotvec(degrees=True)
 if np.linalg.norm(vec)>1e-6:g=g.rotate((0,0,0),tuple(vec),np.linalg.norm(vec))
 g=g.translate(tuple(T[:3,3]));b=g.BoundingBox()
 print(n,line(v).split(b"'")[1].decode(),np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],3),flush=True)
 if n in (6471,6472,6475,6479):print(T.round(4))
 g.exportBrep('r%d.brep'%n);out[n]=T
pickle.dump(out,open('stock.bin','wb'))
