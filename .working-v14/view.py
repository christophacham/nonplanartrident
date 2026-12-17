from fit import *
sys.path.insert(0,str(base.parent/".working-dock"))
import render as R
from PIL import Image,ImageDraw,ImageFont
import vtk
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
T=tm.transformations.translation_matrix
home=np.array([-319.5,30.95,-204.809])
folder=base
out=dest
frames=pickle.load(open(S.work/'scene.pkl','rb'))
for k in list(frames):
 if k[0] in ('Shoe','Shoe screws','Dock','Pad','Fixings'):del frames[k]
assembled=pickle.load(open(base/'ms.pkl','rb'))
parts=complete()
vivid='16EAC6'
def mm(k,lift):
 i=int(k)
 if 11<=i<=13:return tm.transformations.rotation_matrix(radians(deg(lift)-deg(13)),[0,-1,0],offset+[shaftX,0,shaftZ])
 if i in [14,15]:return T([0,0,lift-13])
 if i==16:return T([0,0,-110.009])@np.diag([1,1,(lift+5.8)/18.8,1])@T([0,0,110.009])
 return np.eye(4)
def normal(m):
 if len(m.faces)>48000:m=R.small(m,18800)
 return R.normals(m)
chips=[normal(m) for m in assembled]
def combine(lift=13,ang=0,dy=0,scope='local',mode='solid',shift=None):
 g={}
 p=home+[0,dy,0] if shift is None else S.origin+shift
 if scope in ['local','dock','all']:
  for (k,c),m in frames.items():
   if k in ('Hose',):continue
   if scope!='all' and k in ['Frame','Slide','Level bed','Gantry']:continue
   if scope=='dock' and k not in ('Post','Idler'):continue
   trans=None
   if k=='Lever':trans=T(p)@S.rot(ang)
   if k=='Caddy':trans=T(p+[0,10*sin(radians(ang))+1.744*(1-cos(radians(ang))),0])
   if k=='Head':trans=T(p)
   if k=='Slide':trans=T(p-S.origin)
   if k=='Gantry':trans=T([0,p[1]-S.origin[1],0])
   if trans is not None:m=m.copy().apply_transform(trans)
   g[k,c]=m
  if scope=='all':
   R.A.clear();R.hose(p)
   for key,ls in R.A.items():g[key]=R.normals(tm.util.concatenate(ls))
 if scope in ['harness','run','rail','rear','plug','frame']:
  for i,n,c,b,m in S.hw(10):
   if i not in [480,488,479,487,668,667,651,656,126,129,485]:continue
   if scope=='harness' and i not in [480,488,479]:continue
   if scope=='run' and i not in [480,488,479,487]:continue
   if scope=='plug' and i not in [480,488,485,126,129]:continue
   if scope=='rail' and i not in [480,488]:continue
   if scope=='rear' and i not in [668,667,479,487,488,651,656]:continue
   if i==668:m=mesh(box((-386.5,403,-506.5),(-3.5,406,-33.5)).cut(cyl((-354,401,-48),Y,4,8)))
   g['rail'+str(i),'34414F' if i!=668 else '3F5061']=normal(m)
 for j,(m,(n,obj,c)) in enumerate(zip(chips,parts)):
  if mode=='cut' and j in [22,23]:continue
  if mode=='explode' and j in [1,9,10]:
   g[str(j),c]=m.copy().apply_translation([17 if j==1 else 24,0,0]);continue
  if mode=='pin' and j!=15:continue
  if j in [17,18]:c=vivid
  if j==15 and mode=='pin':c='ffb523'
  if scope=='local' and j>17:continue
  if scope=='naked' and j>17:continue
  if scope=='rear' and j<18:continue
  g[str(j),c]=m.copy().apply_transform(mm(j,lift))
 return g
def see(key,g,eye,pt,h,dim=(600,600),hi=1):
 im=R.view(g,eye,np.asarray(pt),h,dim,hi)
 im.save(base/(key+'.png'));im.thumbnail((420,396));im.save(base/(key+'S.png'))
if __name__=='__main__':
 see('A',combine(scope='plug'),[.8,-1,.41],[-362,8,-86],110,(800,900))
 see('B',combine(scope='dock'),[.58,-1,.28],[-362,8,-93],90,(730,828))
 see('C',combine(scope='rail',mode='cut'),[1.2,.54,-.7],[-385,32,-52],89,(840,650))
 see('D',combine(scope='rear'),[-.5,1,.52],[-364,397,-61],106,(780,655))
 see('E',combine(scope='run',mode='cut'),[1,-.59,-.6],[-381,201,-45],219,(1000,585))
 see('F',combine(scope='naked',mode='explode'),[1.1,-1,.42],[-352,8,-90],110,(770,760))
 see('G',combine(scope='all',shift=[0,0,0]),[-1,-.51,.43],[-193,178,-310],824,(780,930))
