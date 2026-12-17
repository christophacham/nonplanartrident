from scan import *
from revise42 import mesh
import cadquery as cq
import trimesh as tm
paths=[173,322,261]
g=[cq.Shape.importBrep('loom%d.brep'%i)for i in [1,10,11]]
for i,p in zip(paths,g):fixed[i]=mesh(p)
from final42 import fetch
for i,k in ((173,2),(322,11)):
 ref=fetch(k);fixed[i]=(np.array(ref.vertices),np.array(ref.faces))
print('clip stl',tm.load('Rear cable clip - four-wall lift.stl').is_volume)
for idx in [173,322,261]:
 v,f=fixed[idx]
 if idx==173:
  # isolate everything below the fixed keeper. The moving loop is unchanged.
  f=f[v[f,2].min(axis=1)<-184]
  ix,li=np.unique(f.ravel(),return_inverse=True);v,f=v[ix],li.reshape((-1,3))
 w=wrap((v,f));vals=[]
 for i,s in fixed.items():
  if i==idx or i==173 or bboxgap(bounds(s[0]),bounds(v))>12:continue
  z=wrap(s)
  vals.append((round(distance(z,w),4),i,title(i)))
 print('stationary',idx,sorted(vals)[:6],flush=True)
 print('xy',idx,bounds(v))
 for k in range(3):
  if k!=2:continue
  a=wrap(combined(groups[k]))
  results=[]
  for h in np.linspace(-110,90,801):
   setz(a,h);results.append(distance(a,w))
  print('moving',idx,np.min(results),np.argmin(results)*.25-110, 'at0',results[440], 'at15',end=' ')
  setz(a,init[k]);print(distance(a,w),flush=True)
  assert min(results)>0.25
  np.save('asbuilt'+str(idx),results)
