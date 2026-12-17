from pathlib import Path
p=Path('cartridge.py');s=p.read_text()
s=s.replace('  a.put(\'2510 fan\'','''  if i:
   g=box((0,-21.4527,f),(25.5,10.50,25.5),2.52).cut(CY(0,-27,f,11.94,12))
   for x,j in product([-10,10],repeat=2):g=g.cut(CY(x,-27,f+j,1.45,12))
   # Motor flange and fan stays. Hub recess leaves the rotor free.
   g=g.fuse(CY(0,-17.91,f,7.6,1.7073))
   for h in [0,120,240]:
    t=box((0,-16.98,f+9.8),(1.5,1.3,5.4),.45).rotate((0,0,f),(0,1,f),h)
    g=g.fuse(t)
   g=g.clean()
  a.put('2510 fan\' ''')
s=s.replace('(11.78,y,69.2),(11.82,y,73)','(11.78,y*.8,69.2),(11.82,y*.65,73)')
s=s.replace('e=cq.Workplane().spline(path).val()', '''start,end={
  'PT1000':((0,0,1),(0,0,1)),
  'Heater':((0,0,1),(0,0,1)),
  'Gauge service bend':((0,1,0),(1,0,0)),
  'Board output':((1,0,0),(0,0,1)),
  'Fan lead':((0,1,0),(0,0,1))}[n]
 e=cq.Workplane().spline(path,tangents=[start,end]).val()''')
s=s.replace('[(0,10.798,58.6)','[(0,10.7983,58.6)').replace('[(10,-16.20,54),(9.9,-15.56,54)','[(10.78,-16.2027,54),(10.6,-15.56,54)')
s=s.replace('CY(10,-17,54,1.43,5)','CY(10.65,-17,54,1.45,5)')
s=s.replace('  points=[]','  points=[]')
p.write_text(s)
