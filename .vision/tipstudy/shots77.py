from verify77 import *
im=Image.new('RGB',(1430,1350),'white')
for i,k in enumerate('ABC'):
 for j,(t,o,wd,q) in enumerate([([0,-17,13],[60,105,15],29,0),([0,-17,14],[48,95,-54],33,0),([0,-8,15],[53,72,2],45,1)]):
  a,_=show(bodies(k,q),np.add(t,o),t,wd,473,440,3);im.paste(a,(i*477,j*450))
im.save(work/'thumb.jpg',quality=95)
