from parts import *
import re
import os,sys
from collections import Counter
S=load('s'); H=load('h')
def name(n):return n.split('/')[-1]
def colour(c):
 if c and isinstance(c,str):return cq.Color(*[int(c[i:i+2],16)/255 for i in [0,2,4]])
 return cq.Color(*c) if c else cq.Color(.58,.60,.62)
def fixed(i,n):
 return (n.startswith('Cover') and 'saddle' not in n.lower()) or i in (105,224,126,200,14)
housing=[(f'h{i}',name(n),g,c)for i,(n,g,c)in enumerate(H) if fixed(i,name(n))]
assert len(housing)==27
def relief(g):
 # Carry the existing lip clearance up to the open end for the higher R2 saddle.
 tool=cq.Workplane('XY',origin=(-242.6,373,-246)).box(13,10,68,centered=False).edges('|Z').fillet(1.6).val()
 g=g.cut(tool).clean()
 assert g.isValid() and len(g.Solids())==1
 return g.Solids()[0]
housing=[(k,n,relief(g) if k=='h232' else g,c)for k,n,g,c in housing]
def makeSaddle():
 # The R2 MGN screw seats are 62.35 above the V2 seats with the sheets flush.
 # Same tray, pad face, loop tangencies and tie locations as the V2.
 sys.path.insert(0,str(out/'Inside bed cable cover/Source'))
 import cover as q
 b=q.b
 web=b(-237.0003,-232.0003,373.2,389.3,-296.5,-206.85,1.75,'Z')
 g=q.one(H[246][1].fuse(web))
 cut=[]
 for z in [-213.65,-229.65]:
  cut.append(q.pin((-242,382.5,z),q.X,1.76,12))
  cut.append(cq.Workplane('YZ',origin=(-242,382.5,z)).polyline([(-1.24,1.24),(1.24,1.24),(.4,2.1),(-.4,2.1)]).close().extrude(12).val())
 cut.append(cq.Workplane('YZ',origin=(-242,381.25,-259)).slot2D(38,7,90).extrude(14).val())
 return q.one(g.cut(*cut))
def rod(a,b,r):
 d=np.array(b)-a
 return cq.Solid.makeCylinder(r,np.linalg.norm(d),tuple(a),tuple(d))
def moving():
 # Original R2 carriage bodies, drives and stock fasteners. Omit both overlapping
 # chain insert variants, insert fasteners, and the two bolts replaced by the saddle.
 for i in range(112):
  if i in (34,35,40,42,58,60,61,63,64,65,66):continue
  n,g,c=S[i];n=name(n)
  if n.startswith('z_') or n.startswith('[a]'):c='f00000' if n.startswith('[a]') else '323232'
  yield f's{i}',n,g.translate((.0003,0,3.35)),c
 for i,k in [(188,'F front 2020 x 370'),(189,'G centre 2020 x 232')]:
  g=S[i][1].translate((.0003,.1 if i==189 else 0,3.35))
  if i==189:g=g.cut(rod((-195,80,-240),(-195,95.1,-240),2.515)).Solids()[0]
  yield f's{i}',k,g,'383c42'
 for i,(x,y) in enumerate([(-371,70.8),(-355,70.8),(-35,70.8),(-19,70.8),(-195,291.9),(-195,307.9)]):
  # Stock F and G mount nuts with simplified tapped clearance
  g=cq.Shape.importBrep(f'../.working-bed-frame/r{[7323,7324,7325,7326,7322,7321][i]}.brep').translate((.0003,0,3.35))
  yield f't{i}',f'R2 support M5 nut {i+1}',g.cut(rod((x,y,-240),(x,y,-228),2.52)).Solids()[0],'979fa3'
 for i,(n,g,c)in enumerate(H):
  n=name(n)
  if fixed(i,n) or n.startswith('V2 ') or re.match(r'^\d{3} (FL|FR|Rear) -',n) or i in (246,78,108,91,155,157,158,151,166,169):continue
  from route import tube,cables
  if i in cables():
   r,v=cables()[i];g=tube(v,r)
  yield f'h{i}',n,g,c
 yield 'sad','R2 chainless saddle',makeSaddle(),'323232'
 for i,z in enumerate([-213.65,-229.65]):
  yield 'tube'+str(i),'R2 saddle spacer 12 mm',rod((-232,382.5,z),(-220,382.5,z),2.75).cut(rod((-233,382.5,z),(-219,382.5,z),1.60)).Solids()[0],'a4a8aa'
  yield 'bolt'+str(i),'R2 saddle M3 x 25',H[[155,91][i]][1].translate((0,0,62.35)),'384555'
def export(parts,title):
 a=cq.Assembly(name=title)
 counts=Counter()
 for k,n,g,c in parts:
  counts[n]+=1
  a.add(g,name=n+(' - '+str(counts[n]) if counts[n]>1 else ''),color=colour(c))
  if not g.isValid() or len(g.Solids())!=1:print('bad',k,n)
  if k=='h232':
   printable=g.rotate((0,0,0),(1,0,0),-90).rotate((0,0,0),(0,0,1),90)
   printable=printable.translate(tuple(-bb(printable)[0]))
   printable.exportStl('revised/02 Shared cable tray.stl',.01,.075,relative=False)
   g.exportStep('revised/02 Shared cable tray.step')
  if k=='sad':
   printable=g
   printable=printable.translate(tuple(-bb(printable)[0]))
   printable.exportStl("revised/R2 chainless saddle.stl",.01,.075,relative=False)
   g.exportStep('revised/R2 chainless saddle.step')
 a.export('revised/'+title+'.step',write_pcurves=False)
 print(title,len(parts))
if __name__=='__main__':
 export(housing,'20F Shared cable housing')
 m=list(moving());print(len(m))
 export(m,'20A Stock R2 bed')
