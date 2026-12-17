import numpy as np,json
rows=[np.array(json.loads(q))for q in open('coords.jsonl')]
for i,r in enumerate(rows):
 z=np.array([-167,532,1010.8]);z=z/np.linalg.norm(z);x=np.cross([0,1,0],z);x=x/np.linalg.norm(x);y=np.cross(z,x)
 points=np.stack([r@x,r@y*-1],-1)
 print('BED',i,points[:,1:].min((0,1)),points[:,1:].max((0,1)))
 for w,h in [(744,609),(442,520),(332,295),(274,256),(1400,730),(580,720)]:
  px=points*min(w/351,h/351)+[w/2,h/2]
  tw=min(176,w*.178+max(w-h,0)*.3,h*.218);left=10;top=40 if h<415 else 54
  inside=np.all((px>[left,top])&(px<[tw+left,tw*250/338+top]),axis=2)
  print(w,h,'nozzle',inside[:,0].sum(),'bed',inside[:,1:].sum(),'outside',np.sum(np.any((px<0)|(px>[w,h]),axis=2)),'minx nozzle',np.min(px[:,0,0]).round(1))
