from stats import *
lib2=ct.CDLL(str(Path('refine.so').resolve()))
energy2=lib2.solve;energy2.argtypes=energy.argtypes;energy2.restype=ct.c_double
opt.__globals__['energy']=energy2
def correct(x,l):
 cp=poles(x,l)
 d=norm(D1@cp,axis=2)
 leng=(d[:,0]+d[:,-1]+4*d[:,1::2].sum(1)+2*d[:,2:-1:2].sum(1))/90.
 return leng-np.array([seg(p)[-1] for p in M[::720//96]@cp]) if False else leng-np.array([seg(p)[-1] for p in sb(np.linspace(0,n,97))@cp])
def work(row):
 loc,x=row
 for stage in [[(100,145,180,280,135),(540,1000,2500,5200,160)],[(1250,1800,37000,9000,96)]]:
  x=opt(loc,x,L=L0-correct(x,loc),stages=stage,rads=[39.5,18.4,27.0])
 return x
if __name__=='__main__':
 with mp.Pool(3)as pl:
  for name in sys.argv[1:]:
   d=np.load(name+'.npz');xy=d['xy'];x=d['x'];items=[];t0=time.time()
   for i,out in enumerate(pl.imap(work,zip(xy,x),chunksize=6)):
    if i%250==0:print(name,i,round(time.time()-t0,1),flush=True)
    items.append(out)
   np.savez(name+'2.npz',xy=xy,x=items);report(xy,items)
