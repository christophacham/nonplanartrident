from verify77 import *
dev=tm.util.concatenate(list(module.values()))
for k in 'ABC':
 m,offset=read(k)
 m.pop('Plate')
 print(k,flush=True)
 locked=cmap({name:a for name,a in m.items()if name!='Liner'})
 for p in [-D,D,X,U,-U]:
  def hit(t):return locked.in_collision_single(dev,transform=tm.transformations.translation_matrix(p*t))
  lo=0;hi=1
  if not hit(hi):print(p,'over 1mm',flush=True);continue
  for _ in range(9):
   b=.5*(lo+hi)
   if hit(b):hi=b
   else:lo=b
  print(p,'free',round(hi,3),flush=True)
 if k=='B':
  for label,g in [('CPAP',air),('4010',fan)]:
   c=cmap(fixed|g|{'seat':m['Socket']})
   for i in range(140):
    t=tm.transformations.translation_matrix(-D*i*.1)
    coll,pairs=c.in_collision_single(dev,transform=t,return_names=True)
    if coll:
     print(label,'board pullout',i*.1,pairs);break
   else:print(label,'clear board pullout',flush=True)
