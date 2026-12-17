from irender import *
ray.init(np.array([125,125]))
im=Image.new('RGB',(2020,1195),'#f4f6f6');d=ImageDraw.Draw(im)
put(d,38,14,'Trident R2 250     /     Camera placement',47,1)
put(d,40,84,'Black rear panel fitted     •     Fixed mounts on three 2020 uprights     /     Front and rear views',25)
for i,(eye,T,labs) in enumerate([([-1020,-1100,325],[-189,139,-240],'EF'),([-1170,1150,392],[-185,205,-246],'C')]):
 view=(eye,T,36.3)
 img=render(view,1280,1220).resize((956,912),Image.Resampling.LANCZOS)
 x=40+i*982;y=144
 im.paste(img,(x,y))
 p,R,F=project(*view)
 for k in labs:
  o,r=mountAxes(k)
  q=R@(o+r@[0,0,56]-p);a,b=np.array([x+478,y+456])+478*q[:2]*[1,-1]/q[2]/F[0]
  a,b=int(a),int(b);e=-1 if k=='E'else 1;cc='#097970'
  d.ellipse([a-48,b-48,a+48,b+48],outline=cc,width=4)
  h=min(x+916,max(x+40,a+75*e));v=b-112
  d.line([a+26*e,b-40,h,v],fill=cc,width=4)
  d.ellipse([h-27,v-27,h+27,v+27],fill=cc)
  put(d,h,v-2,k,31,1,'white',anchor='mm')
 put(d,x,1067,['Front    /    Nozzle and overview','Rear    /    Reverse angle'][i],30,1)
 put(d,x,1120,['E sits close to nozzle height. F looks down from the right.','C looks through the left opening above the side rail.'][i],24)
save(im,'Placement.jpg','irig')
