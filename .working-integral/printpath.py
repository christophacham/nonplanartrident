from pathlib import Path
s=Path('body.py').read_text()
s=s.replace('return np.array([(x0','return np.array([(x0') # preserve the bridge rim
s=s.replace(' return loft(r)',''' # Planar rear print datum, no suspended back wall.
 for i,r0 in enumerate(r):
  if i>=4:
   r0[4:6,1]=14.72
   r0[3,1]+=0.10;r0[6,1]+=0.10
 return loft(r)''').replace('48,14.56,175','48,14.555,175')
s=s.replace('97,25.07,','97,24.79,').replace('92.8,25.85','92.8,25.83').replace('86.8,26.0','86.8,25.92').replace('17.32,35.25','17.42,35.25')
Path('body2.py').write_text(s)
