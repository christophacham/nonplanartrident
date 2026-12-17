from harness import *
def build(add,tie):
 for i,co in enumerate(['red','black']):
  # supply to Octopus-controlled blower interfaces, three-channel drive reservation
  add('E0'+str(i),'Cooling','Blower interfaces 24V '+co,co,2.1,[(-177+5*i,306,-550),(-166+5*i,294,-550),(-161+5*i,255,-552)],7)
  add('S1'+str(i),'Control','Servo regulated interface '+['5V','0V'][i],co,1.7,[(-174+3*i,223,-557),(-170+3*i,215,-557),(-170+3*i,96,-553),(-181+3*i,70-4*i,-547),(-208+3*i,62-4*i,-543),(-218,60-3*i,-542-3*i)],7)
 add('S12','Control','Servo signal reservation','orange',1.4,[(-165,230,-557),(-138,230,-547),(-138,235,-536)],5)
 add('D12','24 V','Supply 0V common link allowance','gnd',2.15,[(-216,57,-542),(-199,69,-538),(-191,106,-532),(-191,290,-532),(-199,306,-550)],8)
