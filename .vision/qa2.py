from internal import Z
from insview import *
from trimesh.collision import CollisionManager
from scipy.spatial import cKDTree
import csv
cloud=np.load('loopcloud.npy')
for k,v,f,c in rec:
 if k[0]=='A':
  m=tm.Trimesh(v,f,process=False)
  pts=cloud[(cloud[:,1]<170)&(cloud[:,0]<-340)]
  if k=='A cradle':
   for r in np.unique(pts[:,3]):
    p=pts[pts[:,3]==r,:3]
    if len(p)==0:continue
    from scipy.spatial import cKDTree
    # only check points near the mount
    lo,hi=m.bounds
    z=np.linalg.norm(np.maximum(np.maximum(lo-p,p-hi),0),axis=1)-r
    p=p[z<10]
    if not len(p):continue
    print('near',r,len(p),flush=True)
    import vtk
    from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray
    a=vtk.vtkPoints();a.SetData(numpy_to_vtk(v,deep=True));cells=vtk.vtkCellArray();cells.SetCells(len(f),numpy_to_vtkIdTypeArray(np.c_[np.full(len(f),3),f].astype('int64').ravel(),deep=True));obj=vtk.vtkPolyData();obj.SetPoints(a);obj.SetPolys(cells);tree=vtk.vtkStaticCellLocator();tree.SetDataSet(obj);tree.BuildLocator();cp=[0.,0.,0.];num=vtk.mutable(0);subid=vtk.mutable(0);dist=vtk.mutable(.0);best=100
    for z in p:
     tree.FindClosestPoint(z,cp,num,subid,dist)
     if dist.get()<best**2:best=dist.get()**.5
    print('hose sample',r,best-r,flush=True)
with open(out/'Installed stations.csv','w') as w:
 csvout=csv.writer(w);csvout.writerow(['ID','Base X','Base Y','Base Z','Lens X','Lens Y','Lens Z','Axis X','Axis Y','Axis Z','Horizontal FoV assumed'])
 for c,cam in zip(config,cc):csvout.writerow([c[0],*c[1],*cam[0].round(2),*axes(c)[1].round(4),cam[-1]])
for nm,cam in zip(keys[:6],cc):cams[nm]=cam
from finalstudy import poses
Q=np.c_[np.mgrid[0:251:5,0:251:5].T.reshape(-1,2)+[-320,30.8],np.full(2601,-213.35)]
orig=[];base=[]
for cam in cc:
 p,R,F=project(*cam);view=(Q-p)@R.T;base.append(np.all(abs(view[:,:2])<view[:,2:]*F,axis=1));orig.append(p)
for k,v,f,c in rec:
 if 'diffuser' in k:
  idx=int(k[1])-1;_,start,along,i,length=bars[idx]
  orig.extend(np.linspace(start,start+length*along,11)-Z*8.7+(.64278761*i-.76604444*Z)*4.8)
P=np.repeat(orig,len(Q),axis=0);V=np.tile(Q,(len(orig),1))-P
def hit(sc,shift=0):
 return (cast(sc,P-shift,V)['tfar']>.99999).reshape(len(orig),-1)
fixed=hit(static['fixed'])&hit(static['kit'])
res=[];bc={};lights=[]
for xy in poses:
 d=np.r_[xy-[125,122.451],0]
 if xy[1] not in bc:bc[xy[1]]=hit(static['beam'],[0,d[1],0])
 z=fixed&bc[xy[1]]&hit(static['head'],d)&hit(tri(*mobile(xy)))
 res.append(z[:6]&base);lights.append(z[6:].reshape(6,11,-1).sum(1))
np.savez('internalresults',m=res,l=lights)
v=np.array(res).sum(1);s=(v>0).mean(1)
print('stats',s.mean(),s.min(),poses[s.argmin()],(v>=2).mean(),(v>=3).mean(),np.mean(np.array(res),axis=(0,2)))
q=(np.array(lights)>=3).sum(1)
print('bars',[(q>=n).mean()for n in [1,2,3]])
with open(out/'Level coverage.csv','w')as file:
 w=csv.writer(file);w.writerow(['X','Y','visible %','2 or more %','unseen points','2+ bar paths %'])
 for xy,counts,b in zip(poses,v,q):w.writerow([*xy,round((counts>0).mean()*100,3),round((counts>1).mean()*100,3),int((counts==0).sum()),round((b>1).mean()*100,3)])
