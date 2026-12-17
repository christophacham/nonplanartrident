from basic import *
from scipy.spatial import cKDTree
from collections import defaultdict
from functools import lru_cache
routes=json.load(open('../.working-full/paths.json'))
names=[];width=[];ws=[]
skipw=['A02','A03','A04','A10','A11','A12','A20','A21','A22','A31','A33','A34','A35','A36','D10','D11','D12','V01','V02','K04','K05','EV1','EV2']
for o in routes:
 p=np.array(o['points'])
 if p[:,2].min()>-500:continue
 pts=np.vstack([np.linspace(a,b,1+int(np.linalg.norm(a-b)*3),endpoint=False) for a,b in zip(p,p[1:])]+[p[-1]])
 names+=[o['id']]*len(pts);width+=[o['diameter']/2]*len(pts);ws.append(pts)
xyz=np.vstack(ws);wid=np.array(width);ids=np.array(names)
def nearest(d,mn=0):
 J={};IX=np.argsort(d)
 for a in IX[:400]:
  n=names[a]
  if not n in J:J[n]=(round(float(d[a]),2),xyz[a].round(1).tolist())
 return list(J.items())[:mn]if mn else {k:v[0]for k,v in J.items()if v[0]<1.25}
def test(p1,p2):
 dd=np.maximum(xyz-p2,np.array(p1)-xyz);return np.linalg.norm(np.maximum(0,dd),axis=1)+np.minimum(0,dd.max(1))-wid
def cw(x,y):
 return np.linalg.norm(xyz[:,:2]-[x,y],axis=1)-wid+np.maximum(0,-551.-xyz[:,2])+np.maximum(0,xyz[:,2]+508)
if __name__=='__main__':
 for y in [53,105,155,205,255,303]:print(y,nearest(cw(-190.54,y),4))
 for x in [-206,-198,-194,-182]:
  for y in [139,156,184,212,229]:
   print(x,y,nearest(test([x-13,y-34,-562],[x+13,y+34,-546])))
 print('Drop from plate until wires at 3D center')
 for z in [-515,-525,-534,-542,-549]:
  print(z,nearest(test([-208,158,z-5],[-177,244,z])))
