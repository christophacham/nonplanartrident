from circles import *
lights=[np.array([x,-19,12.5])for x in (-7.6,7.6)]
if __name__=='__main__':
 for k,g in [('CPAP',fixed|air),('4010',fixed|fan)]:
  cm=cmap(g)
  for q in [pcam,mcam]+[model(p,[3.5,2.6,2.2]) for p in lights]+[disc([x,-12,11],4,5)for x in [-8,8]]:
   print(k,'margin',margin(q),'near',cm.min_distance_single(q,return_name=True),'sock',cmap({'sock':fixed['31_54']}).min_distance_single(q))
  sc=scene(g)
  for p in [pt,*lights]:
   qs=np.array([[0,0,0],[0,-.75,-.2],[0,-1,-.2],[-1,0,-.2],[1,0,-.2],[0,1,-.2],[0,-.75,.45]])
   t,r=shoot(sc,np.tile(p+O,(len(qs),1)),qs-p)
   print(p,[(x,round(float(y),3)) if y<.99999 else 'OK'for x,y in zip(r,t)])
