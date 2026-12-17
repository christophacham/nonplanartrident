from slice77 import *
im=Image.new('RGB',(2040,1470),paper);pen=ImageDraw.Draw(im)
txt(pen,48,16,'C    /    How the bridge holds the camera',47,ink,True)
txt(pen,1985,33,'77     /     BENCH PROPOSAL',25,green,True,'ra')
txt(pen,49,91,'The collar sits in a V-shaped seat. A compliant pad under the metal strip pushes it down. The ends of the strip rest on the red cover.',26)
for i,(head,lbl) in enumerate([('CPAP','CPAP    /    Nozzle side'),('Dual','Dual 4010    /    Nozzle side')]):
 x=50+985*i
 txt(pen,x,156,lbl,31,ink,True)
 a,_=photo(lightmesh('C',head),[31,79,-119],[0,-14,10],46,950,484,1.31,11);im.paste(a,(x,207))
txt(pen,49,729,'Section through the collar and both M2 screws',31,ink,True)
t=P+D*2.85
bodies1=section()
img,uv=photo(bodies1,-D*100,t,23.5,1150,625,1.4,8);im.paste(img,(50,798))
def dot(j,a,b):
 x,y=uv(t+X*a+U*b)+[50,798]
 pen.ellipse([x-20,y-20,x+20,y+20],fill=ink,outline='#ffffff',width=3)
 txt(pen,x,y-1,str(j),21,'white',True,'mm')
for j,i in enumerate([(-3.8,3.52),(0,2.83),(1.88,-1.88),(7.45,0)]):dot(j+1,*i)
for j,(h,l,m) in enumerate([('Metal bridge','A flat 0.8 mm strip spans the body. Its ends','sit on the two red shoulders.'),('Soft pad','The teal pad loads the barrel and leaves the','LED ring and the circuit board clear.'),('Stepped V-seat','The sloping faces centre the collar. Ribs on','either side limit movement along the lens axis.'),('Two threaded inserts','Fit and remove the bridge with the cover off.','The hotend blocks straight tool access.')]):
 x=1256;y=813+148*j
 txt(pen,x,y,'0'+str(j+1),24,green,True);txt(pen,x+59,y-3,h,28,ink,True)
 txt(pen,x+59,y+44,l,23);txt(pen,x+59,y+80,m,23)
save(im,'Bridge section','cutaway')
