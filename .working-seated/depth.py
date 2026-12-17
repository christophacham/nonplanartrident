from setup import *
def sections(k,nu=2.5):
 o=R[k];p=detailed(o,.45);a=np.cumsum(np.r_[0,np.linalg.norm(np.diff(p,axis=0),axis=1)]);d=-508-p[:,2]-o['diameter']/2; b=(d>nu)&(p[:,1]>20)&(p[:,2]<-508)
 L=np.nonzero(b)[0];l=[]
 if not len(L):return l
 for s in np.split(L,np.where(np.diff(L)>1)[0]+1):
  i=s[0];j=s[-1];l.append((a[i],a[j],d[s].mean(),p[i],p[j]))
 return l
if __name__=='__main__':
 init(sys.argv[1])
 for k,o in R.items():
  z=sections(k,float(sys.argv[2]))
  show=['%d (%d) %d/%d-%d/%d%s'%(b-a,c,-p[0],p[1],-q[0],q[1],(' end' if a<1 or b>o['length']-1 else ''))for a,b,c,p,q in z if b-a>float(sys.argv[3])]
  if show: print(k,'%d'%o['length'],' | '.join(show))
