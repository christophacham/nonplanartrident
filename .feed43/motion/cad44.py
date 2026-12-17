from review import *
import cadquery as cq,os,importlib.util
from pathlib import Path
from scipy.interpolate import BSpline
R2=Path(os.environ['R2']);folder=Path('corner')
sp=importlib.util.spec_from_file_location('cad43',Path('../snap/build.py'));s=importlib.util.module_from_spec(sp);sp.loader.exec_module(s)
def read(f):return cq.Shape.importBrep(str(f))
def g0(i):return read(folder/('frame%d.brep'%i))
cpap=Path('../../.working-cpap')
data=np.load(folder/'sweep0.npz')
xy=data['xy'][-3];x=data['x'][-3];cp=poles(x,xy);p=M@cp
centers,rots=clipFrames(p,cp,x)
A=O+np.r_[xy-[125.,122.451],0]
delta=A-O
bd=np.array([0.,0.,65.])
def edge(q):
 b=BSpline(np.arange(-3,n+4),q,3)
 a=q.copy();a[0]=b(0);a[1]=a[0]+b(0,1)/3.;a[-1]=b(n);a[-2]=a[-1]-b(n,1)/3.
 return s.bspline(a)
def wires():
 for k,(name,r)in enumerate([('CPAP',9.5),('Umbilical',3.),('PTFE',2.)]):
  e=edge(cp[k]);print(name,e.Length(),e.startPoint(),e.endPoint(),flush=True)
  if k==0:
   a=np.array([-142.,363.4,-184]);b=np.array([-101.040718,355.364834,-354.94867])
   ex=[e,s.line(p[0,-1],a),s.bez([a,a-83*s.Z,b+70*np.array([-.10452846,0,.9945219]),b])]
   g=s.sweep(ex,r,7.5)
  elif k==1:
   a=np.array([-157.6,363.4,-184]);b=np.array([-165.5,364.,-402])
   ex=[e,s.line(p[k,-1],a),s.bez([a,a-s.Z*75,b+s.Z*95,b]),s.line(b,b-s.Z*81)]
   g=s.sweep(ex,r)
  else:
   q0,q1=np.load('../snap/layout.npz')['outer']
   ex=[s.line(s.E,s.F),s.bez(q0),s.bez(q1),s.line(s.end,s.A),edge(cp[k][::-1]),s.line(cp_end:=p[2,0],cp_end-s.Z*15.3)]
   g=s.sweep(ex,r,1.25)
   payout=s.sweep(s.takeoff(),.875)
   payout.exportBrep(str(folder/'Payout.brep'))
  print(name,'total',sum(v.Length()for v in ex),g.isValid(),len(g.Solids()),flush=True)
  assert g.isValid() and len(g.Solids())==1
  g.exportBrep(str(folder/(name+'.brep')))
def context():
 geom=cq.Shape.importBrep('../../.working-arms/truss/install/frame.brep').Solids()
 M=pickle.load(open('../../.working-dd15/hw/10.pkl','rb'))
 def box(g):
  b=g.BoundingBox();return np.array([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax])
 bb=np.load(folder/'bb.npy')
 for i,n,c,box0,m in M:
  if i in [477,262,264,266,269,360,282] or 675<=i<=686:
   j=int(np.argmin(np.max(abs(bb-box0),axis=1)))
   print(i,j,box(geom[j]),flush=True)
   geom[j].exportBrep(str(folder/f'frame{i}.brep'))
def loc(r,t):
 return cq.Plane(origin=cq.Vector(*t),xDir=cq.Vector(*r[:,0]),normal=cq.Vector(*r[:,2])).location
