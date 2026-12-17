from clamp import *
import assembly as wired
import time
old=wired.comp()
print(len(old),old[0][0],bb(old[0][1]),flush=True)
assert len(old)==641 and 'hub' in old[0][0].lower()
m=pos(20,5,0)['bed']
new=[(n,wired.install(g,m),c,layer)for n,c,mo,layer,g in join()]+old[1:]
print(bb(new[0][1]),flush=True)
sg('5H Y-frame - wired 20 deg',[(n,g,c,l,-1)for n,g,c,l in new],here/'CAD')
