exec(open('snug/test.py').read().split('for z in [-203')[0])
sc=tri(duct[1][1],duct[1][2])
xx,yy=np.meshgrid(np.linspace(-1,1,192),np.linspace(-1,1,108));dirs=np.c_[xx.ravel(),yy.ravel(),np.ones(xx.size)]
for x,y,z in [(21,362,-203),(22,363,-203),(24,365,-203),(25,367,-203),(26,370,-203),(26,373,-203),(26,376,-203),(30,380,-203),(35,390,-203),(40,400,-203),(25,350,-204),(24,335,-204),(22,360,-204),(26,370,-204),(27,375,-204),(29,378,-204),(26,370,-202)]:
 for a in range(-140,-126):
  setup['G']=([x,y,z],a,3,4.35)
  p,r=axes('G');T=np.eye(4);T[:3,:3]=r;T[:3,3]=p
  gap=min(cm.min_distance_single(m,T) for m in shapes)
  if gap<3:continue
  pos,r,lim=project(*eye(x,y,z,a,3,4.35));P=np.broadcast_to(p,t.shape);vec=t-P;pr=vec@r.T
  margin=(abs(pr[:,:2])/pr[:,2:]/lim).max()
  ok=np.all(abs(pr[:,:2])<pr[:,2:]*lim,1)
  for k,u in [('fixed',0),('beam',by),('head',d),('kit',0)]:ok&=cast(ray.static[k],P-u,vec)['tfar']>.99999
  dr=dirs*np.r_[lim,1]@r;o=np.broadcast_to(p,dr.shape)
  cooler=np.mean(cast(sc,o,dr)['tfar']<160)
  fixed=np.mean(cast(ray.static['fixed'],o,dr)['tfar']<140)
  print(x,y,z,a,round(gap,2),sum(ok),round(100*cooler,1),round(100*fixed,1),round(margin,3),flush=True)
