from base import *
def q(i):return rd(cp/f'31_{i}')
def front(i):return rd(cp/f'32_{i}')
def hc(i,z=-2.2,r=180):return rd(dd/'heatcore'/f'H{i}').translate((-95.98594,-8,25.4+z)).rotate((0,0,0),(0,0,1),r)
def cand(i):
 if i<90:return q(i)
 if i<100:return front(i-90)
 return rd('dd'+str(i-100))
def chk(a,b):
 v=box(a);u=box(b)
 if min(np.minimum(v[3:],u[3:])-np.maximum(v[:3],u[:3]))<=.00001:return 0
 return abs(a.intersect(b).Volume())
if __name__=='__main__':
 for i in [0,1,2,4,5,6,8,26,34,35,50,55,56,90,100,101,102,103]:
  a=cand(i);print(i,'tip',min((round(a.distance(hc(j)),2),j)for j in [18,19,13,5,8,1,11]) if i not in [55,26,34,35,50,56,102,103] else '-',flush=True)
