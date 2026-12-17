from route import *
from examine import getParts
# Sizing datum is the plane of the rear snap clip. The cut end fits 9 mm into the toolhead boot.
start('43')
p=head;d=u
def ring(r0,r1,s,h):return tube(tuple(p+s*d),d,r0,h,r1)
boot=ring(13,11.37,-15,15.22).fuse(ring(13,7.55,.22,2.78)).fuse(ring(12.24,9.6,3,9)).clean()
parts=getParts('42old')
for key,(g,col,loc) in parts.items():
 if key.startswith('Eco Turbo'):key='Mellow 15 mm - corrugated hose';g=read('ribs3');col='e7e6dc'
 elif key.startswith('Toolhead - flexible'):key='Cut end - 9 mm grip boot';g=boot
 elif key.startswith('Blower - flexible'):col='eff0ec'
 elif key.startswith('SHT36'):col='191e27'
 add(key,g,col,'43',False)
