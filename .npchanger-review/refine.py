from pathlib import Path
p=Path('geom.py');s=p.read_text()
s=s.replace("a.cube('Receiver stanchion',dark,(0,-36.2,50),(12,5.2,105),1.8)","""for j in [-1,1]:
  a.cube('Dock arm',gray,(j*13.8,-36.45,48),(3.5,6,96),1.4)
  a.cube('Pad shoulder',dark,(j*13.8,-36.45,4),(4.25,6.8,12),1.4)
 a.cube('Lower tie',dark,(0,-36.45,-2.2),(31.8,7.1,4.4),1.45,'Z')""")
s=s.replace("(-179,-102,95),(179,-102,95)","(-179,-102,116),(179,-102,116)").replace("a.bolt(j*190,-28,105)","a.cube('Belt drive',black,(j*179,-100,107),(16,18,28),2.8,'X')\n   a.bolt(j*190,-28,105)")
s=s.replace("a.cube('Tool bar',black,(0,-42,95),(342,16,24)","a.cube('Tool bar',black,(0,-42,95),(333,16,22)")
s=s.replace("a.cube('Slider',red,(j*172.5,-42,98),(10.5,18,20),1.6)","a.cube('Slider',red,(j*170,-42,98),(9,18,20),1.6)")
s=s.replace("(j*181.8,12,187),(7,4,23)","(j*181.8,12,185),(7,4,19)")
s=s.replace("a.cube('Upper socket',gray","a.cube('Upper socket',gray")
s=s.replace("a.Y('Hob hub',steel,x,-12.1,87,4.5,.3)","a.Y('Hob hub',gray,x,-12.1,87,4.5,.3)").replace("a.Y('Hub bolt',black,x,-12.3,87,2.1,.3,6)","a.Y('Hub bolt',steel,x,-12.3,87,1.75,.3,6)")
s=s.replace("a.cube('Fan anchor',red,(side*12.45,-11,71.5),(2.9,14,5.0),1,'Z')","a.cube('Fan anchor',red,(side*12.45,-11,71.5),(2.9,14,5.0),1,'Z')")
s=s.replace("a.cube('Seat block',dark,(0,2,(74+s)/2),(23.5,25.4,74-s),2,'Z')","a.cube('Seat block',dark,(0,2,(74.5+s)/2),(23.5,25.4,74.5-s),2,'Z')")
s=s.replace("a.cube('Cartridge spine',gray,(0,16.25,62),(24,3.5,77),2.5)","a.cube('Cartridge spine',gray,(0,16.25,62),(24,3.5,77),2.5)")
st=s.index(" a.wire('Sensor lead'");en=s.index(" if fan:",st)
s=s[:st]+""" # Paired cable envelopes end outside the hotend. The final crimp and strain relief are tool-specific.
 for y,n,c0 in [(-1.9,'Sensor lead',wire),(1.9,'Heater lead',wine)]:
  a.wire(n,c0,[(9+y*.55,1,104),(10+y*.55,4,91),(11.4,y,76),(12.9,y,68),(12.9,y,s),(12.85,y,s-15),(12.3,y,max(s-24,18)),(11.9,y,max(s-26,16))],.88,55)
""" +s[en:]
p.write_text(s)
