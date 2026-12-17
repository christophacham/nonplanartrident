from verify77 import *
k='B'
m,s=read(k)
for name,mx in [('CPAP',air),('Dual 4010',fan)]:
 cm=cmap(fixed|mx|module|{'socket':m['Socket']})
 for k in ['M2 x 5','Fork']:
  for d in np.arange(.25,18,.25):
   tr=tm.transformations.translation_matrix(-d*(D if k.startswith('M2') else X))
   hit,obj=cm.in_collision_single(m[k],transform=tr,return_names=True)
   if hit:print(name,k,'interference after',d,obj,flush=True);break
  else:print(name,k,'clear',flush=True)
