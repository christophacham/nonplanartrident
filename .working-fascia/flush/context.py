from inspectbase import *
a=near()
for s in [-1,1]:
 src=a[16]
 mesh(src.rotate((0,0,-510),(0,1,-510),-90).translate((s*195,0,175)),'post'+str(s))
 mesh(src.rotate((0,0,0),(0,0,1),90).translate((195*s,195,0)),str(s)+'endtop')
for s in [2,3]: mesh(c.Shape.importBrep(str(s)+'.brep'),'end'+str(s))
inside=c.Compound.makeCompound([block(-184,184,10.55,377,-510,-501),block(-184,184,11,350,-584,-582),block(-184,184,352,373,-582,-402),block(-183,-182,12,365,-582,-520),block(182,183,12,365,-582,-520)])
mesh(inside,'interior')
mesh(c.Compound.makeCompound([a[i] for i in [2,5]]),'zmount')
mesh(c.Compound.makeCompound([a[i] for i in [0,3]]),'motor')
