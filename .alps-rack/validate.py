from contact import *
from scipy.spatial import cKDTree
def table(name,head,rows):
 with (out/(name+'.csv')).open('w') as f:
  csv.writer(f).writerows([head]+[[round(float(v),5) if isinstance(v,(np.number,float)) else v for v in row]for row in rows])
def check():
 a=actual()
 print('Retrieved tool',len(a),flush=True)
 g=stored('moving'); f=stored('frame')
 hpath=work.parent/'.alps-integration/head.pkl'
 h=pickle.load(open(hpath if hpath.exists()else src/'head.pkl','rb'))
 print('Head',len(h),'new',hpath.exists(),flush=True)
 head=bvh(combine(h)); cart=bvh(combine(a))
 dockg=[v for v in g if 'T2 ' in v[0]]
 allg=bvh(combine(g))
 workparts=bvh(combine([v for v in dockg if 'Flexible' not in v[0] and 'magnet' not in v[0].lower()]))
 rigid=bvh(combine([v for v in dockg if 'Flexible' not in v[0]]))
 wipes=bvh(combine([v for v in dockg if 'Flexible' in v[0]]))
 cage=bvh(combine([v for v in dockg if 'Magnet cradle' in v[0]]))
 nonstud=bvh(combine([v for v in a if 'stud' not in v[0].lower()]))
 vals=[]
 for j in np.arange(0,80.01,.25):
  delta=[0.,j,0.]
  vals.append([j,dist(cart,rigid,delta),dist(cart,wipes,delta),dist(nonstud,rigid,delta),dist(head,allg,delta)])
 v=np.array(vals);print('Minima in exchange',v.min(0),'where',v[v.argmin(0),0],flush=True)
 print('Wipe events',v[v[:,2]<1e-5,0],flush=True)
 table('Tool transfer',['Y from pickup mm','Cassette to rigid dock mm','Cassette to wipe fins mm','Cassette excl studs to rigid dock mm','Receiver to all docks and bar mm'],vals)
 head.setTranslation(np.zeros(3))
 fixed=bvh(combine(hardware()))
 ff=bvh(combine([v for v in f if all(i not in v[0] for i in ('Belt loop','Lower stop'))]))
 sweep=Group(g)
 for x in tips:
  sweep.cube('Conservative cassette',black,(x,-4.5,54.5),(43,53,111))
 lift=bvh(combine(sweep))
 line=[['T2',0,168,0]]
 vals=[]
 for z in range(199):
  vals.append([z,dist(lift,fixed,[0,64,z]),dist(allg,ff,[0,64,z]),dist(lift,head,[0,-104,z])])
 v=np.array(vals);print('Minima in lift',v.min(0),'where',v[v.argmin(0),0],flush=True)
 table('Rack motion',['Lift from pickup mm','Rack with tool boxes to R2 frame mm','Rack to supports excl belt and stop mm','Rack with tool boxes to empty receiver at Y168 mm'],vals)
 vals=[]
 fixed=bvh(combine(hardware()+f+shift(sweep,[0,64,198])))
 headfull=bvh(combine(h+a))
 for x in np.linspace(-125,125,11):
  for y in np.linspace(30.8,280.8,11):vals.append([x-195,y,dist(headfull,fixed,[x,y,0])])
 print('Parked rigid gap',min(vals,key=lambda v:v[-1]),flush=True)
 table('Parked motion',['Nozzle X R2 mm','Nozzle Y R2 mm','Tool and receiver to frame and raised rack with parked envelopes mm'],vals)
def cables():
 t=[]
 for active,y_active in [(True,153.251),(True,168.),(False,64.)]:
  tag=('Live' if y_active==153.251 else 'Working') if active else 'Handoff'
  ls=stored(tag.lower());ff=bvh(combine(stored('frame')))
  sup=bvh(combine(stored('moving')))
  for idx,(n,c,r,p) in enumerate(routes(active,y_active)):
   length=np.sum(np.linalg.norm(np.diff(p,axis=0),axis=1))
   path=bvh(ls[idx][2])
   t.append([tag,n,2*r,*tuple(p[0]+np.array(BASE)),*tuple(p[-1]+np.array(BASE)),length,tethers._bend(p),dist(path,ff,[0,0,0]),dist(path,sup,[0,-64,-198 if active else 0])])
 table('Route measurements',['State','Circuit','OD mm','Start X','Start Y','Start Z','End X','End Y','End Z','Draw including 10 beyond guide mm','Estimated minimum bend radius mm','Gap to frame and comb mm','Gap to bar and docks mm'],t)
 print('Route demonstrator',t[4],flush=True)
 print('Per state min route to frame',min(v[-2]for v in t),'to rack',min(v[-1] for v in t))
if __name__=='__main__':check();cables()
