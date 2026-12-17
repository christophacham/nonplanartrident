from sweep import *
import cadquery as cq
import csv
from scipy.spatial import cKDTree
def dynamic(k):
 p=pickle.load(open(root/'.alps-mech/alps.pkl','rb'))
 m=tm.load(here/(k+'-fitted.stl'))
 r=Group([('R',black,m),('L',black,m.copy().apply_scale([-1.,1.,1.]))])
 f = bvh(combine(r))
 def gap(parts,sign=-1):
  obj=bvh(combine(parts))
  return [dist(obj,f,[0,sign*y,0]) for y in np.arange(0,60.01,.25)]
 aa=np.asarray(gap(p[:20]));bb=np.asarray(gap(p[20:]));dd=np.asarray(gap(dock(),-1))
 out=np.stack([np.arange(0,60.01,.25),aa,bb,dd],axis=1)
 np.savetxt(here/(k+'-gaps.csv'),out,delimiter=',',header='Extraction mm,Core to ducts mm,Carrier to ducts mm,Earlier dock to ducts mm',comments='',fmt='%.6f')
 print(k,'min clearance',out[:,1:].min(0), 'at',out[out[:,1:].argmin(0),0],flush=True)
 v=combine(r).vertices
 rr=np.hypot(v[:,0],v[:,1]);a=np.degrees(np.arctan2(v[:,2],rr-.75))
 print('duct',metric(combine(r)),v[a.argmin()],'combined',metric(combine(r+p)),flush=True)
if __name__=='__main__':
 for k in sys.argv[1:]:dynamic(k)
