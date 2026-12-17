from check81 import *
from ring81 import *
from pr77 import txt,ink,green,photo,paper
q=cq.Shape.importBrep('v81/Cover.brep')
red=mesh(q,.005,.067)
cols.update({'Red':'dd2c19','EZON Optical glass':'067785','NC76':'14a598'})
def cover(offset=0):
 return {'Red':red}|{k:(m if offset==0 else m.copy().apply_translation(U*offset)) for k,m in module.items()}|(lead if offset==0 else {})
def installed(h):return head(h)|cover()
def vec(x,y,z):return P+x*X+y*U+z*D
views=[(installed('CPAP'),[25,-130,1],[0,-16,43],87),(installed('4010'),[6,52,-94],[0,-15,11],40),(cover(),[45,94,-6],vec(0,1,3),19),({'Red':red},[-54,92,-32],vec(0,0,3),16),(cover(6.6),[110,65,-6],vec(0,3,4),23),(cover(),[-115,42,30],vec(0,1,4),21),(cover(),[71,110,74],vec(0,2,9),29),({'Red':red},[0,82,-58],vec(0,0,2),12)]
def test():
 print(red.is_volume,red.body_count,margin(red),flush=True)
 cm=CollisionManager();cm.add_object('red',red)
 for k,g in (module|lead|head('CPAP')|head('4010')).items():
  if np.min(np.minimum(red.bounds[1],g.bounds[1])-np.maximum(red.bounds[0],g.bounds[0]))<-.1:continue
  d=cm.min_distance_single(g)
  if d<.35:print(k,round(d,4),flush=True)
 im=Image.new('RGB',(1510,840),'#fff')
 for i,(m,o,t,w) in enumerate(views):
  a,uv=photo(m,o,t,w,374,414,1.0,4)
  im.paste(a,(i%4*378,i//4*420))
 im.save(work/'draft.jpg',quality=95)
if __name__=='__main__':test()
