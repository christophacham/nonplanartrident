from contact import *
from render import group,glb,render
for working in [True,False]:
 tag='Working' if working else 'Handoff'
 layers={'Frame and drive':group(stored('frame')),'Crossbar and slides':group(shift(stored('moving'),[0,64,198 if working else 0])),'Looms and PTFE':group(stored(tag.lower()))}
 glb({k:{c:m.copy().apply_translation(BASE) for c,m in g.items()} for k,g in layers.items()},out/(tag+' - Lift and looms.glb'))
 if not working:
  for n,eye,pt,h,dim in [('Rack',(.4,-1,.31),(4,55,195),505,(1420,1180)),('Dock',(.57,.96,.36),(-3,26,60),145,(880,900)),('Guide',(-.88,.66,.34),(183,39,123),125,(880,900))]:
   render(layers,eye,pt,h,dim,2,False).save(work/(n+'.png'))
