from pathlib import Path
import sys
source=Path('../../../.working-cpap').resolve()
sys.path.insert(0,str(source))
from route import paths,sweep,bez,line,b,along
import cadquery as cq,numpy as np
def shape(name):return cq.Shape.importBrep(str(source/('P'+name+'.brep')))
def bbox(s):
 a=s.BoundingBox()
 return np.round([a.xmin,a.ymin,a.zmin,a.xmax,a.ymax,a.zmax],4)
def mesh(g):
 v,f=g.tessellate(.012,.10)
 return np.array([p.toTuple() for p in v]),np.array(f,dtype='i')
meta=[ln.strip().split('|') for ln in (source/'parts43.txt').read_text().splitlines()]
def components():
 return [shape(name) for name,col,flag in meta]
def update(x):
 c=paths()[1]
 e=np.array(c[-2].startPoint().toTuple())
 t=b(x,364,-402)
 tail=[bez([e,e-b(0,0,75),t+b(0,0,95),t]),line(t,(x,364,-483))]
 result=sweep(c[:-2]+tail,3)
 return result,along(c[:-2]+tail,1),along(c,1)
def revised(x):
 shapes=components()
 cable,new,old=update(x)
 shapes[1]=cable
 for i in (10,11):shapes[i]=shapes[i].translate((x+174,0,0))
 return shapes
def export(x):
 shapes=revised(x)
 file='42 CPAP - hose and umbilical'
 a=cq.Assembly(name=file)
 for j,(g,(n,col,f)) in enumerate(zip(shapes,meta)):
  assert g.isValid() and len(g.Solids())==1
  a.add(g.Solids()[0],name='%02d '%(j+1)+n,color=cq.Color(*(p/255 for p in bytes.fromhex(col))))
 a.export(file+'.step',write_pcurves=True)
 compare=cq.importers.importStep(file+'.step').val().Solids()
 assert len(compare)==len(shapes)
 for j,(s,w) in enumerate(zip(compare,shapes)):
  assert s.isValid() and abs(s.Volume()-w.Volume())<.12 and np.max(abs(bbox(s)-bbox(w)))<.03,(j,s.Volume()-w.Volume(),s.isValid())
 print('12 shapes checked',file,x)
if __name__=='__main__':
 print('nominal path length',update(-174)[1:])
 print('new',update(-165.5)[1:])
 for j,g in enumerate(components()): print(j,meta[j][0],bbox(g),round(g.Volume(),3))
 print('match',bbox(update(-174)[0]),update(-174)[0].Volume())
