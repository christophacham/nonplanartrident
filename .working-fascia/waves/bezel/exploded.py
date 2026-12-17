from pathlib import Path
src=Path('proof.py').read_text().replace('show(mode,(.87,.031,.028),.185)', 'show(mode,(.87,.031,.028),.185).SetPosition(89,0,0)').replace("show('fan',(.137,.154,.171),.09)","show('fan',(.16,.17,.19),.09).SetPosition(45,0,0)").replace("show(mode+'screw',(.095,.111,.132),.2)","show(mode+'screw',(.17,.19,.22),.22).SetPosition(143,0,0)").replace('outline.SetPosition(.1,0,0)','outline.SetPosition(45.1,0,0)')
exec(src.split('for dest,look,cen')[0])
for dest,look,cen,scale,wh in [('exploded',(.59,-1,.29),(-299,181,-352),182,(1250,1230))]:
 exec("if True:\n"+Path('render_wave.py').read_text().split('(1440,590))]:\n')[1])
