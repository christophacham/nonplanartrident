from pathlib import Path
f=Path('geom.py');s=f.read_text().replace('j*169.55,-42,98),(7.9','j*169.5,-42,98),(7.7').replace("j*169.55,-30,98),(6.3,13,13","j*169.55,-30,109),(6.3,13,13")
s=s.replace("j*178,37,209),(4,3,224","j*172.4,37,209),(3.2,3,224")
s=s.replace("side*12.45,-11,71.5),(2.9,14,5.0","side*12.95,-11,71.5),(2.2,14,5.0")
s=s.replace(" a.cube('Gear cassette'",""" if k=='B':
  # Thermal sheet behind three mounting points. Recessed into the conceptual spine.
  a.cube('Insulation reference',copper,(0,15.59,35),(17.85,.34,20),2)
 a.cube('Gear cassette'""")
s=s.replace("bfront=15.4101","bfront=15.76").replace("21,2.82,24","21,3.5,24").replace("s=face[k]","s=face[k]+.001")
s=s.replace("if k=='B':p+=[(11.3,y,57),(11.3,y,46),(11.3,y+5,40),(10.6,10+y*.65,34),(10.65,10.9+y*.65,22),(10.5,10.9+y*.65,19)]","""if k=='B':p+=[(11.3,y,57),(11.3,y,48),(11.2,y+5.5,43),(10.6,11+y*.57,35),(10.6,11+y*.57,23),(10.6,11+y*.57,16),(9.15,11+y*.57,12.0),(6.3,11+y*.57,11.0),(1.0,11+y*.57,11.25)]""")
s=s.replace("else:p+=[(12.7,y,min(67,s+1))","elif k in 'HXG':p+=[(13.1,y,min(66,s+1)),(13.1,y,s-5),(13.1,y,s-14),(12.9,y,s-23),(12.9,y,s-26)]\n  else:p+=[(12.7,y,min(67,s+1))")
s=s.replace(" if fan:\n",""" if k=='B':
  a.wire('Fan return',teal,[(-11,-17,42),(-10,-14,48),(-11,-12.5,55),(-11,-12.5,68),(-9,-10,74),(-2,-6,75),(8,-5,77),(8,1,103)],.69,62)
  a.cube('Loom clamp',gray,(10.8,1,61),(4.7,8.8,4.5),.85,'Z')
  a.cube('Service plug envelope',teal,(10.3,4,81),(7,10,6),1.4,'Z')
 if fan:
""")
f.write_text(s)
f=Path('stages.py');s=f.read_text().replace("g=single(71);dump", """b=get('B')
 g={'Core and seat':group(b.filtered(lambda n:n.startswith('Core') or n.startswith('H2') or n.startswith('Seat') or n in ['Insulation reference','Collet','PTFE clip','Ferrule','Wire sleeve','Harness strain relief'])), 'Service wires':group(b.filtered(lambda n:'lead' in n or 'plug' in n or 'Loom' in n or 'Fan return' in n)), 'Feeds':feed((0,0,0),'Lift',end=True)}
 dump('loom',g,[1,.57,.19],[0,1,55],121,(900,1220))
 glb(g,out/'H2 wiring path.glb')
 g=single(71);dump""")
s=s.replace("1,0,99","1,0,99")
s=s.replace('g=setup(\'Lift\',0,0,70,False);',"""g=setup('Lift',0,0,70,False);""")
f.write_text(s)
