from pathlib import Path
s=Path('../.working-bed-cover/project.py').read_text().replace('Inside bed cable cover','2020 bed stay and WAGO holder').replace("p=[(170,79),(170,178),(91,259),(169,259),(241,259)]","p=[(145,160),(210,160)]").replace("sorted((out/'Print STLs').glob('*.stl'))","[out/'Bed cable stay.stl',out/'wago_221-412_mount.stl']")
Path('project.py').write_text(s)
s=Path('../.working-bed-cover/studio.sh').read_text().replace('Inside cover - one plate','T frame cable supports')
Path('studio.sh').write_text(s)
a=Path('../.working-bed-wire/draw.py').read_text().split('bed=cq.importers')[0].replace('from saved import *','from saved import flexref\nfrom package import *').replace('SetUseSSAO(True)','SetUseSSAO(False)')
Path('art.py').write_text(a)
