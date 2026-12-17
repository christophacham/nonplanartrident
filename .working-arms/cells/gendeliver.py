from pathlib import Path
a=Path('../deliver.py').read_text()
a=a.replace("m.body_count==1","m.body_count>=1 and sum(p.volume>0 for p in m.split())==1").replace("f'y{k}.brep'","f'V{k}.brep'").replace("../.working-fascia/","../../.working-fascia/").replace(" L=inputs('y')"," L=inputs('V')").replace("R2 70 mm lift","R2 cellular lift").replace('exec(src)','from prepare import edit\n exec(src.replace(" objs=\'\'"," edit(d,4,5,0)\\n objs=\'\'"))')
Path('deliver0.py').write_text(a)
b=Path('../sample.py').read_text().replace('from deliver import','from deliver0 import').replace('y2.brep','V2.brep').replace("../.working-fascia/","../../.working-fascia/").replace('exec(src)','from prepare import edit\nexec(src.replace(" objs=\'\'"," edit(d,9,10,0)\\n objs=\'\'"))')
Path('sample0.py').write_text(b)
