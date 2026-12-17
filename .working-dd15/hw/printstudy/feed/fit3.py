import numpy as np,json
rows=[np.array(json.loads(q))for q in open('coords.jsonl')]
for i,r in enumerate(rows):
 z=np.array([-167,532,1010.8]);z=z/np.linalg.norm(z);x=np.cross([0,1,0],z);x=x/np.linalg.norm(x);y=np.cross(z,x)
 points=np.stack([r@x,r@y*-1],-1)
 print('BED',i,points[:,1:].min((0,1)),points[:,1:].max((0,1)))
 for w,h in [(744,609),(442,520),(332,295),(274,256),(1400,730),(580,720)]:
  px=points*min(w/351,h/351)+[w/2,h/2]
  tw=min(174,w*.22,h*.235) if h>420 else min(84,.173*w,.20*h)
  inside=np.all((px>[10,45])&(px<[tw+10,tw*250/338+45]),axis=2)
  print(w,h,'nozzle',inside[:,0].sum(),'bed',inside[:,1:].sum(),'outside',np.sum(np.any((px<0)|(px>[w,h]),axis=2)),'minx nozzle',np.min(px[:,0,0]).round(1))
