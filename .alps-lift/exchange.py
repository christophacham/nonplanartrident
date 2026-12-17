from prototype import *
def put(assy,title,d,loc=(0,0,0)):
 x=cq.Assembly(name=title)
 for i,(n,c,g) in enumerate(d.cad):
  assert g.isValid(),n
  x.add(g,name=f'{i+1:03d} '+n,color=cq.Color(*[j/255 for j in bytes.fromhex(c)]))
 assy.add(x,loc=cq.Location(cq.Vector(*loc)))
def export(a,title):
 path=out/(title+'.step')
 a.export(str(path))
 v=cq.importers.importStep(str(path)).val()
 print(path.name,len(v.Solids()),path.stat().st_size,'reopened valid',v.isValid(),flush=True)
b=parts();adapter=b['Mount']
a=cq.Assembly(name='ALPS adapter')
hw=Group();hw.cad=[s for s in adapter.cad if s[0] in ['ALPS mounting plate','Guide above flexure','Spine']]
put(a,'Adapter spine and filament guide',hw)
export(a,'01 - ALPS adapter study')
def attach(assy,pos,idx):
 x=cq.Assembly(name='HeatCore ALPS '+idx)
 for n,q in b.items():
  if q.cad:put(x,n,q)
 assy.add(x,loc=cq.Location(cq.Vector(*pos)))
h=newhead()
model=cq.Assembly(name='Seated at tip origin')
attach(model,[0,0,0],'T0')
put(model,'Shared drive and CPAP',h)
export(model,'02 - Seated head concept')
lift=cq.Assembly(name='R2 250 - front lift - handoff in bay 3')
put(lift,'Frame and comb',frame('Lift'),[-195,0,Z]);put(lift,'Translating rack',moving('Lift'),[-195,Y,Z])
put(lift,'Carriage',h,[-195,Y,Z])
for i,x in enumerate(tips):attach(lift,[x-195,Y,Z],f'T{i}')
export(lift,'03 - Five tools at exchange')
