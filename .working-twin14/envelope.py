from inspectfit import *
def lowerbounds(park=True):
 # Each moving triangle is enclosed in its own axis-aligned box, extended over full print area.
 # Compare against every fixed body box. Refine the nearest pairs using dock triangle boxes.
 print('parked',park)
 result=[]
 for j,m in enumerate(geos(13 if park else 0,True)):
  i,jj=m.bounds
  if not park:
   if 13<=j<=16:jj=jj+[0,0,13]
   if 10<=j<=12:jj=jj+[2,0,15]
   if 17<=j<=18:jj=jj+[0,0,13]
  for k,h in S.H.items():
   if not park and k=='H50' and j==14:continue
   datum=S.datum if park else home
   if np.any(h.bounds[0]+datum>jj+3) or h.bounds[1,2]+datum[2]<i[2]-3:continue
   a,b=h.triangles.min(1)+datum,h.triangles.max(1)+datum
   b=b+[250,250,0]
   ds=np.linalg.norm(np.maximum(0,np.maximum(a-jj,i-b)),axis=1)
   mn=ds.min()
   if mn<1.8 and (park or j not in range(10,13)):
    f=m.triangles.min(1);g=m.triangles.max(1)
    if not park and 13<=j<=18:g=g+[0,0,13]
    sel0=ds<1.8
    q,w=a[sel0],b[sel0]
    keep=(g>=q.min(0)-1.81).all(1)&(f<=w.max(0)+1.81).all(1)
    f,g=f[keep],g[keep]
    mn=1.8
    if len(f):
     for z in range(0,len(q),24):
      diff=np.maximum(0,np.maximum(q[z:z+24,None]-g,f-w[z:z+24,None]))
      mn=min(mn,np.min(np.linalg.norm(diff,axis=-1)))
   result.append((round(float(mn),4),j,k))
 print(sorted(result)[:10])
lowerbounds(True);lowerbounds(False)
