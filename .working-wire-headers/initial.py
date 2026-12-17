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
  d=i*3.25
  points=[(x,y,-538.3),(x,y,-549.5),(-211,49.5+d,-549.5),(-180-d,49.5+d,-549.5),(-156-d,37,-550),(-156-d,15,-553),seat(pin,-19.9635,-33.8),seat(pin,-19.9635,-27.77)]
  add('P%02d'%(i+1),'Pi','RS25 to GPIO '+label,col,2.4,points,6)
 tie('TP01',(-197,51.125,-549.5),(1,0,0),3.9)
 # J1 power. Choose the shared GPIO landing or the separate feed, never both.
 if screen in ('shared','split'):
  for i,(col,label) in enumerate([('five','5V'),('gnd','0V')]):
   d=i*2.5
   start=[seat(22.85-d,-21.3,-8.8),seat(22.85-d,-13.7,-8.8),seat(22.85-d,-13.7,-18)]
   if screen=='shared':
    start.extend([seat(22.85-d,-13.7,-24-d),seat(32.91-i*5.08,-13.7,-24-d),seat(32.91-i*5.08,-16.5,-24-d)])
   else:
    start.extend([(-172.15-d,9,-548),(-178-d,22,-544.2),(-192,33+d,-544.2),(-216,33+d,-544.2),(-227,42+d,-544.2),(-227,49.55+8*i,-544.2),(-227,49.55+8*i,-538.3)])
   add('P%02d'%(i+3),'Pi','Display J1 '+label,col,1.7,start,4)
  if screen=='split':tie('TP02',(-203,34.25,-544.2),(1,0,0),3.0)
 # 22-way mini to 15-way standard. A reference centerline for the flex loop.
  add('P05','Pi','DSI flex centerline','ribbon',3.2,[seat(*p) for p in [(40.1,-45.75,-9.2),(44.7,-45.75,-9.2),(44.7,-45.75,-27),(18,-45.75,-27),(-7.4,-54,-27),(-7.4,-64.8,-27),(-7.4,-64.8,-21.95)]],4)
def usb(add,tie):
 # End of the modeled first 5 mm USB lead from tab 52. Continue tangent +Y.
 add('PU1','Pi','USB1 to controller','usb',5.0,[(-304.4,41,-571.9),(-304.4,67,-571.9),(-275,70,-568),(-238,62,-565),(-205,42,-561),(-181,42,-556),(-181,65,-556)],22)
