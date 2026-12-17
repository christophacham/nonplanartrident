exec(open('proof74.py').read().split('im,d=paper')[0])
im,d=paper(1980,1340)
txt(d,46,23,'74    /    How the mount goes together',45,True)
txt(d,1930,37,'M2 × 8      /      1.5 mm hex key',26,True,'#156867','ra')
txt(d,48,96,'The original red cover fits between the front clamp and the camera cradle. The clamp uses the two existing recesses.',25)
# Spread along true attachment axes, with extra clearance for tracing hardware.
M=exploded()
view=[90,60,-43];T=[0,-30,13];width=77
a,uv=show(M,np.array(T)+view,T,width,2268,1020,12)
im.paste(a.resize((1890,850),Image.Resampling.LANCZOS),(45,154))
def pt(name):
 return uv(M[name].bounds.mean(0))/1.2+np.array([45,154])
def tag(n,p,offset):
 p=np.round(p);v=p+offset;d.line([tuple(p),tuple(v)],fill='#f7fbfb',width=8);d.line([tuple(p),tuple(v)],fill='#186e72',width=4)
 for q,r,c in [(p,8,'#196a70'),(v,28,'#155b62')]:
  x,y=q;d.ellipse([x-r,y-r,x+r,y+r],fill=c,outline='white',width=3)
 txt(d,v[0],v[1]-2,str(n),26,True,'white','mm')
tag(1,pt('74-01 Front clamp')+[0,-32],[-55,-172])
tag(2,pt('74-02 Camera cradle')+[-39,-10],[-49,-175])
tag(3,pt('M2 hex nut L'),[105,-120])
tag(4,pt('EZON Optical glass'),[114,102])
tag(5,pt('M2x8 socket L'),[-60,110])
for j,(h,lines) in enumerate([('Front clamp',['Seat both locating rings','in the M3 recesses.']),('Cradle',['Fit behind the lower lip.','The barrel aims at the tip.']),('Two M2 nuts',['Push into the rear pockets.','Seat fully before tightening.']),('EZON module',['Feed the leads through first.','Keep the LED ring exposed.']),('Two M2 × 8 screws',['Tighten evenly from the front.','Keep the cover flat.'])]):
 x=48+j*381
 txt(d,x,1042,'0'+str(j+1),26,True,'#11726e')
 txt(d,x,1094,h,28,True)
 for i,line in enumerate(lines):txt(d,x,1153+i*36,line,22)
d.line([48,1260,1932,1260],fill='#a1b5bc',width=1)
txt(d,48,1282,'Wire detail omitted here. Secure the module through the side ports with removable, electronics-safe silicone after the focus check.',23)
save(im,'Exploded assembly','exp74')
