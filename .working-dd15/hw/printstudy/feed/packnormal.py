from pathlib import Path
s=Path('make.py').read_text().split('\nexec(src)')[0]
s=s.replace("add(m,'static',black if i in (675,676,686)", "add(m,'static_spool',black if i in (675,676,686)")
s+="""
src=src.replace('if i not in (12,15,16,22):continue','if i not in (12,15,16,19,21,22,23,24):continue').replace('else black;limit=2700','else silver if i in (19,21,23,24) else black;limit=12500 if i==22 else 2700')
exec(src)
"""
Path('normal.py').write_text(s)
