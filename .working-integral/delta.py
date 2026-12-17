from info import *
from examine import getParts
import csv,shutil
def build(k):
 s=read(home/('side'+k))
 q=read(home/'crown')
 elements=[('Port - left side',s.mirror('YZ'),'292e35'),('Starboard - right side',s,'292e35'),('Inlet - front shell',read(home/'C10'),'292e35'),('Inlet - rear shell',read(home/'C11'),'292e35')]
 elements+=[(n,g,c) for n,(g,c,l) in getParts('36').items()]
 name='35 DownDraft - integral CPAP'
 a=cq.Assembly(name=name)
 for j,(n,g,c) in enumerate(elements):
  print(n,len(g.Solids()),g.isValid(),flush=True)
  assert g.isValid() and len(g.Solids())==1
  a.add(g.Solids()[0].translate(tuple(origin)),name=f'{j+1:02d} '+n,color=cq.Color(*(q/255 for q in bytes.fromhex(c))))
 dest=home/(k+'parts'+sys.argv[2])
 dest.mkdir(exist_ok=True)
 f=dest/(name+'.step')
 a.export(str(f),write_pcurves=sys.argv[2]=='on')
 print(f.stat().st_size,flush=True)
 shapes=cq.importers.importStep(str(f)).val().Solids()
 print('read',len(shapes),flush=True)
 assert len(shapes)==len(elements)
 for i,g in enumerate(shapes):
  print(i,g.isValid(),round(g.Volume(),2),flush=True)
if __name__=='__main__':build(sys.argv[1])
