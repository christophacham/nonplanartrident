from checks import *
for nm,g in head.items():
 if g.bounds[0,0]<48 and g.bounds[0,2]<150: print(nm,g.bounds.ravel().round(1))
print('gantry')
for nm,g in gg.items():
 if g.bounds[0,0]<65 and g.bounds[0,1]<110: print(nm,g.bounds.ravel().round(1))
print('front frame near left')
for nm,g in rr.items():
 if g.bounds[1,0]>8 and g.bounds[1,2]>55 and g.bounds[0,1]<61 and g.bounds[0,0]<72: print(nm,g.bounds.ravel().round(1))
