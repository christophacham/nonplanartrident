from pathlib import Path
s=Path('inspectplates.py').read_text()
s=s.replace("for side in ['Left','Right']:","for side in ['Left','Right','Rear']:").replace("'flankpack/H2S - '+side+' skirt.3mf'","next(Path('Direct').glob('0? - '+side+'.3mf'))").replace("1 if side=='Left' else 3","3 if side=='Right' else 1").replace('flushplate','DDplate')
exec(s)
