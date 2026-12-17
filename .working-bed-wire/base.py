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
def bends(p,wire):
 v=np.asarray(p,dtype=float);last=v[0];edge=[]
 for i in range(1,len(v)-1):
  a,b=v[i]-v[i-1],v[i+1]-v[i]
  la,lb=np.linalg.norm(a),np.linalg.norm(b)
  a/=la;b/=lb
  if np.linalg.norm(a-b)<1e-6:continue
  t=math.acos(float(np.clip(a@b,-1,1)))/2
  length=min(.465*min(la,lb),24*math.tan(t))
  rad=length/math.tan(t)
  assert rad>wire+.05,(i,v[i],rad,wire)
  p0=v[i]-length*a;p2=v[i]+length*b
  p1=v[i]+(b-a)*(rad*(1/math.cos(t)-1)/np.linalg.norm(b-a))
  if np.linalg.norm(p0-last)>1e-5:edge.append(cq.Edge.makeLine(tuple(last),tuple(p0)))
  edge.append(cq.Edge.makeThreePointArc(cq.Vector(*p0),cq.Vector(*p1),cq.Vector(*p2)))
  last=p2
 edge.append(cq.Edge.makeLine(tuple(last),tuple(v[-1])))
 return edge
def tube(p,r):
 ed=bends(p,r)
 sec=cq.Wire.makeCircle(r,ed[0].startPoint(),ed[0].tangentAt(0))
 path=cq.Wire.assembleEdges(ed)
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
   tab=box((-299.2,y-4.3,zz-1.92),(-287.0,y-4.075,zz+1.92),.68,'Y')
   yield 'Lever',tab,'ff8424'
 # Adhesive support reference across the strip of unheated metal.
 yield 'Junction carrier',box((-304.5,256.15,-304.44),(-282.5,282.3,-302.9),.9).fuse(box((-304.5,256.15,-318.6),(-302.26,282.3,-304.36),.65),box((-304.5,256.15,-318.6),(-282.5,282.3,-317.65),.92)),black
 yield 'Bed saddle',box((-261.8,268,-320.1),(-244.2,282,-302.9),2.3,'Y').cut(rod((-253,266,-312),(-253,283,-312),4.28)),black
 yield 'Cable ferrule',rod((-253,268,-312),(-253,282,-312),4.22),charcoal
 ring=rod((-157.5,275.8,-303.9),(-157.5,275.8,-302.92),3.6).cut(rod((-157.5,275.8,-305),(-157.5,275.8,-302),1.65))
 yield 'PE ring terminal',ring.fuse(box((-168,274.1,-306.2),(-162.2,277.5,-303.1),1.25,'X').fuse(box((-163,274.9,-303.85),(-160.65,276.7,-303.0)))),gold
 harness=[
 ('Heater to fuse',1.15,[(-199.36,257.8,-304.65),(-199.36,268.6,-304.65),(-201.15,272.8,-305.9),(-205,272.8,-305.9)]),
 ('Fused line',1.15,[(-205,278.8,-305.9),(-201.7,278.8,-305.9),(-201.7,279.8,-313.8),(-213,280.8,-313.8),(-233,282,-314.45),(-246,281,-322.9),(-264,279,-322.9),(-271.5,282.3,-319.9),(-275,282.3,-308.2),(-279.45,277.55,-308.2),(-283.4,277.55,-308.2)]),
 ('Heater neutral',1.15,[(-190.64,257.8,-304.65),(-190.64,261,-304.65),(-191.5,264.5,-311.8),(-214,264.5,-311.8),(-238,261.5,-308.2),(-259,260.65,-308.2),(-283.4,260.65,-308.2)]),
 ('Earth bond',1.22,[(-168,275.8,-304.65),(-174,275.8,-304.65),(-183,268,-315.7),(-208,266.8,-315.7),(-228,266.8,-315.7),(-247,265.2,-317.7),(-268,264.8,-319.6),(-271.2,264.9,-317.9),(-273.7,265.2,-309.1),(-278.1,269.1,-308.2),(-283.4,269.1,-308.2)]),
 ('Thermistor A',.6,[(-196.358,257.8,-304.65),(-196.358,259.3,-304.65),(-197,259.3,-306.9),(-218,258.7,-307),(-237,258.1,-309.5),(-247.1,259.,-311.4),(-250.6,264,-312.2),(-250.6,268,-312.2)]),
 ('Thermistor B',.6,[(-193.642,257.8,-304.65),(-193.642,260.9,-304.65),(-194.5,260.9,-307.6),(-218,260.2,-308.5),(-237,260,-311.3),(-245,261.4,-313.2),(-251.8,265,-314.2),(-251.8,268,-314.2)]),
 ('N to sleeve',1.15,[(-283.4,260.65,-313.8),(-272,260.65,-313.8),(-260,257,-309.8),(-253.,258.2,-311.15),(-253.,268,-311.15)]),
 ('PE to sleeve',1.22,[(-283.4,269.1,-313.8),(-269.3,269.1,-313.8),(-264,263.,-312.35),(-255.6,263.,-311.7),(-255.6,268,-311.7)]),
 ('L to sleeve',1.15,[(-283.4,277.55,-313.8),(-273,277.55,-313.8),(-265,265.1,-316.6),(-254.4,265.1,-314.2),(-254.4,268,-314.2)])]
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
