from analysis import *
import csv
p=Path('Manifold')
a=np.load(p/'mesh.npz');f=a['fluid'];xyz=np.argwhere(f);xs,ys,zs=map(mid,(a['x'],a['y'],a['z']))
x=xs[xyz[:,0]]; y=ys[xyz[:,1]]; z=zs[xyz[:,2]]
ix=np.load(p/'index.npz');A,B=ix['left'],ix['right']
def calculate(t):
 n=p/str(t)
 U=read((n/'U').read_bytes());P=read((n/'p').read_bytes())*1.2
 pt=P+.6*(U**2).sum(1)
 data=(n/'phi').read_bytes();q=read(data)
 def at(ind):
  w=-q[ind]
  return w.sum()*6.e4,(w*.5*(pt[A[ind]]+pt[B[ind]])).sum()/w.sum()
 qt,q0=at((y[A]<44.5)&(y[B]>=44.5))
 outlets=(z[A]<100.6)&(z[B]>=100.6)
 ql,pl=at(outlets&(x[A]<0));qr,pr=at(outlets&(x[A]>0))
 qout=read(data,b'outlet').sum()*60000
 return [t,len(P),qt,qout,ql,qr,q0,pl,pr,q0-(pl*ql+pr*qr)/(ql+qr)]
rows=[]
for t in sorted([int(a.name) for a in p.glob('[1-9]*') if (a/'phi').exists()]):
 r=calculate(t);print(t,np.round(r,3));rows.append(r)
with open('../../outputs/R2 250/ALPS cooling/Manifold.csv','w')as fp:
 w=csv.writer(fp);w.writerow(['Iteration','Cells','At inlet L/min','Overall net outlet L/min','Left L/min','Right L/min','Inlet total Pa','Left total Pa','Right total Pa','Mean loss Pa']);w.writerows(rows)
