from pathlib import Path
s=Path('illum/opt.py').read_text()
s=s.replace("c[0]=11","c[0]=7").replace("c[1]=147","c[1]=147;c[0]=-430").replace("344,-247","344,-260").replace("'tailL':-12,'tailR':-12","'tailL':0,'tailR':0")
s=s.replace("'illum/g'","'illum/h'")
Path('illum/final.py').write_text(s)
s=Path('illum/dist.py').read_text().replace('from opt import','from final import').replace('for key in keys[2:]:', 'for key in keys:').replace('for k in keys[:5]','for k in keys').replace("  for k,(v,f)in [('frame',D['fixed']),('kit',fuse(src))]:","  for k,(v,f)in [('frame',D['fixed']),('kit',fuse(src))]:")
Path('illum/check.py').write_text(s)
