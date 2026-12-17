from quick import *
from scene import audit
init('run13')
audit("upper13",['M04','M08','M07','M06'])
load()
for k in ['M04','M08','M07','M06','Z1','PU1','Z4']:
 b=fast(shape(R[k]));print(k,check(b),flush=True)
