from trilift import *
ar=Path(os.environ['AR'])
(ar/'Views').mkdir(exist_ok=True)
v.here=ar
for n in ['rearTie','rearOffset']:
 a=cq.importers.importStep(str(ar/'Analysis'/(n+'.step'))).val()
 rows=[('Rear',a,'46647a','z',2)]
 if n=='rearOffset':
    src=cq.importers.importStep(str(ar/'Analysis/rearTie.step')).val()
    rows=[('fork',src,'46647a','z',2),('rib',a.cut(src),'e9a23a','z',2)]
 v.picture(v.resample(rows),n,(.54,-1,-.5),(0,0,1),950,490,'eff4f6',1.12)
