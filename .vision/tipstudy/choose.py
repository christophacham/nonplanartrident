from fit import *
pt=np.array([0,-16,10.5]);pcam=model(pt,[5.5,5.5,10]);mcam=model(pt,[7.1,7.1,11.2])
if __name__=='__main__':
 c=cmap({'Camera':mcam})
 for y,z in [(-19,14),(-18,13),(-18,12),(-19,13),(-20,12),(-20,13),(-20,14),(-21,13)]:
  for width in [8,3.5]:
   dp=[7.6 if width<4 else 7.9,y,z]
   q=model(dp,[width,2.6 if width<4 else width,2.2 if width<4 else 4])
   print(dp,width,margin(q),round(check(q)[0],2),check(q)[1],round(c.min_distance_single(q),2))
 for k,g in [('Camera',pcam),('Holder',mcam)]:print(k,margin(g),check(g),g.bounds-O)
 q=np.array([[x,y,-.2] for x in range(-5,6)for y in range(-5,6)])
 t,k=shoot(sn,np.tile(pt+O,(len(q),1)),q-pt);print((t>1).reshape(11,11).astype(int))
