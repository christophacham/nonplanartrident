from pathlib import Path
s=Path('raw.py').read_text().replace("print('loaded',len(g.Solids()),flush=True)","g.exportBrep('chassis.brep'); print('loaded',len(g.Solids()),flush=True)").replace('raw.txt','fallback.txt')
exec(s)
