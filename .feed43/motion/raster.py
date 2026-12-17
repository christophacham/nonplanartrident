from sweep import *
def row(j):
 y=j*5.;xx=np.arange(51)*5.
 if j%2:xx=xx[::-1]
 startj=(11*int(xx[0]/25)+round(y/25)+1)
 xy=np.column_stack([xx,np.full(len(xx),y)])
 start=opt(xy[0],shift(grid[startj],table[startj,1:3],xy[0]))
 return np.array(xy),route(xy,start,stages=[(6,15,10,10,65),(100,140,180,210,85),(250,350,680,610,100)])
grid=np.load('fixedfull.npy')
if __name__=='__main__':
 with mp.Pool(3)as pool:
  g=list(pool.imap(row,range(51)))
 xy,x=map(np.concatenate,zip(*g));np.savez('raster.npz',xy=xy,x=x);report(xy,x)
