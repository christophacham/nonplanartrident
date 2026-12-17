from parts import *
from itertools import combinations
E=cq.Shape.importBrep('../.work-head-select/cache/e20.brep')
for i,(n,g,c) in enumerate(read(out/'M3 audit/42B Braided umbilical/42B Dual 4010 - braid and guides.step')):
 if i<3:
  print(n,bb(g).round(2).flatten(),sum(x.Volume()for x in g.intersect(E).Solids()))
import pickle
s=pickle.load(open('../.working-arms/truss/install/main.pkl','rb'))[0]
for i,(j,m,n,b)in s.items():
 if 'T-nut' in n[-1] and b[0]>-170 and b[1]>345 and b[2]>-194 and b[2]<-120:print(i,n[-1],b.round(1))
