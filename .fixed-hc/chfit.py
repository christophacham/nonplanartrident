from old import *
chList=[4,5,8,9,10,11,12,13,14,15,*range(23,29),31,32,35,36,37,38,*range(41,47),82,83,84,85,88,96,97]
head=[0,1,2,4,5,6,8,*range(29,53),56,*range(90,95),*range(100,119)]
def ch(i):return rd('ch'+str(i)).translate((.004,87.2707,6.44625))
def pairs(left,right):
 for k,a in left.items():
  for j,b in right.items():
   u=chk(a,b)
   if u>.0005:print(k,j,round(u,4),flush=True)
if __name__=='__main__':
 print('ch-head')
 pairs({i:ch(i)for i in chList},{j:cand(j)for j in head})
 print('ch-ch')
 for k,i in enumerate(chList):
  if i not in [96,97,88]:continue
  pairs({i:ch(i)},{j:ch(j)for j in chList[:k] if j not in [4,5,8,9,10,11,12,13,14,15]})
