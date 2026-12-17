from go import *
if __name__=='__main__':
 t=time.time()
 with mp.Pool(3) as pool:
  for k,L,m,s in pool.imap(run,[(k,465,int(sys.argv[1]))for k in np.load('bad.npy')]):
   print(k,m,s.round(2).tolist(),flush=True)
