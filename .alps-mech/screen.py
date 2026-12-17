from cartridge import *
from check import *
import itertools, collections
def run():
 p=pickle.load(open(cwd/'groups.pkl','rb'));a=pickle.load(open(cwd/'alps.pkl','rb'))
 h=get('head')
 print('TILT',metric(combine(a)),metric(combine(h+a)))
 for n,m in list(p.items()):
  print(n,len(m),[i for i,(tag,c,g) in enumerate(m) if not g.is_watertight],flush=True)
  if n!='HeatCore and ALPS':
   print(sorted(cm(m).in_collision_internal(return_names=True)[1]),flush=True)
 for (n,g),(j,b) in itertools.combinations(list(p.items()),2):
  w=cm(g);u=cm(b)
  print(n,j, sorted(w.in_collision_other(u,return_names=True)[1]) or w.min_distance_other(u,return_names=True))
 print('dock',cm(a).in_collision_other(cm(dock().filtered(lambda n:'wiper' not in n)),return_names=True))
 print('head',cm(a).in_collision_other(cm(h),return_names=True),cm(a).min_distance_other(cm(h),return_names=True))
if __name__=='__main__': run()
