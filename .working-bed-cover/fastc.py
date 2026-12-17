from validate import *
from scipy.optimize import brentq
def bezier(p,q,r,s):
 t=np.linspace(0,1,81)[:,None]
 return (1-t)**3*p +3*(1-t)**2*t*q+3*(1-t)*t*t*r+t**3*s
def path(h):
 z=-281+h/2.
 th=np.linspace(0,np.pi,181)
 u=np.stack((-276.5+28.5*np.cos(th),th*0+364.15,z+28.5*np.sin(th)),axis=1)
 v=bezier([-305.,364.15,-418.],[-305.,364.15,-448.],[-269.95,373.3,-456.],[-269.95,373.3,-488.])
 return np.vstack([[-248,364.15,-344+h],u,[[-305,364.15,-390]],v,[[-269.95,373.3,-525]]])
def tilt(A,h):
 p=(A@[-253.,276.,-309.,1])[:3]
 end=-344.+h
 # A smooth reference through the open right edge of the face
 u=np.linspace(0,np.pi/2,60)
 arc=np.column_stack((-248.+0*u,335.65+28.5*np.sin(u),end-28.5*np.cos(u)))
 def loop(d):
  q=(p+arc[0])/2+np.array([-d,5.,0.])
  w=np.array([0.,16.,-17.])
  a=bezier(p,p+A[:3,:3]@[-27.,14.,-7.],q-w,q)
  b=bezier(q,q+w,arc[0]-[0,24,0],arc[0])
  return np.vstack([a,b[1:],arc[1:]])
 def length(d):return np.linalg.norm(np.diff(loop(d),axis=0),axis=1).sum()
 target=161
 return loop(brentq(lambda d:length(d)-target,0,90)) if length(0)<target else loop(0)
if __name__=='__main__':
 from poses import getpose
 import scipy.interpolate as si
 def ds(pts):
  arc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]
  return si.interp1d(arc,pts,axis=0)(np.linspace(0,arc[-1],int(np.ceil(arc[-1]/.4))))
 def near(m,v):
  from init import mesh as vtmesh;import vtk
  g=vtmesh(np.array(m.vertices),np.array(m.faces))
  b=vtk.vtkStaticCellLocator();b.SetDataSet(g);b.BuildLocator()
  pt=[0.,0.,0.];id=vtk.reference(0);sub=vtk.reference(0);d2=vtk.reference(0.0)
  def dist(p):
   b.FindClosestPoint(p,pt,id,sub,d2);return float(d2)**.5
  d=np.array([dist(p) for p in v])
  p=np.argmin(d)
  return np.round(d[p]-4.25,4),np.round(v[p],2)
 parts=loadparts()
 bolts,mc,mv=hardware()
 scene=[]
 for n,c,v,t in get():
  if n in ('rear','fl','fr','plate'):continue
  pt=v[t];k=(pt.max(1)>[-352,320,-535]).all(1)&(pt.min(1)<[-213,408,-181]).all(1)
  if not k.any():continue
  m=tm.Trimesh(v,t[k],process=False);m.remove_unreferenced_vertices()
  scene.append(m)
 fixed=tm.util.concatenate(scene+[merge(parts[:4]+bolts+mc)])
 moving=merge([parts[-1]]+mv)
 for i in range(4):
  a,h=getpose(i)
  vv=ds(path(h));w=ds(tilt(a,h))
  print('pose',i,h,'to stationary',near(fixed,vv),'to moving',near(moving,vv-[0,0,h]),'tail',near(fixed,w),'tail to moving',near(moving,w-[0,0,h]))
  print('bottom',near(fixed,vv[vv[:,2]<-490]))
