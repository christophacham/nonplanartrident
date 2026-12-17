from receiver import *
def overlaps(g,verbose=True):
 a=[(k+':'+str(j)+' '+n,s)for k,d in g.items()for j,(n,c,s) in enumerate(d.cad)]
 bounds=np.array([cqbox(v) for n,v in a]);pairs=[]
 for i,j in combinations(range(len(a)),2):
  if np.min(np.minimum(bounds[i,1],bounds[j,1])-np.maximum(bounds[i,0],bounds[j,0]))<.0001:continue
  n,c=a[i];m,d=a[j]
  if 'heat-set' in m and 'Arc' in n:continue
  if 'Arc' in n and 'Arc' in m:continue
  v=c.intersect(d).Volume()
  if abs(v)>.00002:
   if verbose:print(n,'vs',m,round(v,4),flush=True)
   pairs.append((n,m,v))
 return pairs
if __name__=='__main__':
 p=head('I')
 overlaps(p)
 print('latch only',flush=True)
 for j in [2.9,5.8,8.7,11.6]:
  e=catches()
  for i in [0,3]:
   s=-1 if i==0 else 1
   n,c,g=e.cad[i];e.cad[i]=n,c,g.rotate((s*19.35,19.7,0),(s*19.35,19.7,1),s*j)
  print(j,flush=True)
  q=Group()
  q.cad=p['Seat'].cad[-1:]+[v for v in p['Outlets'].cad if 'Arc' in v[0]]
  overlaps({'brace':q,'jaws':e})
