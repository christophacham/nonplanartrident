from validate import *
out=Path('22 Inside bed cable cover.step')
a=cq.Assembly(name='22 Inside bed cable cover')
def add(g,n,col):
 a.add(one(g),name=n,color=cq.Color(*[int(col[i:i+2],16)/255 for i in (0,2,4)]))
for i,(name,g) in enumerate(kit()):
 add(g,'Cover '+name,'323232')
def bh(p,d,r,length,h,head,key):
 d=np.array(d);p=np.array(p)
 g=pin(tuple(p),tuple(d),r,length).fuse(pin(tuple(p),tuple(-d),head,h))
 ed=[e for e in g.Edges() if abs((np.array(e.Center().toTuple())-p)@d + h)<1e-4 and e.Length()>10]
 if ed:g=g.fillet(h*.60,ed)
 tool=cq.Workplane(cq.Plane(origin=tuple(p-(h+.1)*d),normal=tuple(d))).polygon(6,key*2/math.sqrt(3)).extrude(h*.7+.1).val()
 return one(g.cut(tool))
for i,(x,z) in enumerate(lidholes+fixed):
 y=yf if i<4 else ys
 add(bh((x,y,z),Y,1.48,8,1.65,2.8,2),('Face' if i<4 else 'Tray')+' - M3 x 8 - '+str(i+1),'50565a')
 insert=(x,yj if i<4 else yb,z)
 add(pin(insert,Y,2.20,4).cut(pin(insert,Y,1.5,4)),'Cover - insert envelope '+str(i+1),'b08a51')
for top in [True,False]:
 for i,x in enumerate(up if top else down):
  add(bh((x,386 if top else 390,-175.2 if top else -494.8),(0,0,1 if top else -1),2.5,10,2.8,4.8,3),('Upper' if top else 'Lower')+' mount - M5 x 10 - '+str(i+1),'50565a')
for i,z in enumerate([-341.,-357.]):
 p=(-232.0003,382.5,z)
 add(pin(p,X,2.75,10).cut(pin(p,X,1.6,10)),'Saddle - spacer 10 mm - '+str(i+1),'a4a8aa')
a.export(str(out),write_pcurves=False)
g=cq.importers.importStep(str(out)).val();print(len(g.Solids()),g.isValid(),out.stat().st_size)
