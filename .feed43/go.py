from flex import *
import multiprocessing as mp,time,sys
def run(arg):
 k,L,mode=arg
 q,s=trial(k,L,30,mode)
 np.savez('t/%s_%s_%s.npz'%(k,L,mode),q=q,s=s)
 return k,L,mode,s
if __name__=='__main__':
 t=time.time()
 jobs=[(k,int(sys.argv[1]),int(sys.argv[2])) for k in ([-1,0,10,110,120,60,55,65,5,115] if len(sys.argv)>3 else range(-1,121))]
 with mp.Pool(3) as pool:
  for k,L,m,s in pool.imap(run,jobs):
   print(k,L,m,s.round(2).tolist(),round(time.time()-t,1),flush=True)
