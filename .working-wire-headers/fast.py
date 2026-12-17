exec(open('fancheck.py').read().split('if len(sys.argv)<2')[0])
from scipy.spatial import cKDTree
from harness import detailed
orig=pickle.load(open('../.working-loom/obs.pkl','rb'))
pool={}
for n,(v,f) in orig.items():
 a,b=v.min(0),v.max(0)
 if b[2]<-550 or a[2]>-506 or a[1]>263 or b[1]<14:continue
 o=tr.Trimesh(v,f,process=False)
 pool[n]=(o,a,b)
def test(k,m,pts,r,limit=1):
 a,b=m.bounds;parts={}
 kd=cKDTree(pts)
 for n,(o,c,d) in pool.items():
  if (a-limit>d).any() or (b+limit<c).any():continue
  P=pts[((pts>c-r-limit-.3)&(pts<d+r+limit+.3)).all(axis=1)]
  if len(P)==0:continue
  # A narrow triangle shortlist for the packet near this wire
  corners=o.triangles
  lo,hi=corners.min(1),corners.max(1)
  ok=((hi>a-limit)&(lo<b+limit)).all(axis=1)
  I=np.where(ok)[0];mm=(hi[ok]+lo[ok])*.5;rg=np.linalg.norm(hi[ok]-mm,axis=1)
  keep=kd.query(mm)[0]<=rg+r+limit+.4
  if keep.any():parts[n]=tr.Trimesh(o.vertices,o.faces[I[keep]],process=False)
 filtered(m,parts,limit)
for k in current:
 print(k,flush=True)
 m=R[k]
 test(k,tube(m['points'],.75),detailed(m,.35),.75)
for k,p,axis,r,kw in T:
 v=tr.creation.cylinder(radius=r,segment=np.array([p,p])+np.array([-1.8,1.8])[:,None]*axis)
 print(k,flush=True);test(k,v,p+axis*np.linspace(-1.8,1.8,10)[:,None],r)
