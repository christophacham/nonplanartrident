from clean import *
kit=q.Assembly(name='R2 250 - printed mesh and direct fan mounts')
for n,s in [('inset2B','Left skirt'),('inset3','Right skirt'),('new','Rear grille'),('spacer0','Right spacer front'),('spacer1','Right spacer rear')]:
 o=read(n) if n!='new' else q.Shape.importBrep('new.brep')
 assert len(o.Solids())==1 and o.isValid()
 kit.add(o,name=s,color=q.Color(.165,.17,.18))
f='Direct/Integral skirts - installed.step'
kit.export(f)
v=q.importers.importStep(f).val().Solids();print('solids',len(v))
for u in v:print(u.isValid(),bounds(u),round(u.Volume(),3),flush=True)
assert len(v)==5 and all(u.isValid() for u in v)
