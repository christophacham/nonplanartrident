from mount import *
for n in (20,27):
 g=at(n)
 print(n,box(g));m=mm(g,.02,.20)
 for z in [66.1,67,68,68.5,69.5,70.5,71,74]:
  print(z,' '.join(str(q.round(2))for q in sections(m,z)if np.linalg.norm(q[:2])<12)[:226])
 for p in [1,4,7,10]:
  print(p,[z for z in range(65,81) if g.isInside((p,0,z))])
