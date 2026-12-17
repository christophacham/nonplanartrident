from flushside import *
from pathlib import Path
q=c.Shape.importBrep('inset2.brep')
old=x=-380
cs=[(y,z) for y in [132.499992765,182.499992765,207.499992765,257.499992765] for z in [-526.9218,-576.9218]]
def tool(h,r):return [c.Solid.makeCylinder(r,2.4-h,(x-h,y,z),(-1,0,0)) for y,z in cs]
b=q.fuse(*tool(1.38,3.56)).cut(*tool(.99,2.0))
print(len(b.Solids()),b.isValid(),b.Volume(),flush=True)
export(b,'inset2B')
