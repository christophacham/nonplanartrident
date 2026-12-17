from kin import *
import pickle, json,base64,trimesh as tm
from trimesh.collision import CollisionManager as CM
def load(f):return pickle.load(open(f,'rb'))
def nearby(m,n):
 a,b=m.bounds;c,d=n.bounds;return np.linalg.norm(np.maximum(0,np.maximum(a-d,c-b)))
def box(p,size):return tm.creation.box(size).apply_translation(p)
b=load('../sense/bed')
frame={str(i)+' '+n.split('/')[-1]:m for i,n,c,q,m in load('../../../.working-dd15/hw/10.pkl')}
for k in 'CEFG':
 for n,v,f,c in load('../r7/'+k+'.pkl'):frame[k+' '+n]=tm.Trimesh(v,f,process=False)
for idx in [638,639,640,641,642,643,644,645,646,647,648]:
 n=next((x for x in frame if x.startswith(str(idx)+' ')),None)
 if n and max(frame[n].extents)>90:print(n,frame[n].bounds)
for i,tag in enumerate(['FL','FR','Rear']):
 tapeP=np.array([[-410,14,-350],[20,14,-350],[-213,416,-350]])[i];rP=tapeP+np.array([[-6,0,-9],[6,0,-9],[0,6,-9]])[i]
 tape=box(tapeP,[2,10,300]if i<2 else[10,2,300]);head=box(rP,[8,16,30]if i<2 else[16,8,30])
 sweep=box(rP-[0,0,10],[8,16,230]if i<2 else[16,8,230])
 group=CM()
 for n,v,f,c,m,k in b:
  if m=='z'and k==i:group.add_object(n,tm.Trimesh(v+base,f,process=False))
 print(tag,'reader to carriage group',group.min_distance_single(head,return_name=True),'tape to carrier',group.min_distance_single(tape,return_name=True))
 names=[(n,m)for n,m in frame.items()if nearby(tape,m)<25 or nearby(sweep,m)<25]
 for obj in (tape,sweep):
  group=CM();group.add_object('a',obj)
  dist=sorted([(round(group.min_distance_single(m),2),n) for n,m in names if nearby(obj,m)<25])
  print('body',obj.bounds.ravel(),'gaps',dist[:5])
# check alternative projection toward machine-facing support line
