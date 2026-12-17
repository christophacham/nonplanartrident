exec(open('../.daylight/pick.py').read().split('def make(l)')[0])
out=Path('../outputs/R2 250/Daylight B')
rows=[]
for g,k,t,c in cq.Assembly.load(str(out/'80F Wired assembly.step')):
 v,f=tess(g.moved(t));n=k.split('/')[-1]
 color='fff6d7' if 'lens' in n else 'd7352e' if n.startswith('DL') and n.endswith('P') else '677584' if 'screw' in n else '272e36'
 rows.append((v,f,color))
ray.D['lights']=mesh(rows)
ray.scene=ray.static|{'lights':tri(*ray.D['lights'])}
ray.scene.pop('beam');ray.scene.pop('head')
canvas=Image.new('RGB',(1760,1134),'#f5f7f8');pen=ImageDraw.Draw(canvas)
def txt(x,y,t,s=24,c='#112b3d'):pen.text((x,y),t,font=ray.font(s,'Bold'),fill=c,anchor='lt')
txt(36,33,'TRIDENT R2   /   250                                      80F   •   DAYLIGHT',23,'#577386')
txt(34,79,'Three 45° lights with recessed wiring',47)
for j,(cam,label,detail) in enumerate([(([-195,354,-210],[-195,90,-39],91),'01   Front and side rails','Three 270 mm boards with frosted lenses'),(([-185,114,-119],[-390,140,-48],37),'02   Recessed strip','1.6 mm from rail to nearest PCB edge'),(([-116,292,-163],[-390,204,-44],64),'03   Left light','292.6 mm including tabs'),(([-60,64,-96],[-33,0,-42],51),'04   Front-right junction','Leads exit behind the PCB')]):
 x=34+j%2*858;y=160+j//2*456
 pic=ray.render(cam,1060,500).resize((832,392),Image.Resampling.LANCZOS);canvas.paste(pic,(x,y))
 txt(x,y+405,label,22);txt(x+342,y+407,detail,19,'#446072')
txt(36,1081,'CAD views   /   Head and beam hidden to show the rails   /   Lens brightness illustrative',20,'#577386')
canvas.save(out/'Installed.jpg',quality=96);canvas.thumbnail((995,720));canvas.save(w/'B/show.jpg')
