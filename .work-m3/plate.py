from pathlib import Path
import os,sys
s=Path('../.screw39/slicing.py').read_text()
s=s[:s.index('outdir=')]+"""outdir=Path(os.environ['OUT'])
name='39F M3 - Dual 4010 fixed stop'
files=list(outdir.glob('*.stl'))
jobs=[(0,170,160)]
"""+s[s.index('t=[]'):]
s=s.replace("if plate=='Solid':","if True:")
s=s.replace("'0.16' if plate","'0.20' if plate")
s=s.replace("if plate=='Red':d['filament_colour'][0]='#CB202B'","d['filament_colour'][0]='#F45524'")
exec(s)
