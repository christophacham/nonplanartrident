from trilift import *
import re
ar=Path(os.environ['AR'])/'Analysis'
cq.exporters.export(nf.formed(0),str(ar/'front120.step'))
with (ar/'bodies.csv').open('w')as f:
 w=csv.writer(f);w.writerow(['name','mode','station','volume_cm3','x','y','z','density','grams'])
 for n,g,c,m,k in revised():
    n=re.sub(' [0-9]{3}$','',n)
    d=7.85
    if any(a in n for a in ['Arm ','Angle ','MIC6','Roll carrier','Upper accessory','Stand-off']):d=2.7
    if any(a in n for a in ['Compact cable stay','Rail stop','Z fork','Rear tie','MultiHead mount','R38','R147']):d=1.07
    if any(a in n for a in ['T8 flange','bronze bush']):d=8.5
    if 'magnet' in n:d=3.8
    if 'heater' in n:d=1.35
    if n in ['Bed fitting R152','Bed fitting R165','Bed fitting R219']:d=2.4
    vol=g.Volume()/1000
    w.writerow([n,m,k,vol,*g.Center().toTuple(),d,vol*d])
