from zone import *
from scipy.spatial import cKDTree
def models(i,h=30,width=16,th=8,gap=1):
 p=[[-400,0,-340],[10,0,-340],[-185,390,-340]][i]
 S=-1 if i==0 else 1
 def loc(a):return np.array(p)+np.array([a*S,0,0])
 # 2mm plate then 2 mm stripe; active 300, LED omitted on CPAP
 carrier=box(loc(1),[2,14,300])
 tape=box(loc(3),[2,10,300])
 r=loc(4+gap+th/2);r[2]=-349
 return carrier,tape,box(r,[th,width,h]),box(r-[0,0,10],[th,width,h+200])
if __name__=='__main__':
 for i in range(3):
  print('station',i)
  for dims in [(30,16,8),(50,20,12)]:
   ba,tape,reader,swept=models(i,*dims)
   for nm,x in zip(['backer','tape','reader','sweep'],[ba,tape,reader,swept]):
    print(nm, x.bounds.flatten(),[(round(d,3),n[:27])for d,n in [J.min_distance_single(x,return_name=True),U.min_distance_single(x,return_name=True)]])
    if nm!='reader' and J.in_collision_single(x):print('contact',J.in_collision_single(x,return_names=True)[1])
 # XY locations and Z extremes in every heading at all chosen tilts
 for a0 in [0,10,15,20,25,30]:
  listP=[pose(a0,i,0) for i in range(360)]
  arr=np.array([z for c,R,z in listP])
  print(a0,arr.min(0),arr.max(0))
