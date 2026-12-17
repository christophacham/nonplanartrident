from movie import *
seen=scene()
im=Image.new('RGB',(1680,874),'#f7f9fb');d=ImageDraw.Draw(im)
def text(x,y,t,f,c=ink,w='SemiBold',anc='la'):d.text((x,y),t,font=facefont(f,w),fill=c,anchor=anc)
text(32,20,'TRIDENT  250     /     CROSSBOW',20,mute,'Bold')
text(1645,20,'39     /     PASSIVE PROTOTYPE',19,mute,'SemiBold','ra')
text(30,62,'Passive dock with the original toolhead',40)
poses=[(11,0,'01   Enter from the right','The original duct meets the pad.'),(0,0,'02   Lower the pin','11 mm left gives 11 mm of drop.'),(0,ph[-1,1],'03   Move rearward','Hold X while the lever turns.')]
for j,(x,y,label,sub) in enumerate(poses):
 o=30+546*j
 h,x,y,i=pose(x,y)
 g=center(h,x,y,i);gg={k:v for k,v in g.items()if k in seen}
 v=draw(gg,[1,.64,.14],[30,21,110],91,(528,507),2)
 im.paste(v,(o,132))
 text(o,658,label,29)
 text(o,706,sub,23,mute,'Regular')
d.line([(30,764),(1647,764)],fill='#c5d1d9',width=2)
text(30,788,'Return',26,teal,'Bold')
text(155,789,'Move forward to release the lever, then exit right. The spring lifts the pin.',25)
text(1645,792,'Side view   /   Gold marks the duct',19,mute,'Regular','ra')
im.save(out/'Passive drive.png')
im.thumbnail((1040,720));im.save(here/'summary.png')
