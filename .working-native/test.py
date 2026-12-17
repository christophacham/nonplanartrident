from quick import *
init(sys.argv[1]);cm=cmq()
print('touch',cm.in_collision_internal(return_names=True)[1],flush=True)
source=json.load(open('kit/Source/Controls.json'))
for q in source['ties']:
 a=fast(drawn(q['i'],q['h']))
 hit,n=cm.in_collision_single(a,return_names=True)
 if n:print('tie',q['i'],n,flush=True)
for (k,s,c,g),j in special():
 hit,n=cm.in_collision_single(fast(s),return_names=True)
 if n:print('sp',k,n)
print('pairs',pairs(.01))
