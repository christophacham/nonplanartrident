from insview import *
init(np.array([125,125]))
im=Image.new('RGB',(1710,1210),'#f3f5f6')
d=ImageDraw.Draw(im)
d.text((30,16),'Trident R2 250   /   Inside the frame',font=font(41,'Bold'),fill='#162939')
d.text((32,75),'Six fixed cameras and six angled LED strips     •     CAD fit study     /     Cable routes omitted',font=font(24),fill='#446375')
for j,(eye,target,h,nm) in enumerate([
([-278,97,-104],[-390,102,-57],49,'A    Left rail  /  9 mm sensor'),
([-85,185,-95],[0,241,-50],59,'C    Rear view  /  right rail'),
([-166,117,-104],[-195,0,-46],74,'D    Front rail  /  light channels'),
([-297,60,-209],[-372,0,-207],48,'E    Front left  /  below idler')]):
 img=render((eye,target,h),1060,585).resize((810,447),Image.Resampling.LANCZOS)
 x=30+840*(j%2);y=125+531*(j//2)
 im.paste(img,(x,y));d.text((x,y+460),nm,font=font(28,'Bold'),fill='#142f42')
im.save(out/'Fixtures.jpg',quality=96)
im.thumbnail((920,680));im.save('testfit.jpg',quality=92)
