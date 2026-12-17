from basecheck import *
import zipfile,io
f=Path.home()/'Downloads'/'R2-20-Mellow-1mm-registration.zip'
z=zipfile.ZipFile(f);mellow={};orig={};r,o,h=reference(2)
for n in z.namelist():
 k=n.split(' - ',1)[-1][:-4]
 v=np.frombuffer(z.read(n),dtype='3f,(3,3)f,u2',offset=84)['f1'].reshape(-1,3);t=tm.Trimesh(v,np.arange(len(v)).reshape((-1,3)),process=False)
 if k.startswith('Mellow - '):mellow[k[9:]]=t
 else:orig[k]=t
 if ('413 - Three' in k or 'Mellow - Mellow' in k or 'Sleeve' in k or 'sleeve' in k or 'Mellow - MZ' in k):
  print(k,t.bounds.round(3).flatten())
print(len(mellow),len(orig))
def test():
 cm=tm.collision.CollisionManager()
 for k,t in mellow.items():cm.add_object(k,t)
 print('inside',cm.in_collision_internal(return_names=True)[1])
 for k,t in orig.items():
  ok,parts=cm.in_collision_single(t,return_names=True)
  if ok:print('cross',k,str(sorted(parts))[:130])
 alt=tm.collision.CollisionManager()
 for k,t in orig.items():
  if k.startswith('413 - '):alt.add_object(k,t)
 print('holder closest',cm.min_distance_other(alt,return_names=True))
 for k,t in mellow.items():
  if 'flex in sleeve' not in k:continue
  v=t.vertices
  print(k,'exit check',v[v[:,2]<-530.999].mean(0).round(5))
if __name__=='__main__':test()
def local(t):
 a=(t.vertices-o)@r
 return np.r_[a.min(0),a.max(0)]
for k,t in {**mellow,**orig}.items():
 if 'Ball stylus' in k or 'pring steel' in k or '413 - Three-place' in k or '221-412 rail' in k or 'Low keyed G' in k or '413 - M5 x' in k or 'Rail M3 x' in k:print('measured',k,local(t).round(4),flush=True)
