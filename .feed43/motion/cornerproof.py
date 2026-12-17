from cad44 import *
from scipy.optimize import minimize_scalar
from scipy.interpolate import BSpline
rail=g0(488)
tip=cq.Solid.makeSolid(max(read(cpap/'31_55.brep').Shells(),key=lambda g:len(g.Faces()))).translate(tuple(A))
plate=read(folder/'part0.brep').translate((0,0,80.9))
print('tip gap',tip.distance(plate),tip.BoundingBox().zmin,plate.BoundingBox().zmax,flush=True)
for i in [0,2]:
 d=np.load(folder/('sweep%d.npz'%i))
 a=np.loadtxt(folder/('fine%d.csv'%i),delimiter=',',skiprows=1)
 for j in [np.argmin(a[:-2,31]),len(a)-3,len(a)-2]:
  sol=poles(d['x'][j],d['xy'][j])[2];curve=BSpline(np.arange(-3,n+4),sol,3)
  fn=lambda u:rail.distance(cq.Vertex.makeVertex(*curve(u)))-2
  q=M@sol
  dist=np.hypot(np.maximum(0,q[:,0]+380),np.maximum(0,-40-q[:,2]))
  idx=dist.argmin()
  r=minimize_scalar(fn,bounds=((idx-15)/30,(idx+15)/30),method='bounded')
  print('rail',i,j,a[j,:2],r.fun,curve(r.x),flush=True)
