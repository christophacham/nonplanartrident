from scan import *
for xx,yy in [(-24,105),(-18,103),(-26,105),(-36,125),(-38,124),(-373,256),(-373,267),(-69,366),(-147,366),(-146,366),(-147,365),(-362.5,376),(-27.5,376)]:
 r=4 if -160<xx<-50 else 3
 a=-443 if xx<-305 or xx>-60 else (-484 if xx<-100 else -450)
 print((xx,yy),list(hits(xx,yy,r,a,-499.5,1)),list(hits(xx,yy,r,-508.5,-521,2.2)),list(hits(xx,yy,r,-502.1,-508.2,.1)))
for k in boxes:
 if 'BLDC' in k or '02 Power' in k:
  o=tr.Trimesh(*nodes[k])
  for xx,yy in [(-24,105),(-18,103),(-26,105),(-36,125),(-38,124),(-373,256),(-373,267),(-69,366),(-146,366),(-147,365),(-27.5,376)]:
   if (xx<-300)!=('02 Power' in k):continue
   r=4.1 if -160<xx<-50 else 3.1
   v,f=nodes[k]; t=v[f];t=t[(t.max(1)[:,0]>xx-r-4)&(t.min(1)[:,0]<xx+r+4)&(t.max(1)[:,1]>yy-r-4)&(t.min(1)[:,1]<yy+r+4)]
   print(xx,yy,'at local depths',end=' ')
   for z in [-501,-504.5,-507.9,-509,-516.,-530.]:
    from shapely.geometry import Point,MultiLineString
    p=tr.intersections.mesh_plane(o,[0,0,1],[0,0,z])
    print(round(MultiLineString(p[:,:,:2].tolist()).distance(Point(xx,yy)),1),end=' ')
   print()
