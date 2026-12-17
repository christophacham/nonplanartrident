from readwave import *
p=Path('new/Source/cover.py')
s=Path('original/Source/cover.py').read_text()
# Preserve the duct's manufactured B-splines and tangent radii in a reference coordinate system.
profiles=[w.translate((358.6,-181,260.75)).rotate((0,0,0),(0,0,1),-90) for w in waves]
cq.Compound.makeCompound(profiles).exportBrep('new/Source/NonplanarSlicer wave.brep')
s=s.replace('including the three shallow recessed stripes.', 'including the four shallow wave recesses.').replace(' for i in [-1,0,1]:tools.append(slot(-277.8+8*i,-207,14.0,2.6,65,yf-1,yf+.6))',''' # Four closed outlines taken from the side fan. Keep the original logo centre.
 curves=cq.Shape.importBrep(str(D/'Source'/'NonplanarSlicer wave.brep')).Wires()
 assert len(curves)==4
 for wire in curves:
  edge=wire.scale(19/30).translate((-277.8,yf+.6,-207))
  tools.append(cq.Solid.extrudeLinear(edge,[],(0,-1.6,0)))''')
p.write_text(s)
from sys import path
path.insert(0,'new/Source')
import cover
g=cover.cover()
def read(f):return cq.importers.importStep(str(f)).val().Solids()
def save(s,f):
 s.export(str(f),write_pcurves=False)
 q=read(f)
 assert all(b.isValid() for b in q) and len(q)==len(s.children)
 print(f,len(q),q[0].Volume(),flush=True)
for f in ['Source/22 Inside bed cable cover.step','Inside cover - saved 15 degrees.step','Inside cover - level.step']:
 old=cq.Assembly.load(str(Path('original')/f))
 new=cq.Assembly(name=old.name)
 for i,sub in enumerate(old.children):
  new.add(sub if i!=0 else g,name=sub.name,color=sub.color)
 save(new,Path('new')/f)
 o=read(Path('original')/f);n=read(Path('new')/f)
 print('volume diff',max(abs(a.Volume()-b.Volume()) for a,b in zip(o[1:],n[1:])))
 assert max(abs(a.Volume()-b.Volume()) for a,b in zip(o[1:],n[1:]))<.001
 assert max((a.Center()-b.Center()).Length for a,b in zip(o[1:],n[1:]))<.0001
cq.exporters.export(g,'new/CAD/01 Full length cover.step')
p=cover.printpose(g,0)
p.exportStl('new/Print STLs/01 Full length cover.stl',.006,.07,relative=False)
from trimesh import load
a=load('new/Print STLs/01 Full length cover.stl')
print(a.extents,a.is_volume,a.body_count,a.volume)
assert a.is_volume and a.body_count==1
for f in g.Faces():
 if abs(f.Center().y-355.2)<.0001: print('recess',bounds(f), f.Area())
print('LID OK')
