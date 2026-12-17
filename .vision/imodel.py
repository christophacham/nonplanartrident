from irender import *
ray.init(np.array([125,125]))
def solo(rows,eye,tgt,fov,w=900,h=666):
 insview.rec=rows
 D['kit']=fitmesh();ray.scene={'kit':tri(*D['kit'])}
 return ray.render((eye,tgt,fov),w,h)
im=Image.new('RGB',(1900,1412),'#f4f6f6');d=ImageDraw.Draw(im)
put(d,36,12,'IMX415     /     External 2020 mounts',46,1)
put(d,39,80,'Trident R2 250      •      2.8–12 mm CS lens      /      Reference model based on product images',26)
for i,(k,off,shift,h) in enumerate([('E',[232,60,-265],[58,-26,-2],45),('F',[-221,28,-262],[-55,-37,1],47),('C',[-159,57,-207],[-36,-29,34],37)]):
 p,R=mountAxes(k);shot=solo([row for row in records if row[0].startswith(k+' ')],p+R@off,p+R@shift,h,896,724).resize((588,475),Image.Resampling.LANCZOS)
 x=38+618*i;im.paste(shot,(x,817))
 put(d,x,1303,['E    Front left','F    Front right','C    Rear left'][i],29,1)
 put(d,x,1352,['Low angle across the first layer','Elevated view across the plate','Above the open left side'][i],22)
p,R=mountAxes('E')
rows=[r for r in records if r[0].startswith('E ')][7:]
for i,(off,tgt,a) in enumerate([([191,106,-139],[0,0,47],31.5),([-126,-162,228],[0,-3,53],31.5)]):
 im.paste(solo(rows,p+R@off,p+R@tgt,a,900,568),(38+924*i,136))
 put(d,38+924*i,712,['86.5 mm overall     /     49 mm body     /     40 mm high','Threaded shoe     /     Confirm screw pitch and depth'][i],26,1)
put(d,39,757,'Housing width, shoe, controls and cable exit are estimates. USB lead shown only at the strain relief.',22)
save(im,'Mounts.jpg','imodel')
