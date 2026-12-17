from photo import *
import before as v17
def showIt():
 def solo(obj,h,keys=None):
  return {(str(i),c):R.normals(mesh(s).apply_translation(offset)) for i,(n,s,c) in enumerate(obj(h)) if not keys or i in keys}
 def view(g,v,pt,ht,dim=(795,492)):
  return R.view(g,v,offset+np.array(pt),ht,dim,2)
 ff='/usr/share/fonts/TTF/OpenSans-'
 def font(px,b='SemiBold'):return ImageFont.truetype(ff+b+'.ttf',px)
 img=Image.new('RGB',(1650,1200),'#f9fafb')
 d=ImageDraw.Draw(img)
 for j,p in enumerate((v17.poseC,poseC)):
  x=24+j*813
  d.text((x+5,18),['Previous dock','Revised dock'][j],font=font(37),fill='#15283a')
  g=solo(p,0)
  img.paste(view(g,[1,.18,-1.21],[19,12,94],45),(x,89))
  img.paste(view(g,[.49,1,.19],[19,12,110],76,(795,561)),(x,596))
 d.text((28,1164),'CROSSBOW C     /     Underside and working face at 13 mm drop',font=font(19),fill='#3e556a')
 d.text((1618,1164),'TRIDENT    250',font=font(19),fill='#3e556a',anchor='ra')
 img.save(out/'Before and after.png');img.thumbnail((1060,980));img.save(folder/'cmpS.png')
 # Three actual printable solids shown with the small inserts fitted.
 b=Image.new('RGB',(1690,906),'#f9fafb');d=ImageDraw.Draw(b)
 for x,label,sub,keys,v,cent,ht,size in (
  (22,'01   Bracket','3 × M3   /   Servo ears and pivot',[0,8,11,14],[.84,.85,.27],[12,9,115],86,(671,740)),
  (708,'02   Rocker','1 × M2   /   Pin clamp',[16,18],[.4,-1,.34],[24,23,100],52,(480,740)),
  (1203,'03   Horn adapter','1 × M2   /   Slot follower',[20,23],[.5,-1,-.28],[23,18,107],48,(465,740))):
  d.text((x+2,25),label,font=font(34),fill='#15283a')
  d.text((x+2,79),sub,font=font(22,'Regular'),fill='#3e556a')
  b.paste(view(solo(poseC,0,keys),v,cent,ht,size),(x,142))
 b.save(out/'Three prints.png');b.thumbnail((1000,800));b.save(folder/'threeS.png')
if __name__=='__main__':showIt()
