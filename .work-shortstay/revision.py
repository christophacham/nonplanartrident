from pathlib import Path
s=Path('keep1.py').read_text()
a=Path('alt2.py').read_text().split('def compact2():')[1].replace(' return one(g.cut',' g=one(g.cut')
a+="""
 eds=[ed for ed in g.Edges() if abs(ed.Center().x+212)<1e-4 and abs(ed.Center().z+315.55)<.001 and ed.Length()>6]
 return one(cq.Workplane(obj=g).newObject(eds).fillet(1.15).val())
"""
s=s[:s.index('def compact():')]+'def compact():'+a+s[s.index('@lru_cache(None)\ndef fork'):]
Path('stay.py').write_text(s)
