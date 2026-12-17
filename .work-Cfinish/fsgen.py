from pathlib import Path
q=Path('../outputs/R2 250/Crossbow C/Source/36A Cutter travel.fs').read_text()
a=q.index('        if (size(allItems) == 20)')
b=q.index('        var drive = [];')
new=q[a:b]
i=new.index('                if (nearDock')
j=new.index('            }\n            if (size(rockerSet)')
new=new[:i]+'''                if (nearDock(mid,-363.242,25.81,-100.098) || nearDock(mid,-354.741,27.45,-101.733) || nearDock(mid,-358.437,23.55,-96.317) || nearDock(mid,-358.437,23.95,-96.317))
                    rockerSet = append(rockerSet, solid);
                if (nearDock(mid,-361.841,18.35,-89.911) || nearDock(mid,-366.530,22.05,-80.433) || nearDock(mid,-361.531,18.155,-92.007) || nearDock(mid,-366.530,19.05,-80.433))
                    crankSet = append(crankSet, solid);
''' +new[j:]
for x,y in [('== 20','== 24'),('!= 2','!= 4'),('22.15','22.56'),('35.127379748443','34.42806308912627'),('98.468411323749','96.82465861479702')]:
 new=new.replace(x,y)
q=q[:a]+new+q[a:]
Path('fs/adapter.txt').write_text(q)
Path('../outputs/R2 250/Printed Crossbow C/Source/36A Cutter travel.fs').write_text(q)
