from openrear import *
for i,o in enumerate(loadb('52').Solids()):
 print(i,np.round(bb(o),2),np.round(bb(o.translate((0,4.441,521)).rotate((0,0,0),(1,0,0),-35)),2))
