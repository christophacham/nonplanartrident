from pathlib import Path
s=Path('renderbase.py').read_text().replace(',195)',',-195)').replace('for y in [-1.95]:rect((x,y,2.1),(.20,.20,2.2),alu)','part("../flush/post"+str(1 if x>0 else -1),alu,.28,-195)')
s=s.replace("part('base16',alu,.35,-195)","part('base16',alu,.35,-195)\nfor k in (8,13):part('base'+str(k),rubber,.2,-195)")
s=s.replace("render('complete',(.82,-1,.225),(0,-.28,.68),6.31,(1700,742))","render('assembled',(.74,-1,.19),(0,-.16,.64),6.27,(1700,664))").replace("render('matched',(.81,1,.209),(0,.24,.72),6.18,(1700,674))","render('assembledrear',(.81,1,.181),(0,.10,.60),6.25,(1700,632))").replace("render('unbroken'","render('sidefinish'")
Path('rendertogether.py').write_text(s)
