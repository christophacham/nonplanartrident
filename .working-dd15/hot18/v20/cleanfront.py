from crop import *
def b(xh,lo,hi,y=-31,Y=-12):
 return clip(x0-xh,x0+xh,y,Y,lo,hi)
def build(h):
 # Shift the complete V17 intake and fan cradle together. Keep both pairs of screw seats and the skirt.
 lo=21.50;hi=49.94;w=12.99
 def zone(low,up):return b(w,low,up).fuse(b(13.95,25.3,up-4,-31,-27.88)).clean()
 insert=old.intersect(zone(lo,hi)).translate((0,0,h))
 upper=hi+h if h==6 else 70.15
 cover=old.cut(zone(lo,upper))
 fill=b(w,lo,lo+h,-29.40277112,-26.70277).fuse(b(13.95,25.3,25.3+h,-29.40277112,-27.88).cut(b(w,lo+h,upper))).clean()
 pieces=[insert]
 if h==20:pieces+=[b(13.95,hi-4+h,upper-4,-29.40277112,-27.88)]
 if h==20:
  plug=old.intersect(b(7.35,58.85,70.15,-31,-25)).translate((0,0,-33.10))
  fill=fill.cut(b(7.35,25.75,37.05));pieces.extend([plug,b(w,hi+h,upper,-29.40277112,-26.603)])
 g=cover.fuse(fill,*pieces,tol=.000002)
 print('joined',len(g.Solids()),g.isValid(),g.Volume(),flush=True)
 for i in g.Solids():print(i.Volume(),box(i).round(2),flush=True)
 assert len(g.Solids())==1 and g.isValid()
 g=g.Solids()[0];g.exportBrep('final'+str(h)+'.brep');g.exportStl('final'+str(h)+'.stl',tolerance=.01,angularTolerance=.12,relative=False)
 for rhs in ['../stock32','../stock33','../upper1','../upper4','../upper0','../upper3']:
  rh=rd(rhs) if 'upper' not in rhs else rd('../'+rhs)
  rh=rh.translate((0,0,h)) if 'stock' in rhs else rh
  print(rhs,g.intersect(rh,tol=.000005).Volume(),flush=True)
if __name__=='__main__':build(int(sys.argv[1]))
