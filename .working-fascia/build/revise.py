from join import *
import trimesh as tr
out=Path('../../outputs/R2 250/Curved front')
def ext(s,k):
 s.exportStl(k+'.stl',tolerance=.012,angularTolerance=.09,relative=False)
 g=tr.load(k+'.stl')
 g.update_faces(g.nondegenerate_faces() & g.unique_faces());g.remove_unreferenced_vertices()
 print(k,g.is_volume,len(g.faces),g.volume,s.Volume(),flush=True)
 g.export(k+'.stl')
def frame():
 a=loadb('full')
 b=loadb('main')
 cuts=[drill(i,0,-529,-523,3.18) for i in [-147,147]]+[drill(i,0,-524,-518,1.72) for i in [-86,86,-147,147]]
 u=status('drill access',a.cut(*cuts).clean())
 v=status('drill access',b.cut(*cuts).clean())
 ext(u,'carrier')
 ext(v,'black')
 u.exportBrep('carrier.brep')
 u.translate((-195,0,0)).exportStep(str(out/'Curved front - installed.step'))
 for x in [-147,-86,86,147]:
  for z,r in [(-523,2.95),(-518,1.55)]:
   print('driver',x,r,len(u.intersect(drill(x,0,-591,z,r)).Solids()),flush=True)
if __name__=='__main__':frame()
