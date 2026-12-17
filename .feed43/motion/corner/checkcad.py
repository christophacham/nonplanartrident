from prepare import *
import sys
path=next(Path('corner').glob('44*.step')) if len(sys.argv)==1 else Path(sys.argv[1])
print('reading',path,flush=True)
a=cq.Assembly.load(str(path))
print('loaded',flush=True)
for i,(g,n,l,c)in enumerate(a):
 if not g.isValid() or len(g.Solids())!=1 or g.Volume()<=0:print(i,n, g.isValid(),len(g.Solids()),g.Volume(),flush=True)
 if any(t in n for t in ['nozzle','spring sheet']):print('datum',n,bbox(g.moved(l)),flush=True)
print('end',len(a.toCompound().Solids()),a.toCompound().isValid(),flush=True)
