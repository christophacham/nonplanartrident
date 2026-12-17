from old import *
from pathlib import Path
for k in [0,2]:
 g=cq.Shape.importBrep(f'V{k}.brep')
 for fn,x in [('cross',0),('web',27.7)]:
  one(g.cut(box(x,70,-50,50,-40,40))).exportStl(f'{fn}{k}.stl',.009,.08,relative=False)
for n in ['half1','half2','half3','ball']:
 if not Path(n+'.stl').exists():Path(n+'.stl').symlink_to('../'+n+'.stl')
exec(Path('../art.py').read_text().split('for k in [0,2]:')[0].replace('from show import','from showcad import'))
for k in [0,2]:
 view(k,'V')
 image('kit/'+('Rear' if k else 'Front'),(.6,-1,.7),((-25 if k==0 else -37),-4,-11),53 if k==0 else 61,(1520,936))
 ren.RemoveAllViewProps()
 draw('cross'+str(k),(.33,.365,.396),.10)
 for i in [1,2,3]:draw("half"+str(i),colors[i])
 draw('ball',(.74,.52,.25),.4)
 image('cut'+str(k),(1.,-.48,.202),(-15,-1,-11),39,(1060,825))
 if k==0:
  image('kit/Section',(1.,-.34,.155),(-8,0,-11),32,(1050,850))
  ren.RemoveAllViewProps()
  draw('web0',(.315,.345,.365),.12)
  image('kit/Cross rib',(1.,-.33,.085),(18,0,-13),32,(1050,850))
ren.RemoveAllViewProps()
src=Path('../art.py').read_text()
exec(src[src.index('for i in range(109)'):].split("image('kit")[0].replace('(.548,.622,.706)','(.33,.365,.4)'))
image('kit/Installed',(0,-1,.014),(-195,176,-340),123,(1620,880))
image('kit/Underside',(.20,-1,-.81),(-195,192,-340),185,(1730,1310))
