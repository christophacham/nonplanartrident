from pathlib import Path
import os
src=Path(os.environ['FF'])/'Source'
s=Path('stage1.py').read_text().replace('(-79,31.6),(-53,4.05),(-30,4.05)','(-71,31.6),(-52,4.3),(-30,4.05)').replace('[(18,[top[1]]),(12,[top[2]]),(55,[top[3]])]','[(15,[top[1]]),(9,[top[2]]),(46,[top[3]])]').replace('ends=[(1.6,[pts[0],pts[1],pts[-1]])','pts[2]=(-119.3,-11.2);pts[3]=(-119.3,11.4)\n        ends=[(1.6,[pts[0],pts[1],pts[-1]])')
s=s.replace('for k in [0,2]:','for k in [2]:').replace("'rearRev'","'rearHigh'")
(src/'high.py').write_text(s)
s=s.replace("def planform(rear):","def baseZ(rear):return -18 if rear else -13\ndef planform(rear):").replace("(0,0,-13)).polyline(pts)","(0,0,baseZ(rear))).polyline(pts)").replace("-60,60,-13,43","-60,60,baseZ(rear),43").replace("under=(-18,-13)","under=(-23 if rear else -18,baseZ(rear))").replace("lineTo(-150,-13)","lineTo(-150,baseZ(rear))").replace("return one(g.cut(*tools))","if k==2:tools.append(post(-102.2,0,-30,-13,12.2))\n    return one(g.cut(*tools))").replace("'rearHigh'","'rearDeep'")
(src/'deep.py').write_text(s)
