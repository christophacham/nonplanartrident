import json,struct,pathlib,re,numpy as np
path=pathlib.Path.home()/'Downloads/R2 Main drop audit.glb'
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
if __name__=='__main__':
 print(len(B),len(N))
 for i in N:
  if i not in B:print(i,N[i][:60])
  elif (B[i][0,2]<-499 and B[i][1,2]>-500 and (B[i][1,2]-B[i][0,2])>3) or any(x in N[i].lower() for x in ['12032','6020','controller and bldc','rear corner','umbilical','tie deck']):show(i)
