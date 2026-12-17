from screen import *
c,h=pickle.load(open('check.p','rb'))
for j in [4,56,101,100]:
 m=h[j];print(j)
 for x,z in [(16.13,71.057),(16.135,19.445)]:
  for r in [1.86,2.9,3.35,3.8,4.2,4.6]:
   v=m.vertices
   pts=v[np.hypot(v[:,0]-x,v[:,2]-z)<r]
   if len(pts):print(x,z,r,pts[:,1].min().round(3),pts[:,1].max().round(3))
for i in [4,56,101,100,90]:
 m=h[i]; print(i,m.bounds.ravel().round(4))
