from stay import *
for i,fn in enumerate([compact,fork,band]):
 g=fn();print(i,bb(g).round(3),g.Volume(),g.isValid(),flush=True);g.exportBrep(['compact','fork','band'][i]+'.brep')
print('band vs body',fork().distance(band()),fork().intersect(band()).Volume())
