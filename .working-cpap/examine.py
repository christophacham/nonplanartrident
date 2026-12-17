from parts import *
import itertools
from pathlib import Path
def getParts(*tags):
 d={}
 for tag in tags:
  for ln in open('parts'+tag+'.txt'):
   k,col,loc=ln.strip().split('|')
   d[k]=(read('P'+k),col,int(loc))
 return d
def base():
 if not Path('context.pkl').exists():
  d={}
  for j in range(90):
   if j in [3,7,86]:continue
   m=mesh(read('31_'+str(j)))
   if len(m.faces):d['H'+str(j)]=m
  for i in range(5):d['C'+str(i)]=mesh(read('32_'+str(i)))
  for j in (33,34):d['duct'+str(j)]=tm.load(f'duct{j}.stl')
  # model includes an imported hollow Nebula outside the source solid list
  m=tm.load(old/'hot18/stock55.stl');d['Nebula']=m
  pickle.dump(d,open('context.pkl','wb'))
 return pickle.load(open('context.pkl','rb'))
def test(tag):
 d=base()
 for i,n,c,b,m in hw(10):
  if b[0]<-130 and b[3]>-260 and b[2]<-35 and b[5]>-200 and b[4]>120 and b[1]<250:d['rail'+str(i)]=m.copy().apply_translation(-origin)
 mgr=tm.collision.CollisionManager()
 for k,m in d.items():mgr.add_object(k,m)
 for k,(s,col,loc) in getParts(*tag).items():
  m=mesh(s)
  if not loc:m.apply_translation(-origin)
  hit,pairs=mgr.in_collision_single(m,return_names=True)
  if hit:print('hit',k,pairs,flush=True)
  else:print('gap',k,mgr.min_distance_single(m,return_name=True),flush=True)
def inter(tags):
 p=getParts(*tags)
 d={k:(g if local else g.translate(tuple(-origin))) for k,(g,c,local) in p.items()}
 for (n,g),(m,h) in itertools.combinations(d.items(),2):
  a,b=bounds(g),bounds(h)
  if min(a[3:]-b[:3])<=0 or min(b[3:]-a[:3])<=0:continue
  try:
   v=g.intersect(h).Volume()
   if abs(v)>.003:print('vol',n,m,v,flush=True)
  except:print('exception',n,m,flush=True)
if __name__=='__main__':
 if sys.argv[1]=='int':inter(sys.argv[2:])
 else:test(sys.argv[1:])
