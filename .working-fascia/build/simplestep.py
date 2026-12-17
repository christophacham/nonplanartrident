from flushside import *
kit=c.Assembly(name='R2 250 - printed mesh and direct fan mounts')
for n,s in [('inset2B','Left skirt'),('inset3','Right skirt'),('sunk4','Rear grille'),('spacer0','Right spacer front'),('spacer1','Right spacer rear')]:
 o=c.Shape.importBrep(n+'.brep')
 assert len(o.Solids())==1 and o.isValid()
 kit.add(o,name=s,color=c.Color(.165,.17,.18))
f='Direct/Integral skirts - installed.step'
kit.export(f)
v=c.importers.importStep(f).val().Solids();print('solids',len(v))
for u in v:print(u.isValid(),bb(u),round(u.Volume(),3),flush=True)
assert len(v)==5 and all(u.isValid() for u in v)
