from choose import *
def disc(p,rad,L):
 d=np.array(p)/np.linalg.norm(p);return tm.creation.cylinder(radius=rad,segment=np.array([O+p,O+p+d*L]),sections=24)
def fits():
 c=cmap({'cam':mcam})
 for diameter in [8,4,3.5]:
  res=[]
  for x in [6.5,7,7.5,8,8.5,9,10,11,12]:
   for y in [11,12,13,14,15,16,17,18,19,20,21,22]:
    for h in [10,11,12,13,14,15,16,17,18]:
     p=[x,-y,h];r=disc(p,diameter/2,5 if diameter==8 else 3)
     if margin(r)<.8 or c.min_distance_single(r)<.5:continue
     gap,part=check(r)
     if gap>.45:res.append([round(min(gap,margin(r),c.min_distance_single(r)),2),p,part])
  print(diameter,sorted(res,reverse=True)[:6],flush=True)
if __name__=='__main__':fits()
