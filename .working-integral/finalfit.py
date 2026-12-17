from info import *
from examine import getParts
from contact import cmake,test
mm=cmake()
for k in sys.argv[1:]:
 s=read(home/('side'+k))
 test(s,mm,1);test(s.mirror('YZ'),mm,1)
for k in ['C10','C11']:
 g=read(home/k);test(g,mm,1);print(k,mesh(g).is_volume,flush=True)
