from pathlib import Path
s=Path('geo.py').read_text()
key=next(l for l in s.splitlines()if 'g=g.fuse(box((-186.1' in l)
s=s.replace(key+'\n','').replace(' # Recesses',key+'\n # Recesses')
s=s.replace('(-167.85,305),(-167.75,316)','(-168.98,305),(-168.95,316)')
s=s.replace("(-186,278.65,-312.1),(-169.,291.5,-303.7)","(-186,278.65,-312.1),(-170.,290.5,-303.7)")
Path('geo.py').write_text(s)
