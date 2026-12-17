from validate import *
from multiprocessing import get_context
import math,hashlib
headfile=work.parent/'.alps-integration/head.pkl'
h=pickle.load(open(headfile,'rb'))
assert sum(n.startswith('Arc outlet') and n.endswith(' I') for n,c,m in h)==2
print('Head',len(h),[n for n,c,m in h if 'Arc outlet' in n],hashlib.sha256(headfile.read_bytes()).hexdigest())
a=actual()
print('Tool',len(a),combine(a).bounds)
g=stored('moving'); f=stored('frame')
active=153.251
tip=np.array([-195.,active,Z])
svc=shift(stored('service'),-tip)
cuff=svc[2:5]
lift=Group(g)
for x in tips:lift.cube('Conservative cassette',black,(x,-4.5,54.5),(43,53,111))
hopen=Group()
for n,c,m in h:
 if n.startswith('Swing latch'):
  s=1 if n.endswith('R') else -1
  m=m.copy().apply_transform(tm.transformations.rotation_matrix(math.radians(s*11.6),[0,0,1],[s*19.35,19.7,0]))
 hopen.append((n,c,m))
def drop(v):
 n,b=min(enumerate(v),key=lambda q:q[1][-1]);print('Min',b)
def report_minima(title,rows):
 v=np.array(rows)
 print(title,'minima',v.min(0),'where',v[v.argmin(0),0],flush=True)
def pickup():
 cart=bvh(combine(a))
 dockg=[v for v in g if 'T2 ' in v[0]]
 rigid=bvh(combine([v for v in dockg if 'Flexible' not in v[0]]))
 wipes=bvh(combine([v for v in dockg if 'Flexible' in v[0]]))
 nonstud=bvh(combine([v for v in a if 'stud' not in v[0].lower()]))
 # Check closest neighbours with a fully loaded dock. The end slots only have a single adjacent tool.
 neighbour=bvh(combine(shift(a,[-60,0,0])+shift(a,[60,0,0])))
 head=bvh(combine(h+cuff))
 released=bvh(combine(hopen+cuff))
 full=bvh(combine(h+cuff+a))
 rackall=bvh(combine(g))
 vals=[]
 for j in list(np.arange(0,active-64,.25))+[active-64]:
  delta=[0.,j,0.]
  vals.append([j,dist(cart,rigid,delta),dist(cart,wipes,delta),dist(nonstud,rigid,delta),dist(head,rackall,delta),dist(released,rackall,delta),dist(full,neighbour,delta),dist(released,neighbour,delta)])
 report_minima('Drop',vals)
 table('Tool transfer',['Y from pickup mm','Cassette to rigid dock mm','Cassette to wipe fins mm','Cassette excl studs to rigid dock mm','Closed receiver and sleeve to rack mm','Released receiver and sleeve to rack mm','Loaded head to adjacent parked cartridges mm','Released receiver to adjacent cartridges mm'],vals)
def transfer():
 cart=bvh(combine(a))
 openh=bvh(combine(hopen+cuff));duct=bvh(combine([v for v in h if 'Arc outlet' in v[0]]));cab=bvh(combine([v for v in a if 'stud' not in v[0].lower()]))
 vals=[]
 for j in list(np.arange(0,active-64,.25))+[active-64]:
  delta=[0.,j,0.]
  vals.append([j,dist(openh,cart,delta),dist(duct,cab,delta)])
 report_minima('Pickup',vals)
 print('Pickup touch range',[t[0] for t in vals if t[1]<.0001][:20])
 table('Released receiver',['Y from pickup mm','Open receiver to cassette mm','Ducts to cassette without studs mm'],vals)
def raising():
 fixed=bvh(combine(hardware()))
 ff=bvh(combine([v for v in f if all(i not in v[0] for i in ('Belt loop','Lower stop'))]))
 allg=bvh(combine(g))
 tower=bvh(combine(lift))
 hr=bvh(combine(hopen+cuff))
 hf=bvh(combine(h+a+cuff))
 service=bvh(combine(svc))
 vals=[]
 for z in range(199):
  d=[0,64-active,z]
  vals.append([z,dist(tower,fixed,[0,64,z]),dist(allg,ff,[0,64,z]),dist(tower,hr,d),dist(tower,hf,d),dist(tower,service,d)])
 report_minima('Lift',vals)
 table('Rack motion',['Lift mm','Rack with tool boxes to R2 frame mm','Rack to supports excl belt and stop mm','Rack with tool boxes to open receiver Y153.251 mm','Rack with tool boxes to loaded head Y153.251 mm','Rack with tool boxes to live hose and loom Y153.251 mm'],vals)
def xy():
 vals=[]
 fixed=bvh(combine(hardware()+f+shift(lift,[0,64,198])))
 headfull=bvh(combine(h+a+cuff))
 for x in np.linspace(-125,125,11):
  for y in np.linspace(30.8,280.8,11):vals.append([x-195,y,dist(headfull,fixed,[x,y,0])])
 print('Parked rigid gap',min(vals,key=lambda v:v[-1]),flush=True)
 table('Parked motion',['Nozzle X R2 mm','Nozzle Y R2 mm','Tool receiver and cuff to frame and raised rack with parked envelopes mm'],vals)
def services():
 hm=bvh(combine(h))
 am=bvh(combine(a))
 lines=shift(stored('live'),[0,-active,0])
 hose=bvh(combine(svc))
 rows=[]
 for i,(n,c,m) in enumerate(lines):
  v=bvh(m)
  rows.append([n,dist(v,hm,[0,0,0]),dist(v,am,[0,0,0]),dist(v,hose,[0,0,0])])
 print('Live paths',min(rows,key=lambda q:q[1]),min(rows,key=lambda q:q[-1]),flush=True)
 print('Tool vs supply gap',dist(hose,am,[0,0,0]))
 print('Service vs head')
 report(svc,h)
 table('Live tool lines',['Tool line','To receiver mm','To active cassette mm including sleeve ends','To CPAP and M04 run mm'],rows)
def run(fn):return globals()[fn]()
if __name__=='__main__':
 with get_context('fork').Pool(5) as c:c.map(run,['transfer','raising','xy','pickup','services'])
