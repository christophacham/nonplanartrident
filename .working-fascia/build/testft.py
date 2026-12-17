from revise import *
for n,t in [(-1,loadb('../flush/foot14')),(1,loadb('../flush/foot9'))]:
 for k in [box(164.83,171.17,-3.17,3.17,-537,-523),box(164.8,171.2,-4,4.1,-537,-522.99),drill(168,0,-538,-522.99,3.04),drill(168,0,-538,-523,3.26),box(164.8,171.2,-4,4,-537,-523),drill(168,0,-530,-522.99,3.16)]:
  q=t.cut(k if n==1 else k.mirror('YZ'))
  print(n,q.isValid(),len(q.Solids()),q.Volume())
