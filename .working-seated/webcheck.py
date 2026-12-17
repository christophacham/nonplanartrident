from cross import *
init(sys.argv[1]);ass=makecables();load()
cm=wirecm(ass)
for i,q in select('c'+sys.argv[1]+'.json').items():
 for diff in [0,.32,.7,1.25,1.94]:
  a=fast(drawn(i,q['h']+diff))
  hit,n=cm.in_collision_single(a,return_names=True)
  if not hit and not check(a):
   print(i,round(q['h']+diff,2),' '.join(q['w']),flush=True);break
 else:print('omit',i,sorted(n),flush=True)
