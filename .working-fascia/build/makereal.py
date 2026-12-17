from pathlib import Path
s=Path('flank.py').read_text()
s=s.replace('o.cut(plane).clean()','o.cut(plane)').replace('t.fuse(*pads).clean().cut(*holes).clean()','t.fuse(*pads).cut(*holes)')
Path('flushside.py').write_text(s)
