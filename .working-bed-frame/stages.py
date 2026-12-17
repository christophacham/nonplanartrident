from pars import *
for n,(u,v) in edges.items():
 text=line(n).split(b"'")[1].decode()
 if 'T-Nut' in text or 'T-nut' in text or 'M5x16' in text or '5x16' in text or 'Drop-in' in text or 'Roll-In' in text:
  print(n,u,v,text)
