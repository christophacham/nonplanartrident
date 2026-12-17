from pr77 import *
im=Image.new('RGB',(1320,910),'white')
for i,k in enumerate('ABC'):
 for j,head in enumerate(['CPAP','Dual']):
  o=[[34,72,-100],[79,82,-37]][j];t=[[0,-14,10],[0,-16,14]][j];f=[39,33][j]
  a,_=photo(lightmesh(k,head),o,t,f,430,440,1,1);im.paste(a,(i*440,j*449))
im.save('v77/inside.jpg',quality=95)
