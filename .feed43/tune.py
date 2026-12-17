p=open('loose.py').read()
p=p.replace('us=t[-len(stations):];','us=t[-len(stations):]/20;').replace('us=x0[-len(stations):];','us=x0[-len(stations):]/20;').replace('@V,us]','@V,us*20]').replace('@V,gt]','@V,gt/20]').replace('(i-2.7,i+2.7)','(20*i-66,20*i+66)').replace('[1.3,12.,115.]','[2.,28.,365.]').replace('[265,300,460]','[190,260,430]').replace('[.9,8.,130.]','[1.5,28.,245.]').replace('[4,45,270]','[6,63,390]').replace('9.2 if k!=-1 else 22.','9.9 if k!=-1 else 14.')
p=p.replace('for k in (range(-1,121) if j==0','for k in (range(-1,121) if j==1')
open('tight.py','w').write(p)
