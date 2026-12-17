s=open('before/build80.py').read()
s=s.replace(" add(place(i,channel),i+' Graphite baffle',ink)"," if i!='L':add(place(i,channel),i+' Graphite baffle',ink)")
s=s.replace("  # angled strut", "  # angled strut")
s=s[:s.index("  if i=='L':")]+'''  if i=='L':
   # mount the board via the roof bosses
   screw=np.array([-390,center[1],-15.6])
   def prism(ps):
    hull=ConvexHull(ps)
    return cq.Workplane(cq.Plane((-0.,center[1]+5,0),(1,0,0),(0,-1,0))).polyline([tuple(ps[a]) for a in hull.vertices]).close().extrude(10).val()
   body=prism([pos(i,x,y,z)[[0,2]] for y,z in product([-4.4,4.4],[-2,-8])]+[(-384,4.0),(-368,4.0),(-384,-9)])
''' +s[s.index('  body=body.cut('):]
s=s.replace("  assert len(body.Solids())==1","  if i=='L':braces.append(body)\n  assert len(body.Solids())==1").replace("  add(body,label+' shoe',ink);braces.append(body)","  if i!='L': add(body,label+' shoe',ink)").replace("  cq.exporters.export(body,", "  if i!='L':cq.exporters.export(body,")
s=s.replace('screw-[0,0,3.6]','screw-[0,0,8]').replace('screw+[0,0,4.4]','screw')
s=s[:s.index('a.export(')]+'''section=[(-398,-20),(-382,-20),(-382,3.9),(-363,3.9),(-363,6.3),(-383,6.3),(-385,4.3),(-385,-15.6),(-398,-15.6)]
hood=cq.Workplane(cq.Plane((0,295,0),(1,0,0),(0,-1,0))).polyline(section).close().extrude(276).val()
hood=hood.fuse(*braces).clean()
for x,y in r['MountingHole']:
 hood=hood.cut(drill(-390,157-x,-23,1.7,10))
# ends of the raceway
for yy in (19.9,294.1):
 hood=hood.fuse(box(18.9,1.8,15,-372.55,yy,-3.56))
hood=hood.clean()
print('hood',hood.isValid(),len(hood.Solids()),'board overlap',hood.intersect(place('L',pcb)).Volume())
add(hood,'L top rail hood',ink)
cq.exporters.export(hood,str(out/'80D Left hood.stl'))
cq.exporters.export(hood,str(out/'80D Left hood.step'))
a.export(str(out/'80 Daylight installed.step'))
'''
open('build80.py','w').write(s)
