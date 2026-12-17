from finalize import *
import cadquery as cq
def vec3(p):return cq.Vector(*[float(x) for x in p])
def ring(center,axis,r,w=.78,L=2.55):
 d=vec3(axis);p=vec3(center)-d*L*.5
 return cq.Solid.makeCylinder(r,L,p,d).cut(cq.Solid.makeCylinder(r-w,L+.24,p-d*.12,d)).Solids()[0]
def shape(o):
 es=[]
 for e in o['segments']:
  vs=[vec3(p) for p in e]
  es.append(cq.Edge.makeLine(*vs) if len(e)==2 else cq.Edge.makeThreePointArc(*vs))
 path=cq.Wire.assembleEdges(es)
 section=cq.Wire.makeCircle(o['diameter']*.5,es[0].startPoint(),es[0].tangentAt(0))
 return cq.Solid.sweep(section,[],path,makeSolid=True,isFrenet=False)
def makecables(log=True):
 ass=[];Path('solids').mkdir(exist_ok=True)
 for k,o in R.items():
  try:
   import hashlib
   key=hashlib.md5(str((o['diameter'],o['segments'])).encode()).hexdigest()[:10]
   path='solids/'+k+key+'.brep'
   if Path(path).exists():a=cq.Shape.importBrep(path)
   else:
    a=shape(o)
    vol=a.Volume()
    err=abs(vol/(o['length']*math.pi*(o['diameter']/2)**2)-1)
    if not (a.isValid() and len(a.Solids())==1 and err<.025):
     print('BAD',k,a.isValid(),err,len(a.Solids()),flush=True);continue
    a.exportBrep(path)
   ass.append((k+' '+o['label'],a,o['color'],o['group']))
  except Exception as e:print('ERROR',k,str(e)[:135],flush=True)
 print('CAD sweeps',len(ass),'of',len(R),flush=True)
 return ass
if __name__=='__main__':
 revised();pack()
 print('conflicts',pairs(.06),flush=True)
 makecables()
