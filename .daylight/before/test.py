from base import *
import json
w=Path('../.daylight')
st=json.load(open(w/'stations.json'))|json.load(open(w/'options.json'))
pcb=json.load(open(w/'pcb.json'))
keys=['Wing-414-54','Spool side','Visor','Front','Brow','Bridge','L window','R window','L top','R top','Deck','L tail','R tail']
grid=np.mgrid[-320:-69:10,30.8:281:10].reshape(2,-1).T
def data(k):
 c,a,n,t=st[k];l=np.array([np.array(c)+np.array(a)*x+np.array(n)*.5 for x,y in pcb['270']['LED']])
 return l,n
if __name__=='__main__':
 for k in keys:
  l,n=data(k);print(k,end=' ')
  for p,r,b in camlist:
   v=(l-p)@r.T;print(sum(np.all(abs(v[:,:2])<v[:,2:3]*b,1)&staticclear(np.broadcast_to(p,l.shape),l-p)&((p-l)@n>0)),end=' ')
  print()
 for level in [-205.65,-285]:
  q=np.c_[grid,np.full(len(grid),level)]
  L=np.vstack([data(k)[0] for k in keys]);N=np.repeat([data(k)[1]for k in keys],18,0)
  P=np.repeat(L,len(q),0);V=np.tile(q,(len(L),1))-P;d=norm(V,axis=1)
  wt=staticclear(P,V)*np.maximum(0,(V*np.repeat(N,len(q),0)).sum(1))*np.maximum(0,-V[:,2])*250**2/d**4
  arr=[]
  for xy in np.array([[x,y] for x in [5,65,125,185,245] for y in [5,65,125,185,245]]):
   dl,db=headset(xy,'4010')
   arr.append((wt*visible(beam,P,V,db)*visible(headsGeo['4010'],P,V,dl)).reshape(len(keys),18,-1).sum(1))
  arr=np.array(arr)
  for group in [[0,1],[1,2],[0,1,2],[0,1,4],[3],[4],[5],[6,7],[8,9],[11,12],[1,2,6,7]]:
   m=arr[:,group].sum(1);print(level,group,np.round([m.mean(),np.percentile(m,10),np.mean(m<.001)*100,np.mean(m==0,1).max()*100],2),flush=True)
  np.save(w/('photo'+str(level)),arr)
