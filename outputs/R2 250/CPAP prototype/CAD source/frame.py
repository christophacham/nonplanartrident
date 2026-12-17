from examine import *
def fixed():
 if Path('frame.pkl').exists():return pickle.load(open('frame.pkl','rb'))
 d={f'{k}/{i}':m for k in [10,20,40,41,50,51,56] for i,n,c,b,m in hw(k)}
 pickle.dump(d,open('frame.pkl','wb'))
 return d
def checkroute(tags):
 d=fixed()
 for k,m in base().items():d[k]=m.copy().apply_translation(origin)
 mgr=tm.collision.CollisionManager()
 for k,m in d.items():mgr.add_object(k,m)
 for k,(s,col,loc) in getParts(*tags).items():
  m=mesh(s)
  if loc:m.apply_translation(origin)
  hit,pairs=mgr.in_collision_single(m,return_names=True)
  if hit:print('hit',k,pairs,flush=True)
  else:print('gap',k,mgr.min_distance_single(m,return_name=True),flush=True)
if __name__=='__main__':checkroute(sys.argv[1:])
