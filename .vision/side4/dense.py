from base import *
exec("g="+Path('side4/views.py').read_text().split('def checkray():\n g=')[1].split(' p,r,lim')[0].replace('\n ','\n'))
for x in [30,32,40]:
 for y in [285,295,310,325,340,350,360]:
  for z in [-199,-200,-201,-202,-203]:
   p,r,lim=project(*eye(x,y,z,-90-np.degrees(np.arctan2(y-155,195+x)),3,3.4));P=np.broadcast_to(p,t.shape);v=t-P;pr=v@r.T
   ok=np.all(abs(pr[:,:2])<pr[:,2:]*lim,1)
   for k,u in [('fixed',0),('beam',by),('head',d),('kit',0)]:ok&=cast(ray.static[k],P-u,v)['tfar']>.99999
   print(sum(ok),x,y,z)
