from get import *
import re
from scipy.spatial.transform import Rotation
from collections import Counter,defaultdict
data=np.memmap('printer.glb',dtype='u1',offset=base,mode='r')
def access(i):
 a1=a['accessors'][i];b=a['bufferViews'][a1['bufferView']]
 dtype={5126:'<f4',5125:'<u4',5123:'<u2',5121:'u1'}[a1['componentType']]
 return np.ndarray((a1['count'],3) if a1['type']=='VEC3' else (a1['count'],),dtype=dtype,buffer=data,offset=b.get('byteOffset',0)+a1.get('byteOffset',0))
def rawmesh(i):
 z=a['meshes'][i];vv=[];ff=[];off=0;cc=[]
 for p in z['primitives']:
  if p.get('mode',4)!=4:continue
  v=access(p['attributes']['POSITION']);f=access(p['indices']).reshape(-1,3)
  vv.append(v);ff.append(f.astype(np.int32)+off);off+=len(v);cc.extend([p.get('material',0)]*len(f))
 return np.vstack(vv)*1000,np.vstack(ff),np.array(cc,dtype=np.int32)
def walk(i,mat=np.eye(4),nodes=[]):
 n=a['nodes'][i];m=np.eye(4)
 if 'matrix' in n:m=np.array(n['matrix']).reshape(4,4).T
 else:
  if 'rotation' in n:m[:3,:3]=Rotation.from_quat(n['rotation']).as_matrix()
  m[:3,:3]=m[:3,:3]@np.diag(n.get('scale',[1,1,1]))
  m[:3,3]=n.get('translation',[0,0,0])
 m[:3,3]*=1000
 if 'mesh' in n:
  yield (i,n['mesh'],mat@m,nodes+[n['name']])
 for j in n.get('children',[]):yield from walk(j,mat@m,nodes+[n['name']])
if __name__=='__main__':
 import pickle
 meshes=[rawmesh(i) for i in range(len(a['meshes']))]
 scene={}
 for i,j,m,chain in walk(0):
  v,f,c=meshes[j]
  xyz=v@m[:3,:3].T+m[:3,3];bb=np.r_[xyz.min(axis=0),xyz.max(axis=0)]
  scene[i]=(j,m,chain,bb)
 pickle.dump((scene,meshes,a['materials']),open('main.pkl','wb'),protocol=5)
 byroot=defaultdict(list)
 for i,(j,m,p,b) in scene.items():
  byroot[p[1] if len(p)>3 else 'upper'].append((i,p[-1],b))
 with open('nodes.txt','w') as f:
  for key,items in byroot.items():
   print(key,len(items))
   for i,n,b in items:print(i,n[:68],*np.round(b,2),file=f)
