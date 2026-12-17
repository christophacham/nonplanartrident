from pathlib import Path
import os,runpy
out=Path(os.environ['OUT'])
s=(Path(os.environ['D'])/'scene.py').read_text()
exec(s[:s.index('def make(')]+s[s.index('base=[]'):s.index("if __name__")])
lib=runpy.run_path(str(out/'39F.py'))
bits=list(lib['components']())
kit=[(c,mesh(g.translate((-60,-30.8,80)))) for n,g,c in bits];kits=[kit]
if __name__=='__main__':
 for name,eye,target,h,items in [('Part',[1,-.65,.77],[-49,-13,96],55,kit),('Contact',[.58,-1,.72],[-42,-10,91],61,base+kit+pose(0,0)),('Press',[.58,-1,.72],[-42,-10,91],61,base+kit+pose(0,19)),('Installed',[.27,-1,.52],[-24,0,83],121,base+kit+pose(0,0))]:
  im=view(items,eye,target,h,(1600,1000),2);im.save(out/(name+'.jpg'),quality=95);im.thumbnail((760,475));im.save(Path(os.environ['W'])/(name+'.png'))
