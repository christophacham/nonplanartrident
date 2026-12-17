from isolate import *
setview(986,770,1.3)
switch('all')
cams=[([.62,-.87,1.65],[-279,298,-60],290),([.2,-.3,1.8],[-295,305,-73],237),([1,-.40,.75],[-300,312,-63],243),([.25,-1,.82],[-289,298,-71],228)]
grid=Image.new('RGB',(1000,4*396),'white')
for j,(a,ct,ht)in enumerate(cams):
 for i in (0,1):
  img=shot(a,ct,ht,i,-3);img.save('corner/side%d%d.png'%(j,i));img.thumbnail((497,392));grid.paste(img,(i*500,j*396))
grid.thumbnail((755,1200));grid.save('corner/sides.png')
