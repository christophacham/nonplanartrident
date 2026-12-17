from look79 import *
from pr77 import txt,ink,green,photo,paper
from pathlib import Path
def renderfile(img,nm,f):
 img.save(dst/(nm+'.jpg'),quality=97,subsampling=0)
 img.thumbnail((1090,990));img.save(work/(f+'.jpg'),quality=95)
def pose(m,t,off,w,W,H,q=10):
 return photo(m,off,t,w,W,H,1.27,q)[0]
def exploded():
 mm={'Cover':ms['Cover']}
 for k,m in ms.items():
  if k=='Cover':continue
  h=4.8 if 'heat' in k else 24 if 'BHCS' in k else 16 if 'Bridge' in k else 13
  mm[k]=m.copy().apply_translation(h*U)
 for k,m in module.items():mm[k]=m.copy().apply_translation(8*U)
 return mm
def section79():
 res={}
 for k,g in geo().items():
  g=g.intersect(optic(b([0,0,8.85],[30,20,12])))
  if g.Volume()>.001:res[k]=mesh(g)
 cols['Barrel']='223242'
 res['Barrel']=mesh(optic(cyl([0,0,2.85],Z,2.66,.25)))
 return res
def bare():
 m=ms.copy()
 m['Cover']=mesh(cq.Shape.importBrep('v79/_print.brep').intersect(box(-12.2,12.2,-34,-8,5,22.34)))
 return m
def fitted(trans=(0,0,0),showScrew=True):
 import access79
 m=ms|camera
 m['Bridge - 1 mm stainless']=m['Bridge - 1 mm stainless'].copy().apply_transform(access79.pose79(*trans))
 m['Compliant pad']=m['Compliant pad'].copy().apply_transform(access79.pose79(*trans))
 if not showScrew:m.pop('Left M3x6 BHCS')
 return m
if __name__=='__main__':
 im=Image.new('RGB',(1220,926),'white')
 for i,(m,t,o,wd) in enumerate([(fitted(),[0,-17,15],[30,100,12],31),(fitted(),[0,-17,15],[71,100,36],30),(fitted(),[0,-17,15],[-86,91,25],31),(fitted((-4.75,2.5,.03),False),[0,-17,15],[-15,100,7],37),(section79(),P+2.85*D,-D*80,25),(head('4010')|ms|camera,[0,-14,10],[28,87,-128],39)]):
  im.paste(pose(m,t,o,wd,395,445,2),(i%3*405,i//3*455))
 im.save('v79/idea.jpg',quality=94)
