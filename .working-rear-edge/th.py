import os
from pathlib import Path
F=Path(os.environ['F'])
exec((F/'doneplates.py').read_text().replace("Path('upgrademf.py')","(F/'upgrademf.py')").replace("exec(s)","exec(s.replace('../render.py',str(F.parent/'render.py')).replace('Rear grille','Rear skirt'))"))
