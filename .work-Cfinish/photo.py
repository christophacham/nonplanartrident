from prod import *
from env import S,tf,T
import sys,pickle
sys.path.insert(0,str(folder.parent/'.working-dock'))
import render as R
from PIL import Image,ImageFont,ImageDraw
import vtk
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
out=project
home=np.array([-319.5,30.95,-204.809])
refs=pickle.load(open(S.work/'scene.pkl','rb'))
for key in list(refs):
 if key[0] in ('Dock','Shoe','Fixings','Pad','Shoe screws','Hose'):del refs[key]
def mm(key,h):
 i=int(key)
 if i<16:return np.eye(4)
 if i<=19:return tf.rotation_matrix(radians(rockerAngle(h)-rockerAngle(13)),[0,-1,0],offset+[px,0,pz])
 if i<24:return tf.rotation_matrix(radians(driverAngle(h)-driverAngle(13)),[0,-1,0],offset+[shaftX,0,107])
 return np.eye(4)
assy=poseC(13)
parts={(str(i),col):R.normals(mesh(g).apply_translation(offset)) for i,(n,g,col)in enumerate(assy)}
parts.update({(n,c):R.normals(mesh(g)) for n,g,c in harness()})
def combine(h=13,angle=0,dy=0,mode='action'):
 g={}
 p=(S.origin if mode=='all' else home)+[0,dy,0]
 for (tag,col),m in refs.items():
  if mode=='solo':continue
  if mode=='mounted' and tag not in ('Idler','Post'):continue
  if mode!='all' and tag in ('Slide','Frame','Gantry','Level bed'):continue
  tr=np.eye(4)
  if tag=='Head':tr=T(p)
  elif tag=='Lever':tr=T(p)@S.rot(angle)
  elif tag=='Caddy':tr=T(p+[0,10*sin(radians(angle))+1.744*(1-cos(radians(angle))),0])
  elif tag=='Slide':tr=T(p-S.origin)
  elif tag=='Gantry':tr=T([0,p[1]-S.origin[1],0])
  g[tag,col]=m.copy().apply_transform(tr)
 if mode=='all':
  R.A.clear();R.hose(p)
  for key,ls in R.A.items():g[key]=R.normals(tm.util.concatenate(ls))
 for (tag,c),m in parts.items():
  if tag.isdigit():g[tag,c]=m.copy().apply_transform(mm(tag,h))
  elif mode!='solo':g[tag,c]=m
 return g
def see(k,g,eye,center,height,dim):
 im=R.view(g,eye,np.array(center),height,dim,2)
 im.save(folder/(k+'.png'));im.thumbnail((408,384));im.save(folder/(k+'S.png'))
def export(g):
 model=tm.Scene()
 for (tag,c),m in g.items():
  n=assy[int(tag)][0] if tag.isdigit() else tag+' '+c
  obj=m.copy().apply_transform(tf.rotation_matrix(-pi/2,X)@np.diag([.001,.001,.001,1])@T([195,-195,300]))
  obj.visual=tm.visual.TextureVisuals(material=tm.visual.material.PBRMaterial(name=c,baseColorFactor=list(bytes.fromhex(c))+[255],metallicFactor=.2 if c in [brass,steel] else .06,roughnessFactor=.55,doubleSided=True))
  model.add_geometry(obj,node_name=n,geom_name=n)
 f=out/'Trident with C.glb';model.export(f)
 print('glb groups',len(tm.load_scene(f).geometry),flush=True)
if __name__=='__main__':
 see('up',combine(mode='mounted'),[.51,1,.25],[-361,9,-99],86,(866,986))
 see('down',combine(0,mode='mounted'),[.51,1,.25],[-361,9,-99],86,(866,986))
 see('flat',combine(0,mode='mounted'),[.11,1,.12],[-361,12,-103],88,(920,970))
 see('actual',combine(0,19,10.32718),[1,-.6,.19],[-350,24,-111],79,(962,947))
 see('actual2',combine(0,19,10.32718),[.48,-1,.34],[-351,25,-105],98,(1050,968))
 g=combine(mode='all')
 see('printer',g,[.5,-1,.47],[-195,157,-304],805,(902,1154))
 export(g)
