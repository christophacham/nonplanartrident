from irender import *
block(-305.8)
im=Image.new('RGB',(2020,1360),'#f4f6f6');d=ImageDraw.Draw(im)
put(d,36,12,'How the gantry changes the view',46,1)
put(d,39,80,'120 × 120 × 100 mm test print     /     Black rear panel fitted     /     Simulated full frames',26)
for i,(x,y) in enumerate([(75,25),(125,125),(125,225)]):
 ray.init(np.array([x,y]))
 a=147+397*i
 put(d,40,a+24,'Head position',21)
 put(d,40,a+64,f'X{x}   Y{y}',24,1)
 put(d,40,a+125,['Forward','Centre','Rear'][i],25,1,'#087872')
 for j,k in enumerate('CEF'):
  im.paste(show(k,800).resize((576,324),Image.Resampling.LANCZOS),(214+j*600,a))
  put(d,214+600*j,a+328,k+'    '+['Rear left','Front left','Front right'][j],24,1)
save(im,'Gantry.jpg','igantry')
