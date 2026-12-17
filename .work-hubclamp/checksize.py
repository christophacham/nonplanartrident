from clamp import *
for n,c,m,l,g in list(groups('lift')):
 if n.startswith(('Bed fitting R147 ','Upper accessory','Hub M5','Rear M5','Rear Hub','Rear 2020')): print(n, (bb(g)-zeroPt).round(3))
print(hubHoles,anglesOut)
