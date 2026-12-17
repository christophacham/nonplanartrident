from cartridge import *
m=mount()
for j in [4,5,6]:
 print('Ball and pocket',j,m.cad[j][-1].intersect(m.cad[-1][-1]).Volume(),flush=True)
