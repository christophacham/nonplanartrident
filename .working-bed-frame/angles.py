from art import *
from saved import flexref
parts=assembly(2)
for j,(n,g,c) in enumerate(parts):show(g,c)
tray=cq.importers.importStep(str(ROOT/'Inside bed cable cover/Source/22 Inside bed cable cover.step')).val().Solids()
for j,g in enumerate(tray):
 if j not in [0,5,7,9,11]:
  show(g.translate((0,0,15.52914 if j in [4,23,24] else 0)),'a4824a' if j in [6,8,10,12,14,16,18] else '33363a' if j<=4 else '78818b')
pic('Tilting frame',(-209,231,-360),(-.41,-1,-.33),464,1250,998)
pic('Cable closeup',(-225,243,-307),(-.56,-.04,-1),154,1280,876)
