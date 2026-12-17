from local import *
from receiver import *
def movingHW():
 path=work/'frameonly.pkl'
 if path.exists():return loadhead('frameonly')
 l=machine();tube=Group()
 for j,n,c,bb,m in l:
  if j in [261,262,263,264,265,266,267,268,269,270,271,361,362]:tube.put('Block '+str(j),gray,m.copy().apply_translation(-np.array(tool)))
 dump('frameonly',tube);return tube
if __name__=='__main__':
 q=movingHW()
 h=head();new=merged(h)
 dump('head',Group(new))
 print('Frame vs receiver',flush=True);pairs(q,new)
 print('frame vs jaws',flush=True);pairs(h['Seat'],h['Jaws'])
 print('Receiver vs services',flush=True);svc=Group();svc.attach(loadmesh('rack','service'),-np.array(tool))
 pairs(svc,new)
 print('tether',flush=True)
 tc=Group();tc.attach(loadmesh('rack','live'),[0,-153.251,0]);pairs(tc,new)
 for k,v in h.items():print(k,bounds(v.cad[-1][2]),flush=True)
 print('combination',metric(combine(new+loadmesh('mech','alps'))),flush=True)
