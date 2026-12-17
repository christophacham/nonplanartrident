from display import *
from tethers import _points
def dancer(i,x,y,z,active,slack_ref=490):
 # a moving U-loop adds twice its travel to the tether. Radii are conceptual.
 p=_points(i,x,y,z,active,.5)
 span=np.linalg.norm(np.diff(p,axis=0),axis=1).sum()
 d=206+(slack_ref-span)*.5
 X=tips[i]
 support=Group()
 for s in [-1,1]:
  support.cube('Slide rail',gray,(X+4.5+s*15,285,510),(4.5,238,8),1.4,'Y')
  support.cube('Slider block',red,(X+4.5+s*11.4,d,510),(5.3,25,12),1.5,'X')
  support.pin('Axle',steel,(X-8,d,510),(X+17,d,510),4)
 for xx,r in [(X,42.8),(X+9,42.4)]:
  def wheel(radius,x0,length,c):
   w=cq.Solid.makeCylinder(radius,length,(x0,d,510),(1,0,0))
   for i0 in range(6):
    u=i0*pi/3
    w=w.cut(cq.Solid.makeCylinder(9.,length+.2,(x0-.1,d+26*cos(u),510+26*sin(u)),(1,0,0)))
   w=w.cut(cq.Solid.makeCylinder(4.18,length+.2,(x0-.1,d,510),(1,0,0)))
   support.put('Return wheel',c,w)
  wheel(r,xx-3.3,6.6,dark)
  for offs in [-4.28,3.3]:wheel(46.6,xx+offs,.98,gray)
 for s in [-1,1]:
  support.pin('Hub',gold,(X+4.5+17*s,d,510),(X+4.5+19*s,d,510),5.4)
  support.cube('End clamp',gray,(X+4.5+s*15,173,488),(4,10,51),.8,'Z')
  support.cube('Upper bracket',gray,(X+4.5+s*15,171,534),(4,7,54),.88,'Z')
  support.cube('Anchor leg',dark,(X+4.5+s*12.6,161,555),(4.5,25,9),1,'Y')
  support.cube('Rear saddle',black,(X+4.5+s*15,395,511),(5.1,10.1,10),1.1)
 # At the comb the tube rolls towards the rear, turns over the slider and returns to a fixed feed point.
 def line(t):return np.array(t,float)
 lead=np.linspace([X,125,355],[X,125,420],15)[:-1,:]
 run1=[[X,170-45*cos(t),420+45*sin(t)]for t in np.linspace(0,pi/2,40)]
 run2=[[X,d+45*sin(t),510-45*cos(t)]for t in np.linspace(0,pi,85)]
 path=np.vstack([lead,run1,np.linspace(run1[-1],run2[0],40)[1:-1],run2,np.linspace(run2[-1],[X,151,555],40)[1:]])
 a=Group()
 a.wire('PTFE',teal,path,2.05,225)
 a.wire('Tool loom',wire,path+OFFSET,2.45,225)
 a.pin('Fixed sleeve',black,[X,145,555],[X,161,555],3.7)
 a.pin('Fixed sleeve',black,[X+9,145,555],[X+9,161,555],4.2)
 a.cube('Anchor',red,(X+4.5,151,555),(21,5,11),2)
 return {f'Guide {i}':group(support),f'Tether {i}':group(a)},span,d
def unit():
 # parking and active extremes shown on separate parallel tracks
 a,b,d=dancer(2,0,64,198,False)
 print('park',b,d)
 c,e,f=dancer(4,-125,30.8,0,True);print('diagonal',e,f)
 v={**a,**c}
 for k,j in [(a,'rest'),(c,'draw')]:
  dump('loop'+j,k,[1,-.26,.33],[0 if j=='rest' else 120,276,458],238,(1500,946))
 glb(v,out/'Optional slack take-up.glb')
if __name__=='__main__':unit()
