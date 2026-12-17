from references import *
import json
title='38 Crossbow - four mounted options'
yaw=-56.
step=94.
def locate(g,i):
 return g.translate((-16,-12,-110)).rotate((0,0,0),Z,yaw).translate(((i-1.5)*step,0,0))
def build():
 dest=out;dest.mkdir(exist_ok=True,parents=True)
 a=cq.Assembly(name=title)
 meta=[]
 for i in range(4):
  for j,(t,n,g,c) in enumerate(variant(i,0)+refs(i)):
   b=locate(g,i)
   assert b.isValid()and len(b.Solids())==1,n
   name=f'{codes[i]}{j+1:02d} {names[i]} - {n}'
   if n=='Contact pin 3 x 25' or n.endswith(' pin'):c='F2B134'
   if n=='Direct cranked horn':c='FB7534'
   a.add(b.Solids()[0],name=name,color=cq.Color(*[k/255 for k in bytes.fromhex(c)]))
   bb=bounds(b)
   pos=(bb[:3]+bb[3:])/2
   pos[0]-=(i-1.5)*step
   meta.append([i,t,n,pos.round(3).tolist(),round(g.Volume(),3)])
  print('added',i,j+1,flush=True)
 f=dest/(title+'.step');a.export(str(f),write_pcurves=True)
 json.dump(meta,open(folder/'parts.json','w'))
 data=cq.importers.importStep(str(f)).val().Solids();print('STEP',f.stat().st_size,len(data),flush=True)
 assert len(data)==len(meta)
 q=[g for g in data if not g.isValid()];print('invalid',len(q),flush=True)
 assert not q
if __name__=='__main__':build()
