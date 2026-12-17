from sheets import *
start(5,'Where the CPAP outlet touches first','Both views use the assembled head, the same rising direction and a 0.20 mm vertical gap on the nozzle axis.',1400)
cell(76,1111,330,1,'grade20','At the 20° target','The critical outlet corner is 2.52 mm above this plane.','The closest point on the tip has only 0.07 mm left.',720)
cell(1212,1112,330,2,'grade24','At 24.60°','The right outlet meets the surface. The CAD contact','angle includes no allowance for vibration or heat.',720)
foot('This local surface check does not set the bed tilt limit. Check the printed part, X beam, cables, side blowers and full bed travel separately.')
emit(5,'E - Local slope limit')
