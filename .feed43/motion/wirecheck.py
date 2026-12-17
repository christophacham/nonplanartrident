from check import *
body=pickle.load(open('obs.pkl','rb'))
w=Tree(body[3])
clips=[v[np.unique(np.round(v/.63).astype(int),axis=0,return_index=True)[1]]for v,f in body[4:]]
def extra(a):
 n,i,loc,x=a
 cp=poles(x,loc);p=M@cp;off=np.r_[loc-[125.,122.451],0.]
 centers,rots=clipFrames(p,cp,x)
 rms=np.vstack([clips[int(j>=4)]@R.T+c for j,(c,R)in enumerate(zip(centers,rots))])
 gaps=[w.gap(m[::2]-off,r,7.)[0] for m,r in zip(p,[9.5,3,2])]+[w.gap(rms-off,0.,4.)[0]]
 return gaps
for name in ['usable2','all2','upper2','raster2']:
 with mp.Pool(2) as pl:
  d=np.array(pl.map(extra,series(name),chunksize=8));np.save(name+'W.npy',d);print(name,d.min(0),flush=True)
