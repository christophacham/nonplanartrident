from pathlib import Path
s=Path('rendertogether.py').read_text()
s=s[:s.index('for k in [2,3]:')]+'''for k in [2,3]:
 part('trymesh'+str(k),plastic,0)
 for j in [0,1]:
  part('spacer'+str(j),grill,0) if k==3 else None
 part('directbolt'+str(k),alu,.04,-.6 if k==2 else 0)
for j in [0,1,2,3,5,6,8,9]:part('sidefan'+str(j),rubber,.06)
part('sunk4',plastic,0)
'''+s[s.index('def rect('):]
s=s[:s.index("render('assembled'")]+'''render('flushCombined',(.86,1,.19),(0,.08,.65),6.23,(1670,655))
render('flushSide',(1,.19,.19),(1.81,.015,.54),4.38,(1560,456))
render('flushDetail',(1,-.65,.34),(1.84,-.01,.52),1.95,(1150,550))
'''
Path('showdirect.py').write_text(s)
