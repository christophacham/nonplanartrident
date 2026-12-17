from img import *
from base import bounds
for i,(n,g,c)in enumerate(parts()):
 show(g,c)
 if i==0:
  pic('Carrier',(-173,228.38,-304.4),(1,-.35,-1.55),65,1160,575)
pic('Three 221-413',(-173,228.38,-304.4),(1,-.35,-1.55),65,1160,575)
oldKit=cq.importers.importStep(str(root/'T-frame/26 R2 tilting T frame.step')).val().Solids()
for j,g in enumerate(oldKit):
 if j>=47:continue
 show(g,('383e46' if j<2 else '38393e' if j in (15,29) else 'b7c3ca' if j in (20,23,26) else 'ff8218' if 21<=j<=28 else '20d2bc' if 35<=j<=43 else 'c79755' if j in [6,10,14,34] else '57616c'))
pic('Both holders',(-205,228,-303),(.23,.01,-1),151,1040,1140)
