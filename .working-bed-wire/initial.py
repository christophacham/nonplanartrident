from pathlib import Path
import numpy as np,os,sys,math
import cadquery as cq
import trimesh as tm
from scipy.spatial.transform import Rotation
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
ROOT=Path(os.environ['R'])
sys.path.insert(0,str(ROOT/'Source'))
from geometry import pose,bflat
out=ROOT/'Bed wiring'
teal='20D2BC';black='282e34';charcoal='454951';gold='c69049'
def placed(a,d,lift=0):
 r,t,b=pose(a,d)
 dest=t+r@[0,85,0]+np.array([-390,0,-78.715+lift])
 origin=dest-r@np.r_[-195.,155.8,-340.]
 h=(b-bflat)[2,2]+lift
 return r,origin,h
def reference(i):
 a,d,h=[(25,90,-110),(0,0,0),(15,330,None),(20,270,90)][i]
 return placed(a,d,0 if h is None else h-placed(a,d)[2])
def moved(g,r,o):
 v=Rotation.from_matrix(r).as_rotvec(degrees=True)
 if np.linalg.norm(v)>1e-6:g=g.rotate((0,0,0),tuple(v),np.linalg.norm(v))
 return g.translate(tuple(o))
def box(a,b,r=0,axis='Z'):
 w=cq.Workplane('XY',origin=a).box(*(np.array(b)-a),centered=False)
 if r:w=w.edges('|'+axis).fillet(r)
 return w.val()
def rod(a,b,r):
 u=np.array(b)-a
 return cq.Solid.makeCylinder(r,np.linalg.norm(u),tuple(a),tuple(u))
def tube(p,r):
 v=np.array(p)
 if len(p)==2:return rod(*p,r)
 if len(p)==4:ed=cq.Edge.makeBezier([cq.Vector(*q)for q in p])
 else:ed=cq.Edge.makeSpline([cq.Vector(*q) for q in p])
 normal=ed.tangentAt(0)
 path=cq.Wire.assembleEdges([ed])
 sec=cq.Wire.makeCircle(r,ed.startPoint(),normal)
 g=cq.Solid.sweep(sec,[],path,makeSolid=True,isFrenet=False)
 assert g.isValid() and g.Volume()>0
 return g
def comp(g):
 g=g.clean()
 assert len(g.Solids())==1 and g.isValid()
 return g.Solids()[0]
def mesh(g):
 v,f=g.tessellate(.016,.12)
 return tm.Trimesh([a.toTuple() for a in v],f,process=False)
def bounds(g):
 b=g.BoundingBox()
 return np.array([[b.xmin,b.ymin,b.zmin],[b.xmax,b.ymax,b.zmax]])
def overlap(a,b):
 x,y=bounds(a);z,w=bounds(b)
 if any((y<=z+.0001)|(x>=w-.0001)):return 0.
 return sum(t.Volume()for t in a.intersect(b).Solids())
def terminal(fx,y):
 g=cq.importers.importStep('terminal.step').val().Solids()[0]
 return g.rotate((0,0,0),(0,0,1),180).translate((fx,y+4.075,-334.225))
