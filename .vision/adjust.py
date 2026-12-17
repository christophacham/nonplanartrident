exec(open('mvcheck.py').read().split('with open(out')[0])
sets=[]
for dataset in ['raster3','usable3','upper3']:
 d=np.load(root/(dataset+'.npz'))
 mask=np.s_[:]
 for x,xy in zip(d['x'],d['xy']):
  cp=poles(x,xy);p=M@cp;cc1,rot=clipFrames(p,cp,x)
  for a,r in zip([*p,cc1],[10.5,3.5,2.5,21]):
   q=a[(a[:,0]<-340)&(a[:,1]<175)&(a[:,2]>-110)]
   if len(q):sets.append(np.c_[q,np.full(len(q),r)])
V=np.vstack(sets);print(len(V))
for pref in ['A','L1']:
 cloud=Tree({k:(v,f)for k,v,f,c in rec if k.startswith(pref)})
 for y in (33,38,45,60,70,75,80,88,100,105,111,115,130):
  delta=np.array([0,y-(105 if pref=='A' else 48),0]);g,name,ii=cloud.gap(V[:,:3]-delta,V[:,3],18)
  print(pref,y,round(g,2),name,V[ii].round(1),flush=True)
