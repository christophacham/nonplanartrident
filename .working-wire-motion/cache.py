import json,struct,pathlib,re,numpy as np
path=pathlib.Path.home()/'Downloads/00 Trident R2 250 - Nonplanar.glb'
f=path.open('rb');h=f.read(20);n=struct.unpack('<I',h[12:16])[0]
d=json.loads(f.read(n));ns=d['nodes']; ac=d['accessors'];mv=d['bufferViews'];m=d['meshes']
T={};B={};N={};P={}
def walk(i=0,t=np.eye(4)):
 q=ns[i];a=t@np.array(q.get('matrix',np.eye(4))).reshape(4,4).T
 T[i]=a;N[i]=q['name']
 if 'mesh' in q:
  k=m[q['mesh']]
  v=np.array([[ac[p['attributes']['POSITION']][z] for z in ('min','max')] for p in k['primitives']]).reshape(-1,3)
  v=1000*(v@a[:3,:3].T+a[:3,3]);B[i]=np.array([v.min(0),v.max(0)])
 for j in q.get('children',[]):P[j]=i;walk(j,a)
walk()
def raw(a):
 t=ac[a];v=mv[t['bufferView']]
 f.seek(28+n+v.get('byteOffset',0)+t.get('byteOffset',0))
 typ={5121:'u1',5123:'u2',5125:'u4',5126:'f4'}[t['componentType']]
 cnt=t['count']*(3 if t['type']=='VEC3' else 1)
 return np.frombuffer(f.read(cnt*np.dtype(typ).itemsize),dtype=typ).reshape(-1,3)
def mesh(i):
 import trimesh as tr
 k=m[ns[i]['mesh']];v=[];ind=[];nn=0
 for p in k['primitives']:
  verts=raw(p['attributes']['POSITION'])
  v.append(verts);ind.append(raw(p['indices']).astype(int)+nn);nn+=len(verts)
 a=T[i];v=1000*(np.vstack(v)@a[:3,:3].T+a[:3,3])
 return tr.Trimesh(v,np.vstack(ind))
def show(i,mes=False):
 b=mesh(i).bounds if mes else B[i];print(i,N[i][:35],np.round(b.flatten(),2))

import trimesh as tr,zipfile,io,cadquery as cq,pickle
from pathlib import Path
obs={}
for i,bb in B.items():
 if i<850:continue
 a,b=bb
 if ((b[1]<290 or b[0]<-130) and (a[0]>-300 or b[1]<290)) and (b[0]<-58 or b[1]<145 or a[2]>-95):continue
 if 'a]_cable_bridge_3hole' in N[i]:continue
 obs[str(i)+' '+N[i]]=mesh(i)
for zfile in ['R2 50B four-panel comparison.zip','R2 direct 6020 hardware.zip','R2 direct integral skirts.zip']:
 z=zipfile.ZipFile(Path.home()/'Downloads'/zfile)
 for k in z.namelist():
  v=tr.load(io.BytesIO(z.read(k)),file_type='stl',process=False)
  bb=v.bounds
  if bb[0,1]>404 or bb[1,1]<308 or bb[0,2]>-443 or bb[1,2]<-550:continue
  obs[k.split(' - ',1)[-1]]=v
def tri(o):
 v,ff=o.tessellate(.04,.22)
 return tr.Trimesh(np.array([q.toTuple() for q in v]),ff)
for path in sorted(Path('.working-cpap').glob('41_*.brep')):
 o=cq.Shape.importBrep(str(path));obs[path.stem]=tri(o)
def save(name):
 with open('.working-wire-motion/'+name+'.pkl','wb') as file:pickle.dump({k:(np.array(v.vertices),np.array(v.faces)) for k,v in obs.items()},file)
 print(name,len(obs),flush=True)
save('basic')
base=Path('outputs/R2 250')
for label,src in [('servo',base/'Crossbow C/37 Internal servo lead and 2020 clips.step'),('fan',base/'Nonplanar ducts/12032 pair - installed.step'),('cpap',base/'Four-wall truss arms/42 CPAP - hose and umbilical.step')]:
 for i,o in enumerate(cq.importers.importStep(str(src)).val().Solids()):
  obs[label+str(i)]=tri(o)
 print(label,len(obs),flush=True)
save('actual')
