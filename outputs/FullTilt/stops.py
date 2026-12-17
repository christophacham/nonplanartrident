from clearance import *
import pickle
# Coordinates in local Bed Motion study
mesh=pickle.load(open('../Study/rendercache','rb'))
def obj(m):return wrap(m)
def meshAt(g,i,k=0):return exportmesh(g,i,k).apply_translation([-195,-155.8,362.45])
frame=merge([meshAt('parts',i) for i in [1,2,18,19,20,21,22,23,28,29,44,45,46,58,59,60,67,68,69,70,71,72,73,74,75]]+[meshAt('parts',i,k) for i in [26,27] for k in range(2)]+[meshAt('context',i,k) for i in [2,3,4,5,6,14,15,16,17] for k in range(len(manifest['context'][i]['occurrences']))])
fixed=merge([frame,*[m for (g,c),m in mesh.items() if g==4 and c=='#374354']])
if __name__=='__main__':
 print('global obstacles',fixed.bounds)
 for k in range(3):
  grp=[m for (g,c),m in mesh.items() if g==k+1]
  print('bounds',k,[(c,np.round(m.bounds.ravel(),2)) for (g,c),m in mesh.items() if g==k+1],flush=True)
  moving=wrap(merge(grp))
  base=wrap(fixed)
  def touch(z):
   moving.setTranslation(np.array([0.,0.,z]))
   return hit(moving,base)
  print('at zero',touch(0))
  for sign in [-1,1]:
   assert not touch(0)
   for dz in range(1,155):
    if touch(sign*dz):break
   a=dz-1;b=dz
   for j in range(25):
    x=(a+b)/2
    if touch(sign*x):b=x
    else:a=x
   print('stop',k,sign*b)
   touch(sign*(b+.01));res=fcl.CollisionResult();fcl.collide(moving,base,fcl.CollisionRequest(num_max_contacts=4,enable_contact=True),res)
   print([q.pos for q in res.contacts],flush=True)
