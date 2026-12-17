from analyze import *
def show(n):
 t=max(int(v.name)for v in Path(n).glob('[1-9]*') if (v/'phi').exists())
 a,u=calc(n,t)
 print(n,t,round(a['mean'],2))
 for X in (19,16,13,10,8,6,4):
  y,z=np.meshgrid(np.linspace(-18,18,145),np.linspace(.2,20.,117))
  k=u((np.full_like(y,X),y,z))
  p=np.maximum(-k[:,:,0],0.)**3
  def avg(g):return np.sum(g*p)/p.sum()
  v=np.linalg.norm(k,axis=2)
  m=np.unravel_index(v.argmax(),v.shape)
  print('x=',X,'peak',round(v[m],1),'at',round(y[m],1),round(z[m],1),'mean Y/Z',round(avg(y),1),round(avg(z),1),'u/v/w',np.array([avg(k[:,:,i])for i in range(3)]).round(1),'relative intersection',round(avg(z)-X*avg(k[:,:,2])/avg(k[:,:,0]),2))
for n in sys.argv[1:]:show(n)
