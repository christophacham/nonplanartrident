from revise import *
t=loadb('carrier')
for i,f in enumerate(t.Faces()):
 b=bb(f)
 if b[1]>150 and b[3]>9.999 and b[2]>9.999 and f.Area()>1:
  print(i,'area',f.Area(),b)
  for w in f.Wires():
   print(len(w.Vertices()),' '.join('%g/%g'%(round(v.X,2),round(v.Z,2)) for v in w.Vertices() if v.X>144))
