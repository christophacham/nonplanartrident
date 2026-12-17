from pathlib import Path
f=Path('geom.py');s=f.read_text().replace("codes='EZMPA'","codes='BZHMP'").replace("for k in 'ZMAEP':","for k in 'BZHMPXG':")
s=s.replace(" a.cube('Cartridge spine',gray,(0,16.25,62),(24,3.5,77),2.5)",""" # Only the old DD20 Bambu sample has a measured bolt pattern.
 bfront=15.4101 if k=='B' else 14.5
 spine=box((0,(18+bfront)/2,62),(24,18-bfront,77),2.5)
 spine=spine.cut(cq.Solid.makeCylinder(5.95,9,(-5,13,87),(0,1,0)))
 if k=='B':
  for xx,zz in [(-5.943,39.812),(5.803,39.812),(-.052,29.429)]:
   spine=spine.cut(cq.Solid.makeCylinder(1.7,7,(xx,13,zz),(0,1,0)))
   a.Y('H2 seat axis',steel,xx,15.42,zz,1.49,2.58)
 a.put('Cartridge spine',gray,spine)""")
st=s.index(" a.cube('Seat block'");en=s.index(" a.cube('Gear cassette'",st)
s=s[:st]+""" # Filament guide, side channel and upper pilot recess.
 recess=box((13,0,60),(7.4,8,46),1.4,'Z')
 b=box((0,2,(74.5+s)/2),(23.5,25.4,74.5-s),2,'Z')
 if k=='B':
  b=b.cut(box((0,13.15,46),(19,6,4.5),.5,'Y'))
  b=b.cut(cq.Solid.makeCylinder(2.55,3.50,(0,0,s-.1)))
  b=b.fuse(box((0,14,61),(21,2.82,24),.8,'Y'))
 b=b.cut(recess).cut(cq.Solid.makeCylinder(1.2,37,(0,0,43)))
 a.put('Seat block',dark,b)
 a.put('Seat collar',teal,box((0,1.7,s+1.5),(24,25.2,3),1,'Z').cut(recess).cut(cq.Solid.makeCylinder(2.65,4,(0,0,s-.1))))
""" +s[en:]
s=s.replace(" a.Y('Coupling',gold,-5,14.25,87,5.6,2.85)",""" a.Y('Coupling',gold,-5,14.25,87,5.6,2.85)
 a.Z('Collet',steel,0,0,100.75,4.85,4)
 a.Z('PTFE clip',teal,0,0,104.5,5.2,1.65)
 a.Z('Ferrule',black,0,0,106.15,3.75,1.25)
 a.cube('Harness strain relief',black,(9,1,102.5),(7.25,8,5),1.5,'Z')
 a.Z('Wire sleeve',wire,9,1,104.5,3,4)""")
st=s.index('  a.wire(n,c0');en=s.index(' if fan:',st)
s=s[:st]+"""  p=[(9+y*.55,1,104),(10+y*.55,4,91),(11.3,y,76),(11.35,y,70)]
  if k=='B':p+=[(11.3,y,57),(11.3,y,46),(11.3,y+5,40),(10.6,10+y*.65,34),(10.65,10.9+y*.65,22),(10.5,10.9+y*.65,19)]
  else:p+=[(12.7,y,min(67,s+1)),(12.75,y,s-5),(12.7,y,s-14),(11.85,y,max(s-24,18)),(11.55,y,max(s-26,16))]
  a.wire(n,c0,p,.84,70)
""" +s[en:]
s=s.replace("f={'Z':38.5,'B':37.2","f={'Z':38.5,'B':38.1")
s=s.replace("a.cube('Tool bar',black,(0,-42,95),(333,16,22)","a.cube('Tool bar',black,(0,-42,95),(331,16,22)")
s=s.replace("a.cube('Synchronous belt',black,(j*170.5,21,208),(4,6,226),1,'Z')","a.cube('Synchronous belt',black,(j*178,37,209),(4,3,224),1,'Z')")
s=s.replace("a.pin('Pulley',gold,(j*170.5,16,h),(j*170.5,26,h),5.6)","a.pin('Pulley',gold,(j*178,33,h),(j*178,41,h),5.6)")
s=s.replace("(-176,21,322),(176,21,322)","(-179,37,322),(179,37,322)").replace("(199,21,322)","(199,37,322)")
s=s.replace("j*179,23,326),(22,25,14","j*179,26.2,326),(22,31.4,14")
s=s.replace("if variant=='Lift':a.cube('Slider',red,(j*170,-42,98),(9,18,20),1.6)","""if variant=='Lift':
   a.cube('Slider',red,(j*169.55,-42,98),(7.9,18,20),1.6)
   a.cube('Belt clamp',gray,(j*169.55,-30,98),(6.3,13,13),1.4)""")
f.write_text(s)
f=Path('render.py');s=f.read_text().replace("k in 'ZAMEP'","k in 'BZHMPXG'").replace("ex=0,k='M'","ex=0,k='B'").replace("xx=tips[t]","xx=tips[t] if dy<85 else 0").replace("x+37,y+134,139","x+37,y+134,139")
s=s.replace("if t==i and active else","if t==i and active else")
f.write_text(s)
f=Path('stages.py');s=f.read_text().replace("1,2,99","1,0,99").replace("0,2,0,True","0,0,0,True").replace("0,2,70,False","0,0,70,False").replace('0,7,74],163,(920,1140)','0,7,72],176,(1180,1140)').replace('[0,-18,72],174,(1550,1140)','[0,-18,73],185,(1550,1140)').replace('0,71,83],247','0,71,87],269')
f.write_text(s)
