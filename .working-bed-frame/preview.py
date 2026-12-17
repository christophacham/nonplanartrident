from art import *
bed=current()
tray=cq.importers.importStep(str(ROOT/'Inside bed cable cover/Source/22 Inside bed cable cover.step')).val().Solids()
for i in [1,2]:
 ren.RemoveAllViewProps()
 sub=assembly(i)
 r,o,h=reference(i)
 from geometry import pose,bflat
 dz=(pose(0 if i==1 else 15,330)[2]-bflat)[:,2]
 for j,(n,g,c) in enumerate(sub):
  if i==1 and j>=60:continue
  show(g,c)
 if i==1:
  pic('Frame underside',(-195,158,-304),(0,.001,-1),318,1430,1320)
  pic('Rail terminals',(-214,240,-306),(-.22,.06,-1),148,1410,978)
 else:
  for j in range(16,109):
   if j in [95,96]:continue
   show(bed[j].translate((0,0,dz[(j-16)//31])),['303540','9eacb7','9eacb7','628375','df2224'][min((j-16)%31,4)] if (j-16)%31<5 else '56626b')
  for j,g in enumerate(tray):
   if j in [0,5,7,9,11]:continue
   show(g.translate((0,0,h)) if j in [4,23,24] else g,'a4824a' if j in [6,8,10,12,14,16,18] else '33363a' if j<=4 else '78818b')
  pic('Frame and return',(-200,182,-353),(-.7,-1,-.62),525,1540,1370)
  pic('Cable closeup',(-238,255,-321),(-.62,.48,-1),212,1470,970)
