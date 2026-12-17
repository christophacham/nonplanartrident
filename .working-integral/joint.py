from info import *
from examine import getParts
a=read(home/'crown')
d0=read(home/'C10');d1=read(home/'C11')
print('Bridge split delta',d0.Volume()+d1.Volume()-a.Volume(),flush=True)
for k in sys.argv[1:]:
 s=read(home/('side'+k));print(k,s.Volume(),len(s.Solids()),s.isValid())
 from contact import test,cmake
 cm=cmake()
 for m in (s,s.mirror('YZ')):test(m,cm,1)
