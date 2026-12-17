from screen import *
c,h=pickle.load(open('check.p','rb'))
d=pickle.load(open(dd.parent/'hw/10.pkl','rb'))
s={str(i):m.copy().apply_translation(-org) for i,n,col,b,m in d if b[0]<-161 and b[3]>-229 and b[2]<-109 and b[5]>-200 and b[4]>152 and b[1]<205}
print('hw',list(s))
a=cm(c);b=cm(s);tight(a,b,.04)
for i in [82,84,88,96,97]:
 print(i,[(j,round(gap(a['c'+str(i)],a['c'+str(j)]),2))for j in [82,84,88,96,97] if j!=i])
for i in [96,97,88,26]:
 g=ch(i)if i!=26 else q(i)
 print(i,box(g))
