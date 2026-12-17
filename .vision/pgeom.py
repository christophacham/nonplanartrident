from bounds import *
for k,(v,f) in load('.feed43/motion/corner/render').items():
 v=v[:,:3];print(k,bounds(v))
 if k=='head':v=v+[0,127.549,0]
 if k=='beam':v=v+[0,127.549,0]
 if k in ('head','beam'):
  for z in [-205,-204,-203,-201,-200,-198,-195,-190,-185,-180,-176,-170,-165,-160,-150,-135]:
   a=v[(v[:,2]<z)&(v[:,0]>-320)&(v[:,0]<-56)]
   if len(a):print(z,bounds(a))
for fn in ['10','41','40']:
 print(fn)
 for i,n,c,b,m in load('.working-dd15/hw/'+fn):
  l,h=m.bounds
  if min(h-[-217,290,-270])>0 and min(np.array([1,410,-130])-l)>0 and (np.max(m.extents)>=15 or fn!='10'):print(i,n[-30:],bounds(m.vertices))
