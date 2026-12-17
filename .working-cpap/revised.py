from pathlib import Path
s=Path('draft1/fork.py').read_text().replace(',26,',',18,').replace('return sweep([line((-34-off','return sweep([line((-34-off').replace('146.8 if not off else 149))],r)','146.8 if not off else 149))],r).rotate((0,18,0),(0,18,1),-44)').replace('(24,24,141)','(24,22,141)').replace('(30,23.5,134)','(30,21.5,134)').replace('(18,24.5,148)','(18,22.5,148)').replace('(6.6,18,146)','(6.6,18,146)')
Path('fork.py').write_text(s)
s=Path('draft1/support.py').read_text().replace('35.86','27.86').replace('39.1','36.9').replace('41.5','39.3').replace("g=a.fuse(stem).fuse(seat).cut(clear).cut(slot).clean()",'''relief=cyl((-58,18,166),X,14.30,39.7).rotate((0,18,0),(0,18,1),-44)
anchor=stem.fuse(seat).cut(clear).cut(slot).cut(relief)
g=a.fuse(anchor).clean()''').replace('# TPU keeper in tie slot and around the existing fin\'s narrow third step.','')
Path('support.py').write_text(s)
s=Path('draft1/route.py').read_text().replace('head=origin+b(-34,26,166)','''theta=radians(44)
u=b(-cos(theta),sin(theta),0)
head=origin+b(0,18,166)+34*u''').replace('u=b(-1,0,0)','').replace('r=92.0745\ncx=-254\ncy=head[1]+r','''p0=head+u*12
turn=70.
p1=p0+b(-turn*sin(theta),turn*(1-cos(theta)),0)
r=(363.4-p1[1])/2
cx=-279
cy=p1[1]+r''').replace('cx,head[1]','cx,p1[1]').replace('hose=[line(p,b(cx,p1[1],head[2]))]', '''hose=[arc(p,p1+b(turn*sin(theta/2),turn*(cos(theta/2)-1),0),p1),line(p1,b(cx,p1[1],head[2]))]''').replace('th=radians(24.26)','th=radians(0)').replace('a+b(0,0,21),a+b(-29.17,12.93,50.67),f+b(14.90,5.97,1),C+b(cos(th),-sin(th),0)*16.32','a+b(0,0,26),a+b(-17,22,33),f+b(41,7,-1),C+b(17,0,0)').replace('[36,100,166]','[15,90,165]').replace('along(h[:-1],1)-24', 'along(h[:-1],1)-24')
Path('route.py').write_text(s)
s=Path('draft1/seal.py').read_text().replace('cyl((-34.8,26,166),X,11,1.2)','cyl((-34.8,18,166),X,11,1.2).rotate((0,18,0),(0,18,1),-44)')
Path('seal.py').write_text(s)
