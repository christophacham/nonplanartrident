from trilift import *
ar=Path(os.environ['AR'])/'Analysis'
g=cq.importers.importStep(str(ar/'rearTie.step')).val()
print('base',bb(g),g.Volume())
rib=cq.Workplane('XZ',origin=(0,11.5,0)).polyline([(-88,-14),(-88,-24),(-82,-30),(-54,-30),(-22,-18),(-22,-14)]).close().extrude(18).edges('|Y and <Z').fillet(5).val()
rib=cq.Workplane(obj=rib).edges('|Z').fillet(2.2).val()
h=one(g.fuse(rib).clean())
print('mod',h.isValid(),bb(h),h.Volume())
cq.exporters.export(h,str(ar/'rearOffset.step'))
w=turn(rib,-90).translate(tuple(eyes[2]))
for n,p,c,m,k in revised():
 if m=='z'and k==2 and 'Z fork' not in n:
    gap=w.distance(p)
    if gap<10:print(n,gap,overlap(w,p))
