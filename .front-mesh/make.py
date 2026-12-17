from geo import *
import pattern as p,sys,trimesh as tm
from pathlib import Path
import time
tic=time.time()
def printT(*a):print(round(time.time()-tic,1),*a,flush=True)
def hlist():
 hh=p.pattern(offset=0,phase=0,minX=80.5,maxX=142.0,zt=-527.75,zb=-574.1)
 for i in (45,):
  hh[i]=hh[i].intersection(p.box(90.85,-580,145,-525))
 for i in (67,):
  hh[i]=hh[i].intersection(p.box(80,-529.45,145,-525))
 return [np.round(np.array(h.exterior.coords[:-1]),4) for h in hh]
def parts(xs):
 cut=[]
 for sign in [1,-1]:
  for h in xs:
   poly=q.Wire.makePolygon([(sign*x,-88,z) for x,z in h],close=True)
   cut.append(q.Solid.extrudeLinear(poly,[],(0,101,0)))
 return cut
def export(x,k):
 x.exportBrep(k+'.brep')
 x.exportStl(k+'.stl',tolerance=.011,angularTolerance=.095,relative=False)
 m=tm.load(k+'.stl')
 printT('raw',k,m.is_volume,len(m.faces),m.volume,m.euler_number,m.body_count)
 m.update_faces(m.nondegenerate_faces() & m.unique_faces());m.remove_unreferenced_vertices()
 printT('clean',m.is_volume,m.volume,m.euler_number,m.body_count)
 m.export(k+'.stl')
 assert m.is_volume and m.body_count==1
def calc(which):
 global s
 if which=='black':s=q.Shape.importBrep('../.working-pi-ties/black.brep')
 hs=hlist()
 printT(which,len(hs),sum(p.Polygon(h).area for h in hs)*2)
 ts=parts(hs)
 u=s.cut(*ts)
 printT('after cut',u.isValid(),len(u.Solids()),len(u.Faces()),s.Volume(),u.Volume(),s.Volume()-u.Volume(),len(u.Shells()))
 for i in u.Solids():printT(b(i),i.Volume())
 export(u,which)
 assert u.isValid() and len(u.Solids())==1
 if which=='through':
  a=q.Assembly(name='R2 250 front mesh option')
  a.add(u.translate((-195,0,0)),name='Curved front - open honeycomb with Pi ties',color=q.Color(.196,.196,.196))
  a.export('front.step')
  v=q.importers.importStep('front.step').val()
  printT('STEP',len(v.Solids()),v.isValid(),v.Volume())
if __name__=='__main__':calc(sys.argv[1])
