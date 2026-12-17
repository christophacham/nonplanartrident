from pathlib import Path
s=Path('screen.py').read_text()
s=s.replace("d=fixed()","""d=fixed()
for key,(g,col,loc) in getParts('43').items():
 if key.startswith('Cut end') or key.startswith('Toolhead'):new[key]=(g.translate(tuple(-origin)),col,1)""").replace('[-125,125,-100,100,-75,75,-50,50,-25,25,0]:','np.linspace(-125,125,11)+2.549:',1).replace('[-125,125,-100,100,-75,75,-50,50,-25,25,0]:','np.linspace(-125,125,11):').replace('x-46,y+26,166','x-33.0896,y+49.9543,166')
exec(s)
