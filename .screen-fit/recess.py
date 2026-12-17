import sys, math, cadquery as q, numpy as np, trimesh as tm
from pathlib import Path
src=Path('../.front-mesh')
def seat(o):return o.rotate((0,0,0),(1,0,0),35).translate((0,-4.441,-521))
def back(o):return o.translate((0,4.441,521)).rotate((0,0,0),(1,0,0),-35)
def box(x,X,y,Y,w,W):return q.Solid.makeBox(X-x,Y-y,W-w,(x,y,w))
def metrics(n,o):
 print(n,o.isValid(),len(o.Solids()),len(o.Shells()),o.Volume(),flush=True)
def pocket(gap=.6,w=-.95,top=2):
 a=box(-71.7-gap,71.7+gap,-91.46-gap,gap,w,top)
 return a.fillet(5+gap,[e for e in a.Edges() if abs(e.tangentAt().z)>.99])
def add():
 a=[box(-75.5,75.5,-1.05,.65,-14.45,-.82)]
 for i in [-1,1]:
  x,X=sorted([i*66.3,i*72.65])
  a+=[box(min(66.3*i,74*i),max(66.3*i,74*i),-5.5,.65,-1.5,.45),box(x,X,-92.25,-85.95,-1.5,.45)]
 return a
def change(s,gap=.6):
 metrics('original',s)
 o=s.fuse(*[seat(k) for k in add()]).clean()
 metrics('rim',o)
 v=o.cut(seat(pocket(gap))).clean()
 metrics('relieved',v)
 print('volume delta',v.Volume()-s.Volume(),flush=True)
 return v
def build(name,gap=.6):
 s=q.Shape.importBrep(str(src/(name+'.brep')))
 v=change(s,gap)
 v.exportBrep(name+'.brep')
 v.exportStl(name+'.stl',tolerance=.011,angularTolerance=.095,relative=False)
 m=tm.load(name+'.stl')
 m.update_faces(m.nondegenerate_faces()&m.unique_faces());m.remove_unreferenced_vertices()
 print('mesh',m.is_volume,m.euler_number,m.body_count,m.volume,flush=True)
 m.export(name+'.stl')
 assert m.is_volume and m.body_count==1 and v.isValid() and len(v.Solids())==1
 if name=='through':
  a=q.Assembly(name='R2 250 front mesh and 5 inch screen')
  a.add(v.translate((-195,0,0)),name='R2 curved front - Touch Display 2',color=q.Color(.196,.196,.196))
  a.export('front.step')
  v2=q.importers.importStep('front.step').val()
  metrics('STEP',v2)
if __name__=='__main__':build(sys.argv[1])
