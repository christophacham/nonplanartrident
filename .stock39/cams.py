from movie import *
g=scene()
im=Image.new('RGB',(12*104,2*298),'white')
for j,eye in enumerate([[1,.74,.19],[1,-.6,.23],[.56,-1,.24],[-1,.23,.65],[1,.34,-.25],[.22,-1,-.12],[1,-.17,.48],[.87,1,.56]]):
 v=draw(g,eye,[25,23,107],77,(312,298),1)
 im.paste(v,((j%4)*312,j//4*298))
im.save(here/'gallery.png')
