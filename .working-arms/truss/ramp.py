from arch import *
def crown(g,r):
 slots=[]
 for s in [-1,1]:
  for z in [-17.,-1.]:
   x,y=(-114.2+s*7.5,-20.0003) if r else tolocal(-75+s*7.5,-50.8)
   u,v=(0,-1) if r else (S,C)
   plane=cq.Plane((x+7*u,y+7*v,z),xDir=(-v,u,0),normal=(u,v,0))
   if s<0:
    # The outside screw is near the end of the pad. Rise toward the open end,
    # starting at the inboard wall. Keep the first 7 mm of the seating pad intact.
    out=-1 if r else 1
    profile=[(out*a,b) for a,b in [(-2.40,1.5),(5.,1.5),(5.,9.48),(-2.40,2.08)]]
   else:
    profile=[(-2.40,1.5),(2.40,1.5),(2.40,2.08),(.52,3.96),(-.52,3.96),(-2.40,2.08)]
   slots.append(cq.Workplane(plane).polyline(profile).close().extrude(64).val())
 return one(g.cut(*slots))
def trial(name,r):
 g=cq.Shape.importBrep(f'H{2*int(r)}.brep')
 return crown(g,r)
if __name__=='__main__':make('M',trial)
