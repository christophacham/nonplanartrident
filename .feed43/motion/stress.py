from guarded import *
from sweep import buildpath
from review import assess,setup
# Close-pass audit at 2.5 mm. Retain the previous fit and bias toward it on every step.
def test(y):
 v=np.load('upper3.npz');j=101*((y-210)//5)+50;x=v['x'][j]; prev=v['xy'][j];out=[];polys=[]
 for i,loc in enumerate(buildpath([[250,y],[0,y]],2.5)):
  if i:
   cur=shift(x,prev,loc)
   cur=opt(loc,cur,L=L0-correct(cur,loc),stages=[(27,44,45,58,86),(245,390,445,650,123)],rads=[39.5,18.4,27.])
   x=opt(loc,cur,L=L0-correct(cur,loc),stages=[(1200,1800,37000,9000,102)],rads=[39.5,18.4,27.])
  row,alerts=assess(('reverse',i,loc,x));out.append(row);polys.append(x)
  prev=loc
  if alerts:print(y,i,loc[0],alerts,flush=True)
 return np.array(out),np.array(polys)
if __name__=='__main__':
 setup()
 with mp.Pool(3)as pool:
  vals=pool.map(test,range(210,251,5))
 d,x=map(np.concatenate,zip(*vals))
 np.savez('return.npz',xy=d[:,:2],x=x)
 np.savetxt('return.csv',d,delimiter=',',fmt='%.5f',header=open('usable3.csv').readline().strip(),comments='')
 print('contacts', (d[:,23:].min(1)<0).sum(),flush=True)
