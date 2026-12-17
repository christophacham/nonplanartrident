from common import *
import sys
for i in [36,37]:
 u=M(tm.load(sys.argv[1]));d=M(mk(i));q=u^d
 print(i,round(q.volume(),4))
 for e in sorted(q.decompose(),key=lambda h:-h.volume())[:12]:
  print(round(e.volume(),6),np.round(e.bounding_box(),3))
