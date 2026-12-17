from pathlib import Path
for fi in ['images.py','viewer.js','bundle.py','test.cjs','shell.html']:
 s=Path(fi).read_text().replace('kitK/','kitM/').replace('K{k}.brep','M{k}.brep').replace("'K'","'M'").replace('data-mode=K','data-mode=M').replace('K:[','M:[').replace("draw('half'","draw('track'").replace("K_pkg","M_pkg")
 s=s.replace("243.6 g","243.7 g").replace('10 h 14 min','10 h 15 min').replace('measured travel','modeled travel')
 Path('m'+fi).write_text(s)
