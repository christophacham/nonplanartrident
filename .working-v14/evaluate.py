from fit import *
def check():
 ms=pickle.load(open(base/'ms.pkl','rb'))
 q=complete()
 for state in ('Parked','Drop'):
  res=[]
  for j,m in enumerate(ms):
   a,b=m.bounds
   if state=='Drop':
    if j in [14,15,16]:a=a-[0,0,13]
    if 11<=j<=13:a=a-[0,0,13];b=b+[1.6,0,0]
   for key,h in S.H.items():
    datum=S.datum if state=='Parked' else np.array([-319.5,30.95,-204.809])
    if (h.bounds[0]+datum>b+4).any() or h.bounds[1,2]+datum[2]<a[2]-4:continue
    x,y=h.triangles.min(1)+datum,h.triangles.max(1)+datum
    y=y+([250,250,0] if state=='Parked' else [0,0,0])
    dd=np.linalg.norm(np.maximum(0,np.maximum(x-b,a-y)),axis=1)
    md=dd.min()
    if md<1.7:
     ix=dd<1.7
     f,g=m.triangles.min(1),m.triangles.max(1)
     if state=='Drop' and j in [14,15,16]:f=f-[0,0,13]
     if state=='Drop' and 11<=j<=13:f=f-[0,0,13];g=g+[1.6,0,0]
     p,t=x[ix],y[ix];rr=(g>=p.min(0)-1.7).all(1)&(f<=t.max(0)+1.7).all(1)
     f,g=f[rr],g[rr]
     md=1.7
     if len(f)>0:
      md=1.7
      for z in range(0,len(p),20):
       ds=np.maximum(0,np.maximum(p[z:z+20,None]-g,f-t[z:z+20,None]))
       md=min(md,np.min(np.linalg.norm(ds,axis=-1)))
    res.append((float(round(md,3)),j,key))
  print(state,sorted(res)[:8],flush=True)
 test(slideUnit(0))
 test(slideUnit(6.5))
if __name__=='__main__':check()
