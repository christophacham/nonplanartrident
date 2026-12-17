from rend79 import *
def page():
 im=Image.new('RGB',(2096,1498),paper);pen=ImageDraw.Draw(im)
 txt(pen,45,19,'One screw, one captured end',51,ink,True)
 txt(pen,2048,37,'DOWNDRAFT   /   PROTOTYPE 79',25,green,True,'ra')
 txt(pen,46,100,'The flat steel strap slides into the red pocket. One M3 screw secures the other end. A soft pad holds the camera against its V-seat.',26)
 sets=[('01   Inside the cover','One M3 × 6 button head and one standard Voron heat-set.',fitted(),[0,-17,15.5],[38,112,12],31),
       ('02   Section through the collar','The printed roof captures the strap. The teal pad takes up play.',section79(),P+2.85*D,-D*100,30),
       ('03   Fit with the cover removed','Tip the strap up at the screw end, slide the tongue in, then lower it.',fitted((-3.6,6.4,2.4),False),[0,-17,16.1],[21,114,9],36),
       ('04   Installed on the dual 4010','The six LEDs stay clear. The same mount fits the CPAP head.',head('4010')|ms|camera,[0,-14,10],[28,87,-128],49)]
 for i,(h,l,m,t,o,s) in enumerate(sets):
  x=44+1015*(i%2);y=166+625*(i//2)
  txt(pen,x,y,h,30,ink,True)
  a=pose(m,t,o,s,990,505,10);im.paste(a,(x,y+53))
  txt(pen,x,y+568,l,24)
 pen.line([43,1423,2053,1423],fill='#a0bac0',width=2)
 txt(pen,45,1444,'1 mm stainless strip    /    18.5 × 6 mm    /    1 × Ø3.36 mm hole    /    35.5° camera aim    /    Heat and vibration testing still required.',23)
 renderfile(im,'One screw','guide')
if __name__=='__main__':page()
