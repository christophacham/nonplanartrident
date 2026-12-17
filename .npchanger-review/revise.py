from pathlib import Path
p=Path('geom.py')
s=p.read_text().replace('10*j,-18.3,93.6','10*j,-17.75,92.66').replace('6,6,2.65','6,4.4,2.65').replace('20.55,z-3','20.915,z-3').replace('20.55,z+3','20.915,z+3').replace('23,168),(11,18,253','23,207),(11,18,239').replace('13.8,168),(9,3.8,250','13.8,207),(9,3.8,239').replace('21,169),(4,6,236','21,208),(4,6,226').replace('[53,285]','[94,322]').replace('23,292','23,326').replace('21,285','21,322').replace('j*181,15,186),(19,19,23','j*181.8,12,187),(7,4,23').replace('j*172.5,-42,95),(10.5,18,25','j*172.5,-42,98),(10.5,18,20').replace('j*166,-87,95),(6,106,18','j*166,-73,95),(6,76,18').replace('j*179,-49,95),(12,115,18','j*179,-59,95),(12,96,18').replace('j*172,-49,95),(6,115,11','j*172,-59,95),(6,96,11').replace('j*185,-19,95),(24,17,36','j*190,-19,95),(16,18,36').replace('j*185,-28','j*190,-28').replace('j*185,-28','j*190,-28')
s=s.replace('  for j in [-1,1]:\n   a.pin(\'Kinematic rollers\',silver,(x+2.1*j,20.915,z-3),(x+2.1*j,20.915,z+3),1.12)','''  tilt=math.atan2(x-2.5,z-53.33)
  v=np.array([sin(tilt),0,cos(tilt)])
  for j in [-1,1]:
   mid=np.array([x,20.915,z])+2.1*j*np.array([cos(tilt),0,-sin(tilt)])
   a.pin('Kinematic rollers',silver,mid-v*3,mid+v*3,1.12)''')
s=s.replace('a.cube(\'Cartridge spine\',gray,(0,16.25,62),(24,3.5,77),2.5)',"""a.cube('Cartridge spine',gray,(0,16.25,62),(24,3.5,77),2.5)
 for j in [-1,1]:
  a.cube('Lock land',steel,(j*15.5,11,85),(1.5,6.5,11),.55,'Z')""")
s=s.replace('  a.cube(\'Gear cassette\'','  a.cube(\'Gear cassette\'')
s=s.replace('a.Y(\'Coupling\',gold,-5,14.25,87,5.6,2.85)',"""a.Y('Coupling',gold,-5,14.25,87,5.6,2.85)
 a.wire('Sensor lead',wire,[(10,3,102),(11.2,4,90),(11.15,4,72),(11.75,4,s-2),(12,2,s-14),(11.75,-3,max(15,s-23)),(6,-5,max(12,s-25))],1.1)
 a.wire('Heater lead',wine,[(9,4,102),(10.2,7,90),(10.5,7,72),(10.9,7,s-3),(11,5,s-14),(11.8,1,max(15,s-22)),(6,0,max(12,s-24))],1.4)""")
p.write_text(s)
