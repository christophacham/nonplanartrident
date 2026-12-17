from pathlib import Path
s=Path('stay.py').read_text().replace('(-244,278),(-258,278)','(-243,266),(-258,264.8)').replace('web=web.intersect(slope)','web=web.intersect(slope)\n web=cq.Workplane(obj=web).edges(">Z").fillet(.9).val()')
s=s.replace('return one(g)\n@lru_cache(None)\ndef fork','return one(g)\n@lru_cache(None)\ndef fork')
s=s[:s.index('def ties():')]+s[s.index('def loop2d():'):]
Path('stay.py').write_text(s)
