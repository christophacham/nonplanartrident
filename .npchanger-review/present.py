from stages import *
for var in ['Lift','Tray']:
 g=setup(var,0,0,0,True)
 dump('hand'+var,g,[.61,-1,.49],[0,103,125] if var=='Lift' else [0,60,67],565 if var=='Lift' else 462,(1232,928))
 if var=='Tray':glb(g,out/'Tray - transfer.glb')
