import numpy as np
a=np.deg2rad(35)
for y in [7,8,9,10]:
 z=-521-20.23/np.sin(a)-(4.441+y)/np.tan(a)
 print(y,z,z-2.65/np.sin(a),z-2/np.sin(a))
