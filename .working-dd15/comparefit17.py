from smoothmesh import *
import sys
for name in sys.argv[1:]:
 mesh1=tm.load(name);q=M(mesh1)
 print(name,mesh1.volume,q.status(),mesh1.is_volume)
 for i in (36,37):
  d=M(mk(i));old=M(tm.load('clean16.stl'))
  o=d^q;new=o-old
  print(i,round(o.volume(),5),round(new.volume(),5))
  for ob in sorted(new.decompose(),key=lambda g:-g.volume())[:4]:
   if ob.volume()>.00001:print('clash',round(ob.volume(),6),np.round(ob.bounding_box(),4))