def bodies():
 red='CF202B';blk='202935';dark='343E49';metal='909DA9';gold='C2954E';teal='00ADA8'
 yield 'CPAP - rib crest envelope',read(folder/'CPAP.brep'),'ECEAE2'
 yield 'SHT36 black umbilical',read(folder/'Umbilical.brep'),'1C2027'
 yield 'PTFE 4 x 2.5 mm',read(folder/'PTFE.brep'),teal
 y=read(cpap/'PDual saddle 2.brep')
 origin=np.array([-349.2742576,293.1257424,-38.809])
 y=y.translate(tuple(-origin)).rotate((0,0,0),(1,0,0),90)
 # at the leftmost point cable is -Z in world and saddle axis is +Y. +90 brings it to +Y and axis to +Z.
 for j,(center,r)in enumerate(zip(centers,rots)):
  g=y if j<4 else s.snap()
  yield ('Cable saddle ' if j<4 else 'PTFE guide ')+str(j+1 if j<4 else j-3),g.moved(loc(r,center)),red
 for k,co,move in [('Cut end - 9 mm grip boot',blk,delta),('Toolhead - red cuff band',red,delta),('Blower - flexible cuff 22 mm','EAEAE7',0*s.Z),('Blower - red cuff band',red,0*s.Z)]:
  yield k,read(cpap/('P'+k+'.brep')).translate(tuple(move)),co
 for j in [0,1,2,4,5,6,8,25,26,34,35,44,46,47,48,49,50,51,52,53,54,55,56,71]:
  a=read(cpap/('31_%d.brep'%j))
  if j==55:a=cq.Solid.makeSolid(max(a.Shells(),key=lambda b:len(b.Faces())))
  if j==1:
   plane=cq.Plane(origin=(-.02947,-26.7027,35.49598),normal=(0,1,0),xDir=(1,0,0))
   a=cq.Workplane(plane).rect(25.5,25.5).extrude(10.5).edges('|Y').fillet(2.55)
   a=a.cut(cq.Workplane(plane).circle(11.85).extrude(10.5)).cut(cq.Workplane(plane).pushPoints([(-10,-10),(10,10),(-10,10),(10,-10)]).circle(1.38).extrude(10.5)).val()
  title={55:'Bambu nozzle and heat sink',54:'Silicone sock',50:'Filament cutter lever',26:'DownDraft backplate',56:'PCB36 bracket',1:'Heat sink fan - housing envelope',4:'Extruder support'}.get(j,'Toolhead '+str(j))
  yield title,a.translate(tuple(A)),gold if j==55 else red if j in [44,46,50] else dark if j in [26,34,35,56,4] else blk if j in [0,1,54] else metal
 yield 'Nebula extruder',read('../../.working-dd15/hot18/stock55.brep').translate(tuple(A)),blk
 for j in range(5):
  yield 'Wave cover' if j==0 else 'Cover hardware',read(cpap/('32_%d.brep'%j)).translate(tuple(A)),red if j==0 else metal
 for j,a in enumerate(cq.importers.importStep(str(next((R2/'Integrated CPAP').glob('35*.step')))).val().Solids()):
  yield 'DownDraft CPAP '+str(j+1),a.translate(tuple(delta)),dark if j<4 else '156754' if j==4 else 'EAE8DC' if j<12 else blk if j>15 else metal
 for i in [261,262,263,264,265,266,267,268,269,270,271,194,195,196,197,198,199,212,179,181,182,185,187,217,292]:
  if not (folder/f'frame{i}.brep').exists():continue
  yield 'X slide' if 261<=i<=269 else 'Moving gantry '+str(i),g0(i).translate(tuple(delta if 261<=i<=269 else delta*s.Y)),red if i in (196,199,263,265) else blk if i in (194,195,197,198,212,271) else metal
 for i in [41,42,44,46,47,54,272,273,282,349,360,477,478,479,480,481,482,483,484,485,486,487,488,668,*range(675,687)]:
  if not (folder/f'frame{i}.brep').exists():continue
  a=g0(i)

  yield ('R2 frame ' if i<675 else 'Spindle and guide ')+str(i),a,metal if i in [282,360,677,678,682,683] else 'EBEDE8' if i==681 else red if i in [44,54] else blk
 for i in [12,15,16,20,22]:
  yield 'Eco and inlet '+str(i),read(cpap/f'41_{i}.brep'),red if i in [15,16,20] else blk
 for j,k in enumerate(s.keys[:5]):yield s.names[j],read('../snap/'+k+'.brep'),s.colors[j]
 yield 'Payout filament',read(folder/'Payout.brep'),red
 for j,(a,nm,t,c)in enumerate(cq.Assembly.load(str(R2/'T-frame/T frame - level.step'))):
  if j<29:
   yield ['Level spring sheet','Magnetic backing','Bed plate','Heater'][[0,2,5,9].index(j)] if j in (0,2,5,9) else 'T frame '+str(j),a.moved(t).translate(tuple(bd)),'75899C' if j==0 else 'AAB6BF' if j in [5,17,21,25] else '7D5343' if j==9 else dark
 yield 'Moving bed sleeve at 65 mm lift',read(folder/'bedlead.brep'),teal
 for j in [16,47,78]:
  for k in [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14]:
   g=read('../../.working-arms/truss/install/lift%d.brep'%(j+k))
   yield 'Level Z support '+str(j+k),g.translate(tuple(bd)),dark if k==0 else red if k in [1,2] else metal
def save():
 assembly=cq.Assembly(name='44 Rear left - level bed')
 for j,(label,g,col)in enumerate(bodies()):
  good=g.isValid() and len(g.Solids())>0
  print(j,label,len(g.Solids()),good,flush=True)
  if not good:continue
  assembly.add(g.Solids()[0] if len(g.Solids())==1 else g,name='%03d '%(j+1)+label,color=cq.Color(*[c/255 for c in bytes.fromhex(col)]))
 file=folder/'44 Rear left - level bed.step'
 assembly.export(str(file),write_pcurves=True)
 print('exported',len(assembly.toCompound().Solids()),flush=True)
 loaded=cq.importers.importStep(str(file)).val()
 print('read back',len(loaded.Solids()),loaded.isValid(),flush=True)
if __name__=='__main__':
 for op in sys.argv[1:]:globals()[op]()
