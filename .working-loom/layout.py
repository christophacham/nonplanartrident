from harness import *
import upper
import importlib.util
def use(file):
 q=importlib.util.spec_from_file_location('module',file);m=importlib.util.module_from_spec(q);q.loader.exec_module(m);return m
piwire=use('../.working-wire-headers/pi.py')
def supply():
 # Main and motor, four independent conductors.
 for i,(start,end,col) in enumerate([(-305,-121.45,'red'),(-276.5,-111.95,'gnd'),(-295.5,-102.45,'red'),(-267,-92.95,'gnd')]):
  # end nearest to front gets the outside track
  x=-201.35-3.3*(i//2)
  z=-515.15-3.3*(i%2)
  Y=[332.25,325.4,329.0,321.5][i]
  add('D0'+str(i+1),'24 V','Octopus '+['PWR +24V','PWR 0V','motor +24V','motor 0V'][i],col,2.65,[(start,311,-539.9),(start,313,-539.9),(start,Y,-522-i*3.1),(-218,Y,-522-i*3.8),(x,Y,-522-i*3.8),(x,302,z),(x,279,z),(x,135,z),(x,95-i*3.5,z),(end,95-i*3.5,-536.6),(end,119.25,-536.6)],10)
 for y in [130,276]:tie('TD'+str(y),(-203,y,-516.8),(0,1,0),4.4)
 # Control signal from HE1 to SSR, electro-mechanical endpoint envelopes
 for i,(yy,col) in enumerate([(151.27,'red'),(156.27,'black')]):
  x=-184+2.7*i
  add('C0'+str(i+1),'24 V','SSR control HE1 '+['positive','switched return'][i],col,1.65,[(-169.4,yy,-532.2),(x,yy,-532.2),(x,289,-532.2),(x,309+i*24,-548),(-127,305.75+i*27.5,-548),(-127,305.75+i*27.5,-537.3)],7)
 # Reserve +24 outlet for distribution to protected loads.
 for i,col in enumerate(['red','gnd']):
  x=-286+28.5*i
  add('D1'+str(i),'24 V','Auxiliary distribution '+['+24V','0V'][i],col,2.5,[(x,311,-539.9),(x,321+3*i,-539.9),(x,326+4*i,-551-i*3),(-221,326+4*i,-551-i*3),(-204+5*i,306,-558)],6)
def bed():
 # T-frame in 20 owns the moving harness, to the five breakouts in the bay.
 for i in range(2):
  z=-541-i*2
  add('B0'+str(i+1),'Sensors','Bed thermistor TB '+str(i+1),'green',1.2,[(-253,330,z),(-253,324,z),(-245,321,z),(-215,321,z),(-176,302,z),(-176,251,z),(-155,246+i*2,z),(-137.66+i*2,244,-544-2*i),(-137.66+i*2,226,-544),(-137.66+i*2,226,-536)],5)
def usb():
 piwire.build(add,tie,screen='split');piwire.usb(add,tie)
 add('PU2','Pi','Pi USB to Octopus USB-C only','usb',5,[(-181,65,-556),(-181,83,-556),(-186,115,-550),(-186,271,-550),(-171,289,-556),(-106,289,-556),(-95.85,289,-545),(-95.85,289,-529),(-95.85,282.5,-529)],12)
 tie('TP3',(-186,180,-550),(0,1,0),3.3)
def make():
 import branches as b
 b.ac();b.motors();b.signals()
 supply();bed();usb()
 use('../.working-wire-headers/fans.py').fans(add,tie)
 import aux
 aux.build(add,tie)
 upper.build(add,tie)
 if hasattr(upper,"blowers"):upper.blowers(add,tie)
 if hasattr(upper,'build_head'):upper.build_head(add,tie)
if __name__=='__main__':
 make();pack()
 for p in pairs(skip=['Toolhead']):print(*p)
