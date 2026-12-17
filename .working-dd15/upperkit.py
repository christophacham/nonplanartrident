from align import *
def kit16():
 shapes=[];names=[];cols=[]
 for i,label in enumerate(['Left','Right']):
  q,p=components(i); q=q.translate((0,0,.01735))
  u,_,_=moved(i)
  shapes+=[u,q,p]
  names += [label+' M3x25 upper SHCS',label+' M3x6 top BHCS',label+' M3 top heat-set']
  cols += ['a9b6c2','a9b6c2','d9a03d']
 return shapes,names,cols
if __name__=='__main__':
 solids,names,cols=kit16()
 org=(-195.004,153.251,-204.809)
 for j,g in enumerate(solids):
  g.exportBrep(f'upper{j}.brep')
  print(names[j],g.Volume(),g.isValid(),flush=True)
 for dest,idx,move in [(out/'DD16 - upper hardware.step',list(range(6)),(0,0,0)),(out/'R2 250'/'35 DD16 top cover hardware.step',[1,2,4,5],org)]:
  assem([solids[j].translate(move) for j in idx],dest,'Upper fasteners',([names[j] for j in idx],[cols[j] for j in idx]))
  p=cq.importers.importStep(str(dest)).val()
  print(dest.name,len(p.Solids()),p.isValid(),flush=True)
  assert len(p.Solids())==len(idx) and p.isValid()
