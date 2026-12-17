from test import *
from clearance import exportmesh,manifest
if __name__=='__main__':
 L=group()
 A,H=sweep(5,1)
 R,O,Z,S=solve(P,D,A,H)
 cand={}
 for tag,i in [('parts',j) for j in [1,2,18,19,20,21,22,23,28,29,44,45,46,58,59,60,67,68,69,70,71,72,73,74,75]]+[('context',j) for j in [2,3,4,5,6,8,9,10,14,15,16,17]]:
  for k in range(len(manifest[tag][i]['occurrences'])):
   m=exportmesh(tag,i,k).apply_translation([-195,-155.8,362.45])
   if m.bounds[0,0]<-160 and m.bounds[1,0]>-174 and m.bounds[1,1]>-65 and m.bounds[0,1]<-62:
    print(tag,i,m.bounds,flush=True)
    cand[i]=wrap(m)
 for k in [0,2,5,9,10,15,28]:
  ob=wrap(asmesh(L[0][k][1])); res=[]
  for j in np.where((A>20)&(H>=90)&(H<=230))[0]:
   setat(ob,R[j],O[j]+[0,0,LEVEL])
   if any(hit(ob,f) for f in cand.values()):res.append((A[j],H[j]))
  print(k,len(res),res[:1],res[-1:],flush=True)
