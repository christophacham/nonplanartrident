from movie import *
g=center(*pose(0,0))
img=Image.new('RGB',(1720,950),'#F6F9FC');d=ImageDraw.Draw(img)
def txt(x,y,lab,sz=26,co=ink):d.text((x,y),lab,font=facefont(sz),fill=co)
txt(30,22,'39     /     PASSIVE CROSSBOW',20,mute)
txt(28,65,'The stock toolhead drives the dock',42)
for j,(x,y,cam,ctr,size,lab)in enumerate([(0,0,[.38,-1,.27],[32,24,98],142,'On the upright'),(0,ph[-1,1],[1,.44,.11],[27,23,107],83,'Lever at full stroke')]):
 a=center(*pose(x,y))
 if not j:a={k:v for k,v in a.items() if not k[0].startswith('c/')}
 if j:a={k:v for k,v in a.items() if k[0] not in ['Head','Idler','Post','Caddy']}
 v=draw(a,cam,ctr,size,(815,682),2)
 dx=30+j*845;img.paste(v,(dx,148));txt(dx,850,lab)
 txt(dx,895,['The head, lever and CPAP duct stay as built.','Gold shows the original duct pressing the red pad.'][j],21,mute)
img.save(out/'Corner.png');img.thumbnail((910,560));img.save(here/'mnt.png')
