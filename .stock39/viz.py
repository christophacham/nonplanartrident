from pathlib import Path
p=Path('sceneP.py')
s=p.read_text().replace('ref.update(mech)','''ref.update(mech)
for nm in ('sideR','crown'):
 ref['c/'+nm,'D88E27']=render.normals(mesh(cq.Shape.importBrep(str(here/(nm+'.brep'))),.018))''')
p.write_text(s)
p=Path('movie.py');s=p.read_text().replace('min(13,x)','min(11,x)').replace('13-h','11-h').replace('(13,0),12','(11,0),12').replace('The gold face pushes the roller. The diagonal guide moves the pin left with the head and down into the gap.','The existing duct touches the red pad. The slide tracks the head sideways and lowers the pin.').replace('The roller stays against the flat face as the lever moves into contact with the pin.','The duct slides along the flat pad while the lever moves into contact with the pin.').replace('Head contact face','Original CPAP wall').replace('Drive from the rear   ·   Toolhead hidden','Rear cutaway   ·   Original duct highlighted').replace('PASSIVE CROSSBOW','STOCK TOOLHEAD').replace('[-.37,1,.22]','[-.59,1,.22]').replace('28+x,38.2+y','28+x,38.2+y')
p.write_text(s)
p=Path('mount.py');s=p.read_text().replace("if j:a=","if not j:a={k:v for k,v in a.items() if not k[0].startswith('c/')}\n if j:a=").replace("Gold marks the drive rib on the new upper plate.","The head, lever and CPAP duct stay as built.").replace("Cutaway view with the duct and toolhead body hidden.","Gold shows the original duct pressing the red pad.").replace('Inside the front-left corner','The stock toolhead drives the dock').replace('[-.55,1,.24]','[-.70,1,.28]')
p.write_text(s)
p=Path('board.py');s=p.read_text().replace('Crossbow with a spring return','Passive dock with the original toolhead').replace('13,0,','11,0,').replace('The gold face meets the roller.','The original duct meets the pad.').replace('13 mm left gives 13 mm of drop.','11 mm left gives 11 mm of drop.').replace('[-.36,1,.24]','[-.62,1,.24]').replace("Rear view   /   Head body hidden","Rear view   /   Gold marks the duct")
p.write_text(s)
