from examine import *
from route import *
import json
def export(tags,file):
 a=cq.Assembly(name=file)
 sizes=[]
 for n,(k,(g,col,loc)) in enumerate(getParts(*tags).items()):
  if loc:g=g.translate(tuple(origin))
  name=('%02d '%(n+1))+k
  assert g.isValid() and len(g.Solids())==1
  a.add(g.Solids()[0],name=name,color=cq.Color(*(j/255 for j in bytes.fromhex(col))))
  sizes.append((name,bounds(g),g.Volume()))
 file=out/(file+'.step')
 a.export(str(file),write_pcurves=False)
 ss=cq.importers.importStep(str(file)).val().Solids()
 print(file,len(ss),len(sizes),flush=True)
 assert len(ss)==len(sizes)
 for name,bb,v in sizes:
  obj=min(ss,key=lambda g:max(abs(bounds(g)-bb)))
  err=abs(v-obj.Volume())
  if not obj.isValid() or err>max(.02,.0001*v) or max(abs(bounds(obj)-bb))>.06:print('review',name,obj.isValid(),err,max(abs(bounds(obj)-bb)),flush=True)
  print(name,max(abs(bounds(obj)-bb)),err,obj.isValid(),file=open(str(file.stem)+'.log','a'))
 print('complete',flush=True)
if __name__=='__main__':
 if 'head' in sys.argv:export(['35','36','37'],'35 CPAP - fork and SHT36')
 if 'back' in sys.argv:export(['42'],'42 CPAP - hose and umbilical')
