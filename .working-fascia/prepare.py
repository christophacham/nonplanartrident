from pathlib import Path
p=Path("model.py")
s=p.read_text().replace('  # Accent follows','''  # clipped lower corners in the screen plane
  cut.append(strip(-24,3,[(i*x,t) for x,t in [(73.5,96.8),(81,89.3),(81,98),(73.5,98)]]))
  # Accent follows''')
s=s.replace('76.7,91.8','76.7,91.8').replace('(-79.4,-575),(-73,-580)','(-77.4,-573.6),(-72,-580)')
p.write_text(s)
