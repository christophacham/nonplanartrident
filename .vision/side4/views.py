from base import *
G=pickle.load(open('side4/G.pkl','rb'))
kit(G)
eyeG=eye(32,360,-203,-132,3,3.4)
ray.init(np.array([125,125]))
views=[([350,114,-98],[47,387,-216],52),([320,496,-94],[57,388,-224],43),([-118,154,-175],[53,317,-207],45),([270,180,-200],[42,388,-213],48),([740,-510,336],[-153,172,-246],40),([440,128,-137],[0,319,-225],50)]
for i,view in enumerate(views):render(view,500,340).save('side4/look%d.jpg'%i)
def checkray():
 g=np.mgrid[0:251:5,0:251:5].T.reshape(-1,2)
 g=g[(g[:,0]>=16)|(g[:,1]>=25)]
 t=np.c_[g+[-320.004,30.8],np.full(len(g),-205.7)]
 d=np.c_[g-[125,122.451],np.zeros(len(g))];by=d*[0,1,0]
 p,r,lim=project(*eyeG);P=np.broadcast_to(p,t.shape);v=t-P;pr=v@r.T
 ok=np.all(abs(pr[:,:2])<pr[:,2:]*lim,1)
 for k,u in [('fixed',0),('beam',by),('head',d),('kit',0)]:
  ok&=cast(ray.static[k],P-u,v)['tfar']>.99999;print(k,sum(ok),len(g),flush=True)
 print('blind spots',g[~ok][:8],flush=True)
 np.savetxt(out/'Tip visibility.csv',np.c_[g,ok],fmt='%d',delimiter=',',header='X,Y,Visible',comments='')
checkray()
for i,xy in enumerate([[125,125],[250,250],[75,50],[200,125]]):
 ray.init(np.array(xy));render(eyeG,640,360).save('side4/see%d.jpg'%i)
exec(Path('renderprint.py').read_text().split('data=')[1].split('a=Image.new')[0].replace("Path('internalstress.py')","data=Path('internalstress.py')"))
ray.render(eyeG,640,360).save('side4/block.jpg')
