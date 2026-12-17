import numpy as np,trimesh as tr,sys
def check(n):
 m=tr.load(n+'.stl')
 import vtk
 # section comparison between old and new on direct frontal lines
 from shapely import LineString,linestrings,intersection,bounds,union_all
 res=[]
 for z in np.arange(-585.85,-520,.5):
  q=m.section(plane_origin=[0,0,z],plane_normal=[0,0,1])
  l=union_all([LineString(p[:,:2]) for p in q.discrete])
  x=np.arange(75.12,171,.4)
  v=linestrings([[(i,-90),(i,11)] for i in x])
  res.append(bounds(intersection(l,v))[:,1])
 return np.array(res)
a=check('openlive')
b=check(sys.argv[1])
c=a-b
for d in [0.025,.1,.5,1,3]:
 idx=np.where(np.abs(c)>d)
 print(d,len(idx[0]),np.nanmax(c),np.nanmin(c))
 if len(idx[0]):print('z',(-585.85+idx[0]*.5).min(),(-585.85+idx[0]*.5).max(),'x',(75.12+idx[1]*.4).min(),(75.12+idx[1]*.4).max())
for i in np.unique(idx[1]):
 k=idx[0][idx[1]==i]
 print(round(75.12+i*.4,1),min(k)*.5-585.85,max(k)*.5-585.85,len(k),np.round(a[k[0],i],1),np.round(b[k[0],i],1))
