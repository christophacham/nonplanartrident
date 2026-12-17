from test import *
from build import C
import trimesh as tm
colors=C.copy();colors['frame']='#294864';colors['cap']='#14a196'
def clr(s):return cq.Color(*[int(colors[s][i:i+2],16)/255 for i in (1,3,5)])
def printer(g):return move(g,-195,155.8,-362.45).rotate((0,0,0),(1,0,0),90)
def posed(L,a,d,level=LEVEL):
 r,o,z,s=poses(a,d);o[2]+=level
 arr=[]
 for u,g,c in L[0]:arr.append(('Bed '+u,rotate3(g,r,o),c))
 for k in range(3):
  for u,g,c in L[k+1]:arr.append((LABELS[k]+' '+u,move(g,0,0,z[k]+level),c))
 return arr
def assembly(arr,name,cnv=False):
 A=cq.Assembly(name=name)
 for i,(n,g,c) in enumerate(arr):
  A.add(printer(g) if cnv else g,name='%03d '%(i+1)+n,color=clr(c))
 A.export(name+'.step',mode='default',write_pcurves=False)
 print(name,len(arr),flush=True)
def stl(g,name):
 path='Fit prints/'+name+'.stl'
 datum(g).exportStl(path,tolerance=.012,angularTolerance=.08,relative=False)
 m=tm.load(path)
 m.merge_vertices(digits_vertex=5);m.update_faces(m.nondegenerate_faces()&m.unique_faces());m.remove_unreferenced_vertices();m.export(path);m=tm.load(path)
 print(name,m.extents,m.is_volume,m.is_watertight,m.body_count,m.volume,g.Volume(),flush=True)
 assert m.is_volume and m.is_watertight and m.body_count==1 and abs(m.volume/g.Volume()-1)<.001
if __name__=='__main__':
 for i in range(3):
  g=one(cq.importers.importStep(f'Parts/A{i}.step').val())
  stl(g,LABELS[i]+' slide')
 stl(endcap().rotate((0,0,0),(0,1,0),90),'End cap x3')
 # Gauge long enough for both rods and a real magnet, with a flat floor.
 test=one(leaf().intersect(box(-25,TIP+1,-19,19,-14.,11)))
 step(test,'Parts/Bench gauge')
 stl(test,'Bench gauge')
 L=group()
 assembly(posed(L,15,330),'NP250 - Open magnet',True)
 assembly(posed(L,0,0),'Open magnet - level')
 assembly(posed(L,30,90),'Open magnet - 30 deg')
