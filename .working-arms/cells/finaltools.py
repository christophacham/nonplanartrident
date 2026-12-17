from pathlib import Path
f=Path('../thumbtest.py').read_text().replace('../.working-fascia','../../.working-fascia')
f=f.replace("exec(src)", """if sys.argv[1].startswith('V_'):
 name={'V_Max':'Reinforced','V_Lite':'Light','V_Mid':'Balanced','V_D':'Standard'}[sys.argv[1]]
 src=src.replace('three black arms',name+' arms')
exec(src)""")
Path('thumb.py').write_text(f)
