from check import *
import csv
import tethers
from multiprocessing import get_context
def savecsv(name,head,rows):
 with open(out/(name+'.csv'),'w') as f:
  w=csv.writer(f);w.writerow(head)
  for row in rows:w.writerow([round(float(i),6) if isinstance(i,(float,np.float64))else i for i in row])
def checkshot():
 a=get('alps');h=get('head')
 core=a[:20];aux=a[20:]
 def pair(q,r):
  o=bvh(combine(q));p=bvh(combine(r))
  return lambda d:dist(o,p,d)
 tests=[pair(core,h[:2]),pair(aux,h[:2]),pair(a,h[2:]),pair(a,dock().filtered(lambda n:'Compliant' not in n)),pair(a,dock().filtered(lambda n:'Compliant' in n))]
 lines=[]
 for u in np.arange(0,60.01,.25):
  s=[t([0,-u if i<3 else u,0]) for i,t in enumerate(tests)]
  lines.append([u,*s])
 savecsv('Insertion', ['Travel from seat mm','HC4 to CPAP sides mm','Carrier and wiring to CPAP sides mm','Cartridge to receiver except ducts mm','Cartridge to rigid dock mm','Cartridge to flexible wipe fins mm'],lines)
 v=np.array(lines)
 print('Travel min',v[:,1:].min(0),v[v[:,1:].argmin(0),0],flush=True)
 for j in [0,1,2,3,4]:
  hits=v[v[:,j+1]<=1.e-5,0];print(j,'contacts',([hits[0],hits[-1]] if len(hits) else 0))
def slopes():
 a=get('alps');h=get('head')
 g=a+h
 res=[]
 for label,arr in [('Core',a[:20]),('Cartridge',a),('Shared receiver',h),('Assembly',g)]:
  v=combine(arr).vertices
  r=np.hypot(v[:,0],v[:,1]);z=v[:,2]
  theta=np.where((r>.7501)&(z>.003),np.degrees(np.arctan2(z,r-.75)),90)
  result=[label,theta.min(),*v[theta.argmin()],*[np.degrees(np.arctan2(z+gap,r)).min() for gap in [.15,.2,.25,.30]],max(r*np.tan(np.deg2rad(20))-z)]
  res.append(result)
  print('ANGLES',result,flush=True)
 savecsv('Slope by gap',['Model','Contact at 0.75 mm rim deg','X mm','Y mm','Z mm','Plane gap 0.15 deg','Plane gap 0.20 deg','Plane gap 0.25 deg','Plane gap 0.30 deg','Required gap for 20 deg mm, no margin'],res)
def fixed():
 scene=pickle.load(open(root/'.working-dock/scene.pkl','rb'))
 return [(tag+str(j),c,m.copy().apply_translation([195,0,-Z])) for j,((tag,c),m) in enumerate(scene.items()) if tag in ['Frame','Idler','Post']]
def travel():
 v=Group();v.attach(get('lift'),[0,Y,198])
 for x in tips:
  v.cube('conservative parked box',black,(x,Y-4.5,198+54),(42,51,110))
 f=bvh(combine(fixed()+get('supports')+v));h=Group(get('head')+get('alps')[20:]);h.cube('hotend box',black,(0,0,32.5),(24,24,65))
 t=bvh(combine(h))
 rows=[]
 for x in np.linspace(-125,125,11):
  for y in np.linspace(30.8,280.8,11):
   d=dist(t,f,[x,y,0]);rows.append([x-195,y,d])
 print('XY min',min(rows,key=lambda r:r[-1]),flush=True)
 savecsv('Parked lift',['Nozzle X in R2 CAD mm','Nozzle Y in R2 CAD mm','Static rigid gap mm'],rows)
def lift():
 r=Group(get('lift'))
 for x in tips:r.cube('cart box',black,(x,-4.5,54),(42,51,110))
 c=bvh(combine(r));f=bvh(combine(fixed()))
 head=Group(get('head'));head.cube('cart box',black,(0,-4.5,54),(42,51,110))
 u=bvh(combine(head))
 rows=[]
 for z in np.linspace(0,198,100):
  rows.append([z,dist(c,f,[0,Y,z]),dist(c,u,[0,-105,z])])
 print('Lift',np.array(rows).min(0),flush=True)
 savecsv('Bar lift',['Lift mm','Frame only gap mm','Paused head at Y169 gap mm'],rows)
def which(n):return globals()[n]()
if __name__=='__main__':
 with get_context('fork').Pool(4) as p: p.map(which,['slopes','travel','lift','checkshot'])
