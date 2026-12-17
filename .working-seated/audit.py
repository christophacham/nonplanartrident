from mesh import *
init(sys.argv[1]);ass=makecables()
load()
for k,s,c,g in ass:
 if k.startswith('H'):continue
 q=check(obj(s))
 if q:print(k.split()[0],q,flush=True)
