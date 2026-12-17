from pathlib import Path
s=Path('upgrademf.py').read_text().replace("('Zplate' if idx<4 else 'Uplate')+side","'directvar1'+side").replace("upgrade/","Direct/")
s=s[:s.index('if idx<3:')]+"""m=[(side+' skirt',170,160)]
if idx==2:m.extend([('Right fan spacer x2',49,251),('Right fan spacer x2',291,69)])
"""+s[s.index('for name,x,y in m:'):]
exec(s)
