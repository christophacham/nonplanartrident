s=open('ext/build80.py').read().replace("  body=body.cut(",'''  if i=='L':
   # top slot on stationary Y rail, behind the PCB
   foot[2]=-150
   tab=flange(foot-axis*sign*6.7+[0,0,4.4],23.4,14)
   screw=foot-axis*sign*12.5
   points=[(-398.8,-145.6),(-395,-145.6),(-395,-110),(-396,-104),(-398.8,-101)]
   def prism(ps):
    hull=ConvexHull(ps)
    return cq.Workplane(cq.Plane((0,center[1]+5,0),(1,0,0),(0,-1,0))).polyline([tuple(ps[a]) for a in hull.vertices]).close().extrude(10).val()
   arm=prism(points+[(-398.8,-150),(-395,-150)])
   pad=prism([pos(i,x,y,z)[[0,2]] for y,z in product([-4.4,4.4],[-2,-7])]+[(-398.8,-110),(-398.8,-100)])
   body=tab.fuse(arm,pad).clean()
  body=body.cut(''').replace('drill(*list(screw-[0,0,8]),1.7,12)','drill(*list(screw-[0,0,8]),1.7,16)').replace('  add(drill(*(screw-',"""  if i=='L':add(drill(*(screw-[0,0,3.6]),1.48,8).fuse(drill(*(screw+[0,0,4.4]),2.75,1.7)),label+' rail M3x8',metal)
  else:add(drill(*(screw-""").replace("'F':-14","'F':-4")
s=s.split('# rear post')[0]+'''a.export(str(out/'80 Daylight installed.step'))
'''
open('build80.py','w').write(s)
