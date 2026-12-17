from pathlib import Path
s=Path('inspectplates.py').read_text().replace("['Left','Right']","['Left','Right','Rear']").replace("z=zipfile.ZipFile('flankpack/H2S - '+side+' skirt.3mf')","z=zipfile.ZipFile(next(Path('Direct').glob('0? - '+side+'.3mf')))").replace("(1 if side=='Left' else 3)","dict(Left=1,Right=3,Rear=1)[side]").replace("'flushplate'+side","('directvar1' if side=='Right' else 'DDplate')+side")
exec(s)
