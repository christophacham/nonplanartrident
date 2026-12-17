from sweep import *
def upper(j):
 a=np.load('all.npz')
 xy=a['xy'];xs=a['x']
 start=np.where((xy[:,0]==0)&(xy[:,1]==j))[0][0]
 q=xs[start];moving=buildpath([[0,j],[250,j],[0,j]],5)
 return moving,route(moving,start=q,stages=[(10,23,18,18,95),(112,195,162,242,112),(275,380,680,630,155)])
if __name__=='__main__':
 with mp.Pool(3)as pl:
  series=pl.map(upper,range(210,251,5))
 pts,x=map(np.concatenate,zip(*series));np.savez('upper.npz',xy=pts,x=x);report(pts,x)
