from checkmm import *
h=pieces()
rear=wrap(tm.util.concatenate(h['rear']))
p=np.load('../.working-bed-frame/frames.npz')
for j,(n,g,c) in enumerate(assembly()):
 m=wrap(mesh(g));i=10522;trsf(m,p['R'][i],p['O'][i]-[0,0,p['hh'][i,2]])
 q=dist(m,rear)
 if q[0]<5:print(n,q)
