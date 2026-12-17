from guarded import *
from review import assess,setup,series
def checkrow(job):
 label,i,loc,x=job
 z=work((loc,x))
 row,a=assess((label,i,loc,z))
 return z,row,a
if __name__=='__main__':
 setup()
 rows=[];xs=[]
 with mp.Pool(3)as pool:
  for j,(x,r,a) in enumerate(pool.imap(checkrow,series('mid'),chunksize=4)):
   if a or max(abs(r[2:5]))>.02:print(j,r[:5].round(3),a,flush=True)
   rows.append(r);xs.append(x)
 np.savetxt('midfit.csv',rows,delimiter=',',fmt='%.5f',header=open('usable3.csv').readline().strip(),comments='')
 np.savez('midfit.npz',xy=np.array(rows)[:,:2],x=xs)
