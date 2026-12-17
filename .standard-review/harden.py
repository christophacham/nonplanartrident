from fit import *
for k in keys:
 src=root/'.alps-lift'/(k+'-body.pkl')
 if src.exists():src.replace(k+'-body.pkl')
p=Path('fit.py')
p.write_text(p.read_text().replace('from local import *','from local import *\nfrom inspection import save,load') if 'from inspection import save,load' not in p.read_text() else p.read_text())
print('rows',len(open('sweep.csv').readlines())-1)
