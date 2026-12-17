from inspectfit import *
sys.path.insert(0,str(folder.parent/'.working-dock'))
import render as R
from PIL import Image,ImageDraw,ImageFont
import vtk,pickle
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
keys=('Dock','Shoe','Fixings','Pad','Shoe screws')
ms=pickle.load(open(S.work/'scene.pkl','rb'))
for key in list(ms):
 if key[0] in keys:del ms[key]
def fresh():
 mod={}
 for j,(label,g,c) in enumerate(pose(13)):
  m=mesh(g)
  if len(m.faces)>40000:m=R.small(m,12000)
  mod[str(j),c]=R.normals(m.apply_translation(offset))
 pickle.dump(mod,open(folder/'dock.pkl','wb'))
 return mod
dock=pickle.load(open(folder/'dock.pkl','rb')) if (folder/'dock.pkl').exists() else fresh()
def loc(a=0,dy=0):
 t=np.array([0,dy,0.])
 v=home+t
 return v
def combine(lift=13,ang=0,dy=0,allview=False,alone=False):
 d={}
 p=loc(ang,dy)
 for (k,c),m in ms.items():
  if not allview and k in ['Frame','Slide','Level bed','Hose','Gantry']:continue
  if alone and k not in ['Post','Idler']:continue
  w=np.eye(4)
  if k in ('Lever','Caddy','Head','Slide','Gantry'):
   if k=='Lever':w=T(p)@S.rot(ang)
   if k=='Caddy':w=T(p+[0,10*sin(radians(ang))+1.744*(1-cos(radians(ang))),0])
   if k=='Head':w=T(p)
   if k=='Slide':w=T(p-S.origin)
   if k=='Gantry':w=T([0,p[1]-S.origin[1],0])
  if k=='Hose' and allview:
   continue
  d[k,c]=m.copy().apply_transform(w)
 if allview:
  R.A.clear();R.hose(p)
  for key,ls in R.A.items():d[key]=R.normals(tm.util.concatenate(ls))
 for (k,c),m in dock.items():
  d[k,c]=m.copy().apply_transform(mm(k,lift))
 return d
def mm(k,lift):
 k=int(k)
 if k<10:return np.eye(4)
 if k<13:return tm.transformations.rotation_matrix(radians(deg(lift)-deg(13)),[0,-1,0],offset+[shaftX,0,shaftZ])
 if k<17:return T([0,0,lift-13])
 return T([0,0,-110.009])@np.diag([1,1,(lift+5.8)/18.8,1])@T([0,0,110.009])
def see(g,where,eye,center,height,dim):
 im=R.view(g,eye,np.array(center),height,dim,2)
 im.save(folder/(where+'.png'))
 im.thumbnail((440,410));im.save(folder/(where+'S.png'))
if __name__=='__main__':
 see(combine(allview=True),'whole',[.54,-1,.37],[-195,163,-303],790,(900,1140))
 see(combine(alone=True),'close',[.60,-1,.30],[-363,6,-91],90,(920,1040))
 see(combine(0),'down',[.38,-1,.38],[-348,11,-106],88,(1180,1010))
 see(combine(0),'contact',[-.13,-1,.51],[-342,22,-118],43,(1140,830))
 see(combine(0),'side',[.77,-1,.7],[-350,16,-99],105,(1200,1060))
