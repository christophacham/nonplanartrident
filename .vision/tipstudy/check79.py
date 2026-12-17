from verify77 import *
from fresh79 import *
for code in ["31_0","31_1"]:fixed[code].apply_translation([0,-.65,0])
import json
def geo():
 return {f.stem:cq.Shape.importBrep(str(f)) for f in work.glob('*.brep') if not f.stem.startswith('_')}
def models():
 return {k:mesh(m)for k,m in geo().items()}
def head(code):
 return {k:m for k,m in (fixed|(air if code=='CPAP' else fan)).items() if m.bounds[0,2]<84 and m.bounds[0,1]<18}
def checks():
 hardware=geo();parts=models()
 h=head('CPAP')|head('4010')
 x=parts['Cover']
 print('mesh',x.is_volume,x.body_count,'margin',margin(x))
 vv=x.vertices-O
 mm=vv[:,2]-np.tan(np.radians(20.15))*(np.linalg.norm(vv[:,:2],axis=1)-.75)
 print('low',vv[mm.argmin()])
 for k,m in parts.items():
  c=CollisionManager();c.add_object('part',m)
  for name,g in (h|module|lead|parts).items():
   if name==k:continue
   gap=np.maximum(m.bounds[0]-g.bounds[1],g.bounds[0]-m.bounds[1]).max()
   if gap>.42:continue
   dist,_,dat=c.min_distance_single(g,return_name=True,return_data=True)
   if dist>.42:continue
   data=[k,name,round(dist,4),dat.point('part').round(2)]
   if dist<.00001:
    if name in parts:oth=hardware[name]
    elif name.startswith(('31_','32_')):oth=cq.Shape.importBrep('../../.working-cpap/'+name+'.brep')
    else:oth=None
    if oth and name in ('31_0','31_1'):oth=oth.translate((0,-.65,0))
    if oth:
     inter=hardware[k].intersect(oth);vol=inter.Volume()
     data+=['volume',round(vol,5)]
     if vol>.00001:data+=[bounds(inter).round(3)]
   print(*data,flush=True)
  if k=='Cover':
   for r in json.load(open('../../.working-full/paths.json')):
    if not r['id'].startswith('H'):continue
    m=tm.util.concatenate([tm.creation.cylinder(radius=r['diameter']/2,segment=np.array([u,v])-datum,sections=10)for u,v in zip(r['points'],r['points'][1:])if np.linalg.norm(np.subtract(u,v))>.001])
    ds,_,dd=c.min_distance_single(m,return_name=True,return_data=True)
    if ds<1:print('wire',r['id'],ds,dd.point('part').round(3))
if __name__=='__main__':checks()
