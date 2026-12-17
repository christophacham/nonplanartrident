"""Rear of the inclined 5-inch display in the R2 250. Dimensions in millimetres.
Small lead endpoints represent connection envelopes, not inserted contacts.
The DSI line reserves the centerline only, not the flexible cable width.
"""
from math import cos,sin,radians
C=cos(radians(35));S=sin(radians(35))
def seat(x,y,z):
 return (round(x-195,4),round(-4.441+C*y-S*z,4),round(-521+S*y+C*z,4))
def build(add,tie,screen='split'):
 # Pi GPIO outer row. The leads stop at the assumed housing wire exits.
 for i,(x,y,col,label,pin) in enumerate([(-230,49.55,'five','5V',32.916),(-230,57.55,'gnd','0V',27.836)]):
  d=i*4.4;z=-549.-i*3.6
  points=[(x,y,-538.3),(x,y,z),(-211,51.5,z),(-180-d,51.5,z),(-156-d,37,z-.9),(-156-d,15,z-2.5),seat(pin,-19.9635,-33.8),seat(pin,-19.9635,-27.77)]
  add('P%02d'%(i+1),'Pi','RS25 to GPIO '+label,col,2.4,points,6)
 tie('TP01',(-197,51.5,-550.8),(1,0,0),3.9)
 # J1 power. Choose the shared GPIO landing or the separate feed, never both.
 if screen in ('shared','split'):
  for i,(col,label) in enumerate([('five','5V'),('gnd','0V')]):
   d=i*2.5
   start=[seat(22.85-d,-21.3,-9.6),seat(22.85-d,-13.7,-9.6),seat(22.85-d,-13.7,-18)]
   if screen=='shared':
    start.extend([seat(22.85-d,-13.7,-24-d),seat(32.91-i*5.08,-13.7,-24-d),seat(32.91-i*5.08,-16.5,-24-d)])
   else:
    z=-543.0-i*2.8
    start.extend([(-172.15-d,9,-548-i*2.9),(-178-d,22,z),(-192,34,z),(-215,34,z),(-227+i*5,42,z)])
    if i:start.append((-222,57.55,z))
    start.extend([(-227,49.55+8*i,z),(-227,49.55+8*i,-538.3)])
   add('P%02d'%(i+3),'Pi','Display J1 '+label,col,1.7,start,4)
  if screen=='split':tie('TP02',(-203,34,-544.4),(1,0,0),3.0)
 # 22-way mini to 15-way standard. A reference centerline for the flex loop.
  add('P05','Pi','DSI flex centerline','ribbon',3.2,[seat(*p) for p in [(40.1,-45.75,-10.4),(44.7,-45.75,-10.4),(44.7,-45.75,-27),(18,-45.75,-27),(-7.4,-54,-27),(-7.4,-64.8,-27),(-7.4,-64.8,-21.95)]],4)
def usb(add,tie):
 # End of the modeled first 5 mm USB lead from tab 52. Continue tangent +Y.
 add('PU1','Pi','USB1 to controller','usb',5.0,[(-304.4,41,-571.9),(-304.4,67,-571.9),(-275,70,-568),(-238,62,-565),(-205,34,-566),(-181,34,-564),(-181,57,-556),(-181,65,-556)],22)
