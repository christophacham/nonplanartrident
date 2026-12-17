from pathlib import Path
p=Path('snap.py')
s=p.read_text().replace('from route import *','from route import *\nfrom routing import hook,bendctrl,dval')
s=s[:s.index(' def flex')]+''' p=bendctrl(m,dval(m))
'''+s[s.index(' vec=cq.Vector'):]
s=s.replace('z=-281+h*.5','z=-295.25+h*.5').replace('arc(p[-1],[-248,335.55+t,h-344-t],a)','curve(hook(m))')
s=s.replace("   if 'R91 ' in n or 'R155 ' in n:n='Saddle bolt '+n","").replace("   if 'R78 ' in n or 'R108 ' in n:n='Saddle spacer '+n","").replace("  if n.startswith('MZ'):n='CHECK '+n","")
p.write_text(s)
