from pathlib import Path
s=Path('inspectplates.py').read_text().replace("['Left','Right']","['Left','Right','Rear','Mesh']").replace("z=zipfile.ZipFile('flankpack/H2S - '+side+' skirt.3mf')","z=zipfile.ZipFile(next(Path('upgrade').glob('0? - '+side+'.3mf')))").replace("(1 if side=='Left' else 3)","dict(Left=4,Right=6,Rear=1,Mesh=4)[side]").replace("'flushplate'+side","('Uplate' if side=='Mesh' else 'Zplate')+side")
exec(s)
