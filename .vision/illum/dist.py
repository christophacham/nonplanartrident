from opt import *
import trimesh as tm
from trimesh.collision import CollisionManager
import ctypes as ct
arr=np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')
s=(root/'check.py').read_text()
exec(s[s.index('cc='):s.index('def mesh(')].replace("Path('bvh.so')","(root/'bvh.so')").replace("root=Path('../..')",""))
def bb(light):
 c,a,l,n,w=bars[light];t=6 if light=='right' or light.startswith('rear') else 8
 tr=np.eye(4);tr[:3,:3]=np.stack([a,np.cross(n,a),n],axis=1)
 tr[:3,3]=c-n*t/2
 return tm.creation.box([l,w,t],transform=tr)
def boundscheck():
 for key in keys[2:]:
  m=bb(key);lo,hi=m.bounds
  def gap(v,f,shiftlo=0,shifthi=0):
   cp=v[f,:3];g=np.linalg.norm(np.maximum.reduce([cp.min(1)+shiftlo-hi,lo-(cp.max(1)+shifthi),np.zeros((len(cp),3))]),axis=1)
   return g.min(),f[g<20]
  sc=CollisionManager()
  for k,(v,f)in [('frame',D['fixed']),('kit',fuse(src))]:
   z,ff=gap(v,f)
   if len(ff):
    a=tm.Trimesh(v[:,:3],ff,process=False);a.remove_unreferenced_vertices();sc.add_object(k,a)
  fixedgap=sc.min_distance_single(m,return_name=True)if len(sc._objs)else (20,'+')
  beamgap=gap(*D['beam'],[0,-122.451,0],[0,127.549,0])[0]
  headgap=min(gap(*fuse([(v,f)for n,v,f in r]),[-125,-122.451,0],[125,127.549,0])[0]for r in heads.values())
  loc=points(key,11,3).reshape(-1,3);a=[]
  for p,r,w in camlist:
   q=(loc-p)@r.T;within=np.all(abs(q[:,:2])<q[:,2:]*w,1)
   valid=within&staticclear(np.broadcast_to(p,loc.shape),loc-p)&(unit(loc-p)[:,2]>np.sin(np.radians(cutoff(key))))&((loc-p)@bars[key][3]<0)
   a.append(valid.sum())
  print(key,'box',np.round(m.bounds.ravel(),1),'static',fixedgap,'beam',round(beamgap,1),'head',round(headgap,1),'glare',np.array(a),flush=True)
def run():
 tree=Tree({k:(bb(k).vertices,bb(k).faces) for k in keys[:5]})
 d=np.load(root/'raster3.npz');best=[(100,'limit',0)]*4
 for x,xy in zip(d['x'],d['xy']):
  cp=poles(x,xy);p=M@cp
  centers,rots=clipFrames(p,cp,x)
  z=[tree.gap(a,r,25)for a,r in zip([*p,centers],[10.5,3.5,2.5,21])]
  best=[min(a,b)for a,b in zip(best,z)]
 print(len(d['x']),best,flush=True)
if __name__=='__main__':run();boundscheck()
