from basecheck import *
A=np.load('../../../.working-bed-frame/frames.npz')
R,O,H=[A[k]for k in ['R','O','hh']]
def sample(m,a,ii,xyz=None):
 p=wrap(m);g=[]
 for i in ii:
  trsf(p,R[i],O[i]-[0,0,H[i,2]]+(0 if xyz is None else R[i]@xyz))
  g.append(fcl.distance(p,a,fcl.DistanceRequest(),fcl.DistanceResult()))
 return np.array(g)
if __name__=='__main__':
 h=pieces();arm=wrap(tm.util.concatenate(h['rear']))
 offset=np.arange(0,360,6)
 for d in [6,7.4,8.4,9.4,10.4]:
  for y in [290.5,292,294,296.5]:
   gaps=[]
   for x in [-169.4,-165.4,-161.4,-157.4,-153.4]:
    u=tm.creation.box([17.2,20.,22.])
    g=sample(u,arm,10441+offset,[x,y,-296.-d])
    gaps.append(round(min(g),2))
   print(d,y,gaps,flush=True)
