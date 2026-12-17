from pathlib import Path
s=Path('renderprint.py').read_text().split('a=Image.new')[0]
s=s.replace('setkit(True);cc[2]=newC',"""setkit(True);cc[2]=newC
insview.rec=[r for r in insview.rec if r[0][0] in 'CEFL']
D['kit']=fitmesh();ray.static['kit']=tri(*D['kit'])""")
exec(s)
a=Image.new('RGB',(2224,581),'#edf2f4');pen=ImageDraw.Draw(a)
pen.text((30,8),'Trident R2 250    /    C + E + F',font=font(36,'Bold'),fill='#153447')
pen.text((2195,17),'120 × 120 × 100 mm part    /    Centred head    /    Simulated 96° horizontal view',anchor='ra',font=font(24),fill='#4d6877')
for j,(i,label) in enumerate([(2,'C    Rear crossrail'),(4,'E    Front left upright'),(5,'F    Front right upright')]):
 x=28+j*730
 m=ray.render(cc[i],960,540).resize((708,398),Image.Resampling.LANCZOS)
 a.paste(m,(x,75));pen.text((x,486),label,font=font(31,'Bold'),fill='#153447')
 pen.text((x,532),['Rear wall and nozzle','Front and left walls','Front and right walls'][j],font=font(22),fill='#4d6877')
a.save('../outputs/R2 250/70 CEF/C E F views.jpg',quality=95)
a.thumbnail((1112,390));a.save('cefsmall.jpg',quality=92)
