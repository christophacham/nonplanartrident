import numpy as np,pickle
m=next(m.copy() for i,n,c,b,m in pickle.load(open('../.working-dd15/hw/10.pkl','rb')) if i==488)
m.merge_vertices()
s=m.section([0,1,0],[-390,162,-30])
q=[p[:,[0,2]]*[1,-1]+[390,-40]for p in s.discrete]
print([(len(p),p.min(0),p.max(0))for p in q])
pickle.dump(q,open('rail.p','wb'))
