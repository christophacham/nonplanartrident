"""Build a separate, ideal sealed fluid volume from the branch and fork references."""
from pathlib import Path
import cadquery as cq,sys
base=Path(__file__).resolve().parent
root=base.parent.parent
k=sys.argv[1]
from deliver import folders
out=root/'outputs/R2 250/ALPS cooling'/folders[k]
def read(s):return cq.Shape.importBrep(str(s))
fork=read(root/'.alps-integration/fork-air.brep')
fork=fork.intersect(cq.Solid.makeBox(100,100,65,(-50,-50,84))).clean()
r=read(base/(k+'-air.brep'))
l=r.mirror('YZ')
w=fork.fuse(l,r,tol=1e-6).clean()
print('Full volume',k,w.Volume(),'sum',fork.Volume()+r.Volume()+l.Volume(),len(w.Solids()),len(w.Shells()),w.isValid(),flush=True)
assert w.isValid() and len(w.Solids())==1
w.exportBrep(str(base/(k+'-full-air.brep')))
for n,v in [('R2',(-195,153.251,-215.45)),('Tip',(0,0,0))]:
 path=out/('Complete air path - '+n+' coordinates.step')
 cq.exporters.export(w.translate(v),str(path))
 g=cq.importers.importStep(str(path)).val()
 print(path.name,g.isValid(),len(g.Solids()),g.Volume(),flush=True)
 assert g.isValid() and len(g.Solids())==1
