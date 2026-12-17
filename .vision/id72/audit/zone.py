from kin import *
import pickle,json,trimesh as tm
from trimesh.collision import CollisionManager as CM
def load(f):return pickle.load(open(f,'rb'))
still=load('still');b=load('../sense/bed');J=CM();U=CM()
for i,n in enumerate(still):
 m=still[n]
 if m.bounds[0,2]<-190:J.add_object(n,m)
for j,(n,v,f,c,g,k)in enumerate(b):
 if g=='z':
  U.add_object(n,tm.Trimesh(v+base,f,process=False))
def box(p,sz):return tm.creation.box(sz).apply_translation(p)
def test(x,y,D,offset=-359,verbose=True):
 # box of scale tape and readhead, gap 1
 n=np.array(D);s=np.abs(n)
 t=box([x,y,-350],[*(10-8*s),300]);r=box([*(np.r_[x,y]+n*6),offset],[*(16-8*s),30])
 sr=box([*(np.r_[x,y]+n*6),offset-10],[*(16-8*s),230])
 if verbose:print((x,y,D),'Tape to still/moving, swept head to still, head to moving',[(round(d,2),q[:21])for d,q in [J.min_distance_single(t,return_name=True),U.min_distance_single(t,return_name=True),J.min_distance_single(sr,return_name=True),U.min_distance_single(r,return_name=True)]],flush=True)
 return t,r,sr
if __name__=='__main__':
 for x,y,n in [(-410,14,[-1,0]),(20,14,[1,0]),(-213,416,[0,1]),(-401,0,[-1,0]),(11,0,[1,0]),(-183.99,390,[1,0]),(-195,379,[0,-1]),(-175,390,[1,0]),(-166,381,[0,-1]),(-168,387,[0,-1]),(-171,386,[0,-1]),(-164,388,[0,-1]),(-177,390,[1,0]),(-401,3,[-1,0]),(11,3,[1,0])]:
  test(x,y,n)
