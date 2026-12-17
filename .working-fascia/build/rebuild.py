from revise import *
a=c.importers.importStep(str(out/'R2 curved front - five parts.step')).vals()
kit=c.Assembly(name='R2 curved front')
for u in a:
 v=u.Solids()[0]
 if bb(v)[1]-bb(v)[0]>200:
  v=loadb('carrier').translate((-195,0,0));name='Front - display and USB guide'
 else:
  name=('Left' if v.Center().x<-195 else 'Right')+(' pad' if v.Center().z<-586 else ' front corner')
 kit.add(v,name=name,color=c.Color(*([.91,.008,.008] if 'pad' in name else [.14,.14,.14])))
kit.export('checked.step')
s=c.importers.importStep('checked.step').vals()
print('rebuilt',len(s))
for o in s:
 for u in o.Solids():print(u.isValid(),bb(u),round(u.Volume(),3))
