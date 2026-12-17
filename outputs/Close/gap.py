from test import *
# Local study in the coordinates of the slide. Ball offsets and orientation are obtained from the same 3-point constraint.
G=asmesh(endcap());M=wrap(G);b=obj(base()[:10]); q=obj(base()[11::2])
for k in [0,1,2]:
 u=wrap(asmesh(place(endcap(),k)));p=wrap(asmesh(place(one(cq.importers.importStep(f'Parts/A{k}.step').val()),k)))
 def closest(v,w):
  setat(w,r,o-[0,0,z[k]])
  return gap(v,w)
 g=[(1e8,0)]*3
 for d in np.arange(0,360,.5):
  r,o,z,s=poses(30,d)
  for i,(l,t) in enumerate([(u,b),(p,b),(p,q)]):
   a=closest(l,t)
   if g[i][0]>a:g[i]=(a,d)
 print(k,g,flush=True)
