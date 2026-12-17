from probe import *
g=scene({'cover':fixed['32_0'],'fan':fixed['31_1'],'L':air['35_0'],'R':air['35_1'],'A':fan['33'],'B':fan['34']})
for x in [0,2,4,5,6,7,8,8.8,9,9.5,10,11]:
 y=np.array([-30,-29.4,-29,-28,-27.2,-27,-26,-25.5,-25,-24,-23,-22,-21,-20,-19,-18,-17,-16,-15,-14])
 p=np.stack([0*y+x,y,0*y],1);t,k=shoot(g,p,p*0+[0,0,1]);print(x,' '.join([str(round(float(q),1)) if q<35 else ' -' for q in t]))
