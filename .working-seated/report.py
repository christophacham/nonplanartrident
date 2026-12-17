from setup import *
init(sys.argv[1])
For=['P0','D1','K','FL','PU','F0','C','A3','S1','S0','M0','A0','Z']
for k,o in R.items():
 if any(k.startswith(v)for v in For) and k not in ['P05','M01','M02','M03','FL2','FL3','FL4']:
  print(k,' '.join('/'.join(str(int(round(t))) for t in (-x,y,-z-508))for x,y,z in o['path']))
