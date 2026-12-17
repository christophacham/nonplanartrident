from base import *
cs=[(21,362,-203,-134,3),(22,359,-204,-133,3),(25,350,-204,-132,3),(23,356,-204,-133,3),(23,356,-204,-133,0),(22,359,-204,-133,7)]
im=Image.new('RGB',(1440,590),'white');pen=ImageDraw.Draw(im)
ray.init(np.array([125,125]))
for i,c in enumerate(cs):
 x=i%3*480;y=i//3*295
 im.paste(render(eye(*c,4.35),480,270),(x,y));pen.text((x,y+271),str(c),font=font(15),fill='black')
im.save('snug/choices.jpg')
