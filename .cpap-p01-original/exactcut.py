from examine import *
for k,(s,col,local) in getParts('35','37').items():
 if not any(w in k for w in ('cassette','band','riser','fork')):continue
 m=mesh(s);print(k,m.is_watertight,len(m.split(only_watertight=False)),m.euler_number,bounds(s))
