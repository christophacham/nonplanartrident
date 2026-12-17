from ring81 import *
import re
def inspect(name):
 y=160+(7.53675844+(22.34 if name=='Sample' else 79.6))/2
 q=np.zeros(3);f='';v=[];feature=[]
 for l in open('p81'+name+'/plate_1.gcode'):
  if l.startswith('; FEATURE: '):f=l.split(': ')[-1].strip()
  if not l.startswith(('G1 ','G2 ','G3 ','G0 ')):continue
  args={k:float(v)for k,v in re.findall(r'([XYZIJE])([-\.\d]+)',l.split(';')[0])}
  r=np.array([args.get(k,e) for k,e in zip('XYZ',q)])
  if args.get('E',0)>0 and np.linalg.norm(r-q)>0 and q[2]>7 and f!='Custom':
   a=np.linspace(q,r,max(2,int(np.linalg.norm(r-q)*18)))
   v.extend(a);feature.extend([f]*len(a))
  q=r
 p=np.array(v)
 g=np.stack([p[:,0]-170,p[:,2]-30.6-.06,y-p[:,1]],axis=1)
 x,u,d=((g-P)@np.array([X,U,D]).T).T
 feat=np.array(feature);sup=np.char.startswith(feat,'Support')
 print(name)
 for key,r in [('inside clip',(np.hypot(x,u)<1.90)&(d>1.0)&(d<2.55)),('back gap',(d>2.54)&(d<2.76)&(abs(x)<3.4)&(u>-2.3)&(u<2.2)),('around jaws',(abs(x)<3.5)&(abs(u)<3.6)&(d>1.07)&(d<2.55)),('tips',(abs(x)<3.2)&(u>.92)&(u<2)&(d>1.2)&(d<2.42))]:
  print(key,np.unique(feat[r],return_counts=True),flush=True)
for i in ['Sample','Faceplate']:inspect(i)