def plateitems():
 # The gray saddle and junction cradle are envelopes, not production parts.
 wagoY=[260.65,269.1,277.55]
 for j,y in enumerate(wagoY):
  yield '221-412 '+['Neutral','Earth','Fused line'][j],terminal(-283.4,y),'c4cdd1'
  for zz in [-313.8,-308.2]:
   tab=box((-299.2,y-4.4,zz-1.92),(-287.0,y-4.08,zz+1.92),.68,'Y')
   yield 'Lever',tab,'ff8424'
 # Adhesive support reference across the strip of unheated metal.
 yield 'Junction carrier',box((-304.5,256.15,-304.44),(-282.5,282.3,-302.9),.9).fuse(box((-304.5,256.15,-318.6),(-302.26,282.3,-304.36),.65),box((-304.5,256.15,-318.6),(-282.5,282.3,-317.65),.92)),black
 yield 'Bed saddle',box((-261.8,270,-320.1),(-244.2,282,-302.9),2.3,'Y').cut(rod((-253,269,-312),(-253,283,-312),4.28)),black
 yield 'Cable ferrule',rod((-253,268,-312),(-253,282,-312),4.22),charcoal
 yield 'PE ring',rod((-157.5,275.8,-303.9),(-157.5,275.8,-302.92),3.6).cut(rod((-157.5,275.8,-305),(-157.5,275.8,-302),1.65)),gold
 yield 'PE terminal',box((-168,274.1,-306.2),(-161.06,277.5,-303.1),1.25,'X').fuse(box((-163,274.9,-303.85),(-160.5,276.7,-303.0))),gold
 harness=[
 ('Heater to fuse',1.15,[(-199.36,257.8,-304.65),(-199.36,265,-304.65),(-199.1,272.8,-305.9),(-205,272.8,-305.9)]),
 ('Fused line',1.15,[(-205,278.8,-305.9),(-202.7,278.8,-306.0),(-202.4,279.6,-308.3),(-205,280.1,-313.2),(-213,280.6,-313.6),(-233,281,-313.6),(-254,286.3,-309.9),(-269,278.8,-308.2),(-277,277.55,-308.2),(-283.4,277.55,-308.2)]),
 ('Heater neutral',1.15,[(-190.64,257.8,-304.65),(-190.7,260.4,-306.3),(-193.8,262.5,-310.5),(-201,263.7,-311.8),(-216,263.6,-310.7),(-235,261.5,-308.2),(-259,260.65,-308.2),(-283.4,260.65,-308.2)]),
 ('Earth bond',1.22,[(-168,275.8,-304.65),(-174,275,-305.8),(-182,268,-311.8),(-190,266.5,-315.4),(-213,266.2,-315.6),(-229,266.4,-315.6),(-247,265.7,-317.7),(-264,266,-317.1),(-275,269.1,-309),(-283.4,269.1,-308.2)]),
 ('Thermistor A',.6,[(-196.358,257.8,-304.65),(-197,259.0,-304.65),(-201.35,259.1,-306),(-219,258.6,-307),(-239,258.3,-309.5),(-246,260.,-311.1),(-250.3,264,-312.4),(-250.6,268,-312.8)]),
 ('Thermistor B',.6,[(-193.642,257.8,-304.65),(-194.1,260.3,-305.0),(-199.4,260.5,-307),(-218,260.1,-308.5),(-237,260,-311.3),(-245,261.5,-313.2),(-248.2,264.8,-314.),(-251.8,268,-314.2)]),
 ('N to sleeve',1.15,[(-283.4,260.65,-313.8),(-270,260.65,-313.8),(-253.,256.3,-309.8),(-253.,268,-309.8)]),
 ('PE to sleeve',1.22,[(-283.4,269.1,-313.8),(-268,269.1,-314),(-255.6,259.5,-311.7),(-255.6,268,-311.7)]),
 ('L to sleeve',1.15,[(-283.4,277.55,-313.8),(-275,277.55,-313.8),(-266,277.55,-313.8),(-262,269,-313.8),(-257,265,-313.8),(-254.5,266,-314.2),(-254.4,268,-314.2)])]
 for name,r,path in harness:
  try:g=tube(path,r)
  except Exception as e:print('failure',name,e);raise
  yield name,g,teal
def export(its,title,fn):
 ass=cq.Assembly(name=title)
 for i,(n,g,c) in enumerate(its):
  ass.add(comp(g),name=f'{i+1:02d} {n}',color=cq.Color(*(v/255 for v in bytes.fromhex(c))))
 ass.export(str(fn),write_pcurves=False)
 a=cq.importers.importStep(str(fn)).val()
 print(fn,len(a.Solids()),a.isValid(),flush=True)
def verify(its):
 bed=cq.importers.importStep(str(ROOT/'20 R2 magnetic lift.step')).val().Solids()
 for i,(n,g,c) in enumerate(its):
  print(i,n,round(g.Volume(),2),flush=True)
  for name2,h in [(str(j),item) for j,item in enumerate(bed[:16])]+[(nn,gg) for nn,gg,_ in its[:i]]:
   if not ((bounds(g)[0]<bounds(h)[1]-.001)&(bounds(g)[1]>bounds(h)[0]+.001)).all():continue
   try:v=overlap(g,h)
   except:v=-1
   if abs(v)>.005:print(' **',name2,n,v,flush=True)
if __name__=='__main__':
 its=list(plateitems())
 export(its,'24 Bed leadouts','24 Bed leadouts.step')
 verify(its)
