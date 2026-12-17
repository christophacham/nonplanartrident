from base import *
ray.init(np.array([125,125]))
cs=[(32,360,-203,-132,3,3.4),(23,360,-203,-133,1.0,3.5),(23,360,-203,-133,1,4.3),(24,362,-202,-134,1,4.8),(23,350,-203,-132,1,4.2),(25,365,-203,-134,1,4.2),(21,355,-203,-134,1,4.3),(20,341,-203,-130,1,4),(18,358,-204,-133,1,4.2)]
im=Image.new('RGB',(1200,750),'white');d=ImageDraw.Draw(im)
for j,c in enumerate(cs):
 x=j%3*400;y=j//3*250;im.paste(render(eye(*c),400,225),(x,y));d.text((x,y+225),str(c),font=font(14),fill='black')
im.save('snug/check.jpg')
