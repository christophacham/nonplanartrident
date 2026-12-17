from pathlib import Path
s=Path('betterviz.py').read_text().split('render("rearcut"')[0]
s=s.replace("rect((0,.3,.55),(2.94,2.6,.64),grill)","""rect((0,.3,.55),(2.94,2.6,.64),grill)
for name in ['leftshell','rightshell']:part(name,plastic,.18,195)
for name in ['leftpad','rightpad']:part(name,red,.15,195)
part('rimblack',plastic,0,195);part('fineaccent',red,.08,195)
part('../flush/glass',display,.22,195) if os.path.exists('../flush/glass.stl') else part('glass',display,.1,195)
part('lcd',lcd,.02,195)
part('base16',alu,.35,195)
""")
s+='''
render('complete',(.82,-1,.225),(0,-.28,.68),6.31,(1700,742))
render('matched',(.81,1,.209),(0,.24,.72),6.18,(1700,674))
render('unbroken',(1,.13,.115),(1.89,0,.565),4.33,(1610,469))
'''
Path('renderbase.py').write_text(s)
