from r16 import *
from pathlib import Path
def bake(k):
 f=Path('v4comp%d.stl'%k)
 if not f.exists():
  g=cq.Shape.importBrep(f'default{k}.brep')
  g.exportStl(str(f),tolerance=.006,angularTolerance=.105,relative=False)
 return tm.load(f)
def body(i):
 m=tm.load(f'g{i}.stl')
 if m.volume<0:m.invert()
 return m
def parts(v):
 a=[(body(j),('#262e38' if j==54 else '#967c52' if j==55 else '#222c37' if j!=4 else '#40546b')) for j in [0,1,3,4,7,54,55]]
 col='#cc5a37';duct='#39475a';silver='#a1adba'
 if v:
  a+=[(tm.load('clean16.stl'),col),(mk(36),duct),(mk(37),duct)]+[(body(j),silver) for j in [2,6]]+[(mesh(cq.Shape.importBrep(f'upper{j}.brep')),silver) for j in [0,3]]
 else:
  a+=[(bake(37),col),(bake(39),duct),(bake(41),duct)]+[(bake(j),silver) for j in [31,35,36,38]]
 return a
if __name__=='__main__':
 for v in [0,1]:
  bits=parts(v)
  for name,e,f,sc,w,h in [('face',(0,-340,40),(0,-15,40),44,1060,1260),('corner',(62,-300,-74),(0,-14,15),19,1190,595),('close',(0,-420,15),(0,-13,15),18,1190,595)]:
   p=render(bits,e,f,sc,w,h,bg='#eff3f6')
   p.save(f'viewcomp{v}{name}.png')
   p.thumbnail((446,480));p.save(f'viewcomp{v}{name}s.png')
