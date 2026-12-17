from basecheck import *
import zipfile,io
f=Path.home()/'Downloads'/'R2-Mellow-keyed-20-final.zip'
z=zipfile.ZipFile(f);mellow={};orig={};r,o,h=reference(2)
for n in z.namelist():
 k=n.split(' - ',1)[-1][:-4]
 t=tm.load(io.BytesIO(z.read(n)),file_type='stl')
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
