from pathlib import Path
f=Path('geom.py');s=f.read_text().replace("recess=box((13,0,60),(7.4,8,46),1.4,'Z')","recess=box((13,1.75,60),(7.4,11.5,46),1.2,'Z')").replace('(-11,-17,42),(-10,-14,48),(-11,-12.5,55),(-11,-12.5,68),(-9,-10,74),(-2,-6,75),(8,-5,77)','(-10,-16.2,42),(-9,-14,48),(-8,-13.8,55),(-8,-13.9,68),(-7,-12.6,73),(-1,-10.5,77),(8,-5,78)').replace("'G':56","'G':60.5").replace('side*12.95,-11,71.5),(2.2,14,5.0','side*13.08,-11,71.5),(1.95,14,5.0').replace('for j in range(3):\n   a.wire','for j in range(0 if k==\'G\' else 3):\n   a.wire')
s=s.replace("(j*169.55,-30,109),(6.3,13,13)","(j*168.4,-30,109),(4.8,13,13)")
f.write_text(s)
f=Path('stages.py');s=f.read_text().replace('0,1,55],121,(900,1220)','0,1,55],175,(900,1220)').replace('g=setup(\'Lift\',0,0,70,False);','g=setup(\'Lift\',0,0,70,False);')
f.write_text(s)
