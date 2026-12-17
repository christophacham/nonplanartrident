from geometry import *
def bbox(g):
 b=g.BoundingBox()
 return np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],4)
def step(g,name):cq.exporters.export(one(g),name+'.step')
def disk(p,r,z0,z1):return tube(*p,z0,z1,r)
def move(g,x,y,z):return g.translate((x,y,z))
def spin(g,k):return g.rotate((0,0,0),(0,0,1),TH[k])
P=np.array([[-120,-85],[120,-85],[0,120]])
def place(g,k):return move(spin(g,k),*P[k],0.)
def unplace(g,k):return move(g,*(-P[k]),0).rotate((0,0,0),(0,0,1),-TH[k])
ZB=-9.
BOTTOM=-31.
TOP=5.
TIP=47.35
import importlib.util
spec=importlib.util.spec_from_file_location('truss',HERE.parent/'Four-wall truss arms'/'Source'/'build.py')
truss=importlib.util.module_from_spec(spec)
spec.loader.exec_module(truss)
HALF=6.30
ZROD=-sqrt(7.5**2-HALF**2)
GAP=0.25
ZMAG=-6.-GAP
def bar():return box(-35.25,44.75,-5.,5.,ZMAG-3,ZMAG)
def endcap():return truss.cap()
def pin(x,y,seat,run):
 # M3 button head
 end=seat+run
 shank=tube(x,y,min(end,seat),max(end,seat),1.48)
 top=seat-np.sign(run)*1.65
 body=tube(x,y,min(top,seat),max(top,seat),2.8)
 key=cq.Workplane('XY',origin=(x,y,top)).polygon(6,2.31).extrude(np.sign(run)*1.05).val()
 return one(shank.fuse(body).cut(key))
# Global axes of VoronDesign VTr2-20260624. All z values in this section use the ball centre as zero.
CENTER=np.array([-195.,155.8,-340.])
NUT=np.array([[-358.,36.],[-32.,36.],[-195.,358.]])
SEAT=np.array([[-390.,20.],[0.,20.],[-215.0003,390.]])
NORM=np.array([[0.,1.],[0.,1.],[-1.,0.]])
MEASURED=np.array([[-357.983,35.995],[-31.994,35.999],[-194.993,357.992]])
blocks=cq.Shape.importBrep(str(HERE/'drives.brep')).Solids()
def put(g,k): return move(place(g,k),*CENTER[:2],0.)
def axes(k):
 t=NORM[k];d=t[1],-t[0]
 for sign in (-1,1):
  for z in (ZB-8,ZB+8):yield np.r_[SEAT[k]+sign*7.5*np.array(d),z],np.r_[t,0.]
def sleeve(p,axis,r,z0,z1):
 return cq.Solid.makeCylinder(r,z1-z0,tuple(p+axis*z0),tuple(axis))
def install(k):
 a=truss.arm(k==2)
 if k==1:a=one(a.mirror('XZ'))
 return put(a,k)
def ring(p,a):return sleeve(p,a,2.20,0,4).cut(sleeve(p,a,1.5,-1,6))
def group(k):
 yield 'R2 radial holder',install(k),'343840'
 for y in (-HALF,HALF):yield 'Guide rod 3 x 70',put(along(-23,47,y,ZROD,1.5),k),'bccbd6'
 yield 'Magnet 80 x 10 x 3',put(bar(),k),'7697a1'
 yield 'End cap',put(endcap(),k),'f00000'
 for y in (-10.5,10.5):
  yield 'Cap BHCS M3 x 8',put(move(pin(0,0,TIP+3,-8).rotate((0,0,0),(0,1,0),90),0,y,-8.6),k),'384555'
  yield 'Cap M3 insert pilot envelope',put(ring(np.array([TIP,y,-8.6]),np.array([-1.,0,0])),k),'c7974e'
 for x,y in NUT[k]+np.array([[8.1315,0],[-8.1315,0],[0,8.1315],[0,-8.1315]]):
  yield 'Flange BHCS M3 x 8',pin(x,y,BOTTOM-4,8),'384555'
  yield 'Flange M3 insert pilot envelope',ring(np.array([x,y,BOTTOM]),np.array([0.,0,1])),'c7974e'
 for p,a in axes(k):
  f=pin(0,0,7,-10).rotate((0,0,0),tuple(np.cross([0.,0.,1.],a)),90)
  yield 'MGN9H BHCS M3 x 10',f.translate(tuple(p)),'384555'
 for j in range(10):
  g=blocks[[0,20,10][k]+j]
  if j==9:yield 'T8 flange nut',move(g,*(NUT[k]-MEASURED[k]),BOTTOM-g.BoundingBox().zmax+10.),'d59234'
  else:yield 'R2 MGN9H',move(g,0,0,ZB+(225 if k==2 else 224.9)),'68798d' if j==0 else '283442'
def plate():
 for i,n in enumerate(['Spring steel','FL bolt','Flex magnet','Earth bolt','Thermal fuse','MIC6 bed','FR bolt','Fuse bolt','Rear bolt','Heater','FL ball','FL post','FR ball','FR post','Rear ball','Rear post']):
  yield n,move(cq.Shape.importBrep(str(HERE/f'cache/base{i}.brep')),*CENTER[:2],0),'889bae' if i==0 else 'c8d3d7' if i==5 else 'ce8134' if i>9 and i%2 else '6b4222' if i==9 else '434b51'
def config(ang,heading,lift=0):
 r,t,b=pose(ang,heading)
 dest=t+r@[0,85,0]+np.array([-390,0,261.285+lift])
 return r,dest-r@np.r_[CENTER[:2],0],(b-bflat)[:,2]+lift
def placed(L,a=0,d=0,lift=0):
 r,o,dz=config(a,d,lift)
 for n,g,c in L[0]:yield 'Plate - '+n,move(rotate3(g,r,o),0,0,CENTER[2]),c
 for k,ls in enumerate(L[1:]):
  for n,g,c in ls:yield ['FL','FR','Rear'][k]+' - '+n,move(g,0,0,CENTER[2]+dz[k]),c
def parts():return [list(plate())]+[list(group(k)) for k in range(3)]
def export(name,arr):
 a=cq.Assembly(name=Path(name).name)
 for i,(n,g,c) in enumerate(arr):a.add(g,name=f'{i+1:03d} '+n,color=cq.Color(*[int(c[k:k+2],16)/255 for k in [0,2,4]]))
 a.export(str(HERE.parent/(name+'.step')),write_pcurves=False)
def contact(g,h,tol=.005):
 a,b=bbox(g),bbox(h)
 if (a[3:]<=b[:3]+tol).any() or (b[3:]<=a[:3]+tol).any():return 0.
 return sum(v.Volume() for v in g.intersect(h).Solids())

if __name__=='__main__':
 L=parts()
 folder=HERE.parent/'Four-wall truss arms'
 export('20 R2 magnetic lift',placed(L))
 export('Four-wall truss arms/R2 truss lift - 15 degrees',placed(L,15,330))
 import shutil
 shutil.copy2(HERE.parent/'20 R2 magnetic lift.step',folder/'R2 truss lift - level.step')
