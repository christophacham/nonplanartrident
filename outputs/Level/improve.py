from pathlib import Path
import re
p=Path('testmodel/twin.py').read_text()
q=Path('testmodel/startflow.py').read_text()
offset=[0,2.05,4.23,5.73,6.26,6.15,5.50,4.55,3.45,2.39,1.5,.95,0]
p=re.sub('^offset=.*','offset='+str(offset),p,flags=re.M)
p=p.replace('TOP=296.6','TOP=300.0').replace('31.4,277','31.4,280.4').replace('29,277','29,280.4').replace('34.,280','34.,283.4')
p=p.replace('11.5,254).lineTo(27.9,213','11.5,245.4).lineTo(27.9,229')
for old,new in [('270.2','273.6'),('287.17056275','290.57056275'),('294.2','297.6'),('287.2','290.6'),('284.85685425','288.25685425'),('279.2','282.6')]:
 p=p.replace(old,new);q=q.replace(old,new)
q=q.replace('245,254,264','229,245.4,264').replace('[4,5,8,7,4,24,9,7,6,25,12]','[4,5,8,7,4,11,17,16,8,25,12]').replace('283,296,308,318','286.4,299.4,311.4,321.4').replace('277.2,284.3,291.1,300.','280.6,287.7,294.5,303.4').replace('254-t)/41','245.4-t)/16.4').replace('254-z)/41','245.4-z)/16.4')
p=p.replace('275,1.,1.4,4.6','275,1.,1.4,4.6')
Path('twin.py').write_text(p)
Path('Flow/flow.py').write_text(q)
