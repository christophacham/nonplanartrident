from pathlib import Path
s=Path('initial.py').read_text()
s=s[:s.index(' # Taper toward')] +s[s.index(' g=flange.fuse'):]
s=s[:s.index(" web=")]+""" web=tr.poly('XY',[(-258,256),(-243,252.5),(-217,250.8),(-208,250.8),(-208,265.7),(-244,278),(-258,278)],-326.75,-317.25,2.1)
 slope=tr.poly('XZ',[(-270,-319.95),(-251,-319.95),(-215,-326.75),(-202,-326.75),(-202,-305),(-270,-305)],-292,-225)
 web=web.intersect(slope)
"""+s[s.index(" g=flange.fuse"):]
s=s.replace(" g=flange.fuse(cradle,web).clean()"," g=flange.fuse(web).clean().fuse(cradle).clean()")
s=s[:s.index(' from forks import profile')]+""" from root_new import formed
 g=put(formed(2),2)
"""+s[s.index(' # Diagonal'):]
Path('stay.py').write_text(s)
