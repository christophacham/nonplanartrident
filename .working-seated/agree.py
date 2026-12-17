from pathlib import Path
s=Path('assemble.py').read_text()
s=s.replace('crun12.json','clast.json').replace('pick=[1','pick=[22,485,458,1').replace("for line in open('w10'):","for line in [*open('w10'),*open('wlast')]:")
Path('assemble.py').write_text(s)
s=Path('makekit.py').read_text().replace('run13','last');Path('lastkit.py').write_text(s)
