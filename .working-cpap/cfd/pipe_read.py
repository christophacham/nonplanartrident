from analysis import *
def pipe(name,t=None):
 q=Path(name);d=np.load(q/'data.npz');n=int(d['nr']);vel=float(d['vel']);x=mid(d['x'])
 if t is None:t=max([int(z.name) for z in q.glob('[1-9]*') if (z/'phi').exists()])
 folder=q/str(t)
 u=read((folder/'U').read_bytes()).reshape(-1,n,3);p=read((folder/'p').read_bytes()).reshape(-1,n)*1.2
 phi=(folder/'phi').read_bytes()
 qout=read(phi,b'outlet').sum()
 qin=.5*.0075**2*vel*np.sin(np.deg2rad(5))
 pt=p+.6*(u*u).sum(2)
 weights=(np.arange(n)+.5)
 pmean=np.average(p,axis=1,weights=weights)
 tmean=(pt*u[:,:,0]*weights).sum(1)/(u[:,:,0]*weights).sum(1)
 sel=(x>.14)&(x<.65);s,b=np.polyfit(x[sel],tmean[sel],1)
 dp=-s*.706466
 err=np.std(tmean[sel]-s*x[sel]-b)
 f=dp/.706466*.015/(.6*vel**2)
 return dict(case=name,step=t,flow=float(d['q']),wave=float(d['delta']),DP=dp,darcy=f,imbalance=(qout/qin-1)*100,stdPa=err,check=tmean[0]-tmean[-1],peak=u.max())
names=['w60','w110','w160','smooth110','rib110','finepipe']
if __name__=='__main__':
 for n in names:
  try:print(n,{k:round(float(v),4) for k,v in pipe(n).items() if k!='case'})
  except Exception as e:print(e)
