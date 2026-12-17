from cross import *
import time
init('run9');a=makecables();load()
for k,s,_,_ in a:
 if k[:3] not in ('Z0 ','A20','D04','D03','A32','PU1'):continue
 x=time.time()
 g=fast(s);t=time.time()
 q=check(g)
 print(k[:3],len(g.faces),t-x,time.time()-t,q,flush=True)
