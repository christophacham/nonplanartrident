from study import *
import ctypes as ct,csv
arr=np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')
s=(root/'check.py').read_text()
exec(s[s.index('cc='):s.index('def mesh(')].replace("Path('bvh.so')","(root/'bvh.so')").replace("root=Path('../..')",""))
rec=pickle.load(open('inner.pkl','rb'))
tree=Tree({k:(v,f)for k,v,f,c in rec})
def run(x,xy):
 cp=poles(x,xy);p=M@cp
 centers,rots=clipFrames(p,cp,x)
 return [tree.gap(a,r,12)for a,r in zip([*p,centers],[10.5,3.5,2.5,21])]
with open(out.parent/'Internal cameras'/'Service loop.csv','w')as f:
 w=csv.writer(f);w.writerow(['X','Y','CPAP mm','lead mm','PTFE mm','clip mm','closest part'])
 for dataset in ['raster3','usable3','upper3']:
  d=np.load(root/(dataset+'.npz'));best=[(12,'limit',0)]*4
  for x,xy in zip(d['x'],d['xy']):
   result=run(x,xy);best=[min(a,b) for a,b in zip(best,result)]
   if dataset=='raster3':w.writerow([*xy,*[round(t[0],3)for t in result],min(result)[1]])
  print(dataset,len(d['xy']),best,flush=True)
