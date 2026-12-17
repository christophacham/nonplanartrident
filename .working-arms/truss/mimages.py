from old import *
from pathlib import Path
for k in [0,2]:
 g=cq.Shape.importBrep(f'M{k}.brep')
 for fn,x in [('cross',9.0),('web',27.7)]:
  one(g.cut(box(x,70,-50,50,-40,40))).exportStl(f'{fn}{k}.stl',.009,.08,relative=False)
 one(g.cut(box(-170,70,-54,54,-9.8,40))).exportStl(f'open{k}.stl',.012,.11,relative=False)
 one(g.cut(box(-170,70,-54,-.1,-54,40))).exportStl(f'long{k}.stl',.012,.11,relative=False)
for n in ['half1','half2','half3','ball']:
 if not Path(n+'.stl').exists():Path(n+'.stl').symlink_to('../'+n+'.stl')
exec(Path('../art.py').read_text().split('for k in [0,2]:')[0].replace('from show import','from showcad import'))
for k in [0,2]:
 ren.RemoveAllViewProps()
 draw('long'+str(k),(.29,.32,.35),.13)
 image('longview'+str(k),(.19,-1.,.40),(-25 if k==0 else -37,2,-10),39 if k==0 else 43,(1540,696))
 ren.RemoveAllViewProps()
 draw('open'+str(k),(.29,.32,.35),.13)
 image('openview'+str(k),(.38,-.5,1.5),(-25 if k==0 else -37,-3,-17),53 if k==0 else 61,(1540,954))
 view(k,'M')
 image('kitM/'+('Rear' if k else 'Front'),(.6,-1,.7),((-25 if k==0 else -37),-4,-11),57 if k==0 else 65,(1520,936))
 ren.RemoveAllViewProps()
 draw('cross'+str(k),(.33,.365,.396),.10)
 for i in [1,2,3]:draw("half"+str(i),colors[i])
 draw('ball',(.74,.52,.25),.4)
 image('cut'+str(k),(1.,-.48,.202),(-15,-1,-10),42,(1060,825))
 if k==0:
  image('kitM/Section',(1.,-.34,.155),(-6,0,-10),39,(1050,850))
  ren.RemoveAllViewProps()
  draw('web0',(.315,.345,.365),.12)
  image('kitM/Cross rib',(1.,-.33,.085),(5,0,-10),42,(1050,850))
ren.RemoveAllViewProps()
src=Path('../art.py').read_text()
exec(src[src.index('for i in range(109)'):].split("image('kit")[0].replace('(.548,.622,.706)','(.33,.365,.4)'))
image('kitM/Installed',(0,-1,.014),(-195,176,-340),123,(1620,880))
image('kitM/Underside',(.20,-1,-.81),(-195,192,-340),185,(1730,1310))
