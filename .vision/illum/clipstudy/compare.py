from pathlib import Path
base=Path('illum/base.py').read_text().replace("read('illum/'+k)","read('illum/clipstudy/'+k)")
exec(base.split("if __name__")[0])
evalsrc=Path('illum/final.py').read_text().replace('from base import *','')
exec(evalsrc.split("if __name__")[0])
import csv
names=['front','left','right']
lengths=[150,200,250,300,350]
for j in lengths:
 for side in ['L','R']:
  c,axis,l,n,w=bars['lows'+side]
  pt=c.copy();pt[1]=181 if j<=250 else 195
  bars['lows'+side+str(j)]=pt,axis,j,n,w;names.append('lows'+side+str(j))
keys=names
def cutoff(key):
 if key.startswith('lows'):return 4
 return {'front':23,'left':23}.get(key,0)
NP=18;ls,ns=qbars(keys,9,2)
motion={'cpap':[tri(*mobile(xy))for xy in poses]}
hh=read('phead-select');motion['4010']=[tri(*fuse([(v,f)for i,l,v,f,c in hh if i==1]))]*len(poses)
exec(evalsrc[evalsrc.index('def calc('):evalsrc.index("if __name__")].replace("'illum/h'","'illum/clipstudy/compare'"))
rows=[]
for head in ['cpap','4010']:
 calc(head,2)
 h=np.load('illum/clipstudy/compare2'+head+'.npz')
 for upper in [[0,1,2],[1,2],[]]:
  for idx,L in enumerate([0]+lengths):
   group=upper+([2*idx+1,2*idx+2] if idx else [])
   if len(group)==0:continue
   counts=(h['stats'][:,group]>1.e-5).sum(1);ring=h['ring']>0;p=h['mask']
   row=[head,' '.join(names[i] for i in upper),L,*(round(100*x,2)for x in [np.mean(counts[p]>0),np.mean(counts[p]>=2),np.mean((counts+ring)[p]>=2),np.min((((counts+ring)>=2)&p).sum(1)/p.sum(1))])]
   print(row,flush=True);rows.append(row)
with open('illum/clipstudy/compare.csv','w')as f:
 w=csv.writer(f);w.writerow(['Toolhead','Upper sources','Length per side mm','One or more fixed sources %','At least two fixed sources %','At least two including nozzle ring %','Worst pose with at least two including nozzle ring %']);w.writerows(rows)
