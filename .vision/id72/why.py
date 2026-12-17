from arm import *
def inspect(g,s):
 print(s,'vol',round(g.Volume(),1),'valid',g.isValid(),len(g.Faces()),flush=True)
 for f in g.Faces():
  if not f.isValid():print(f.geomType(),'invalid',box(f).round(2),flush=True)
 return g
src=open('arm.py').read();src=src[src.index('def mount('):src.index('if __name__')]
for key in ['g=g.moved(tr)','g=g.cut(B(o+u*1.7','g=g.cut(bore(o-11','g=g.fuse(rib(k']:src=src.replace(key,'inspect(g,"'+key[:15]+'");'+key)
src=src.replace('if z>0:g=', 'if z>0:inspect(g,"pre fillet");g=')
exec(src)
inspect(mount(sys.argv[1],2),'end')
