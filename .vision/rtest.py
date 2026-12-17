s=open('viewsC.py').read().replace('p=np.array([x,381,z],float);f=unit(np.array([-195,155.8,-207])-p)','p=np.array([x,yy,z],float);f=unit(np.array([np.tan(np.radians(yaw)),-1,-.058]))')
s=s.replace('lst=[cc[2]]+[ccam(x,z)for x in [-245,-250,-255,-260,-265,-270,-122]for z in [-187,-192,-196,-200]]','''lst=[cc[2]]
for x,yaw in [(-126,-20),(-121,-21),(-115,-23),(-108,-25),(-101,-27),(-95,-30)]:
 for yy in [342,348,354,360,370,380]:
  lst.append(ccam(x,-195))''').replace("np.savez('copt.npz'","np.savez('rtest.npz'")
exec(s)
