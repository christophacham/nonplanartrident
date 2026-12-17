exec(open('test.py').read().split('for v in')[0])
from scipy.optimize import minimize
from scipy.special import comb
def b(n):
 j=np.arange(n+1);u=np.linspace(0,1,101)[:,None];return comb(n,j)*u**j*(1-u)**(n-j)
t=.82*pi;v=np.array([-cos(t),sin(t),0]);tree=cKDTree(c)
def pts(x):
 a,g,h,i,j,k,l,m,n,o,u,r1,s1=x
 return [B,B+Z*a,[-217,154,g],[-248,h,i],P(0)+X*j,P(0)],[P(t),P(t)+v*k,[-259,l,m],[-211,n,o],A+V*u,A]
def loss(x,show=False):
 total=0;L=r.r*t
 for ctrl in pts(x):
  q=b(5)@ctrl;d=5*b(4)@np.diff(ctrl,axis=0);e=20*b(3)@np.diff(ctrl,2,axis=0)
  cur=norm(np.cross(d,e),axis=1)/norm(d,axis=1)**3
  gap=tree.query(q)[0];L+=norm(np.diff(q,axis=0),axis=1).sum()
  total+=np.sum(cur**2)+1e3*np.sum(np.maximum(cur-1/30,0)**2)+np.sum(np.maximum(8.6-gap,0)**2)+np.sum(np.maximum(q[:,2]+26,0)**2)
  if show:print('r',1/cur.max(),'gap',gap.min(),'top',q[:,2].max())
 if show:print(L)
 return total+(L-464.93)**2*.1
x=minimize(loss,[30,-18,180,-30,30,35,340,-64,349,-88,30,0,0],method='L-BFGS-B',bounds=[(15,48),(-32,7),(150,219),(-55,-15),(15,55),(14,50),(318,375),(-90,-38),(307,360),(-110,-68),(22,55),(0,0),(0,0)],options={'maxiter':205}).x
loss(x,True);print(x);np.save('fit',x)
