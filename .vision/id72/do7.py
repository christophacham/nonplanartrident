from pathlib import Path
s=Path('sweep6.py').read_text().replace('rev=6','rev=7')
s=s.replace(' # central mount pad',''' # Keep the full flat land on the slot lips. Set back the edges by 0.32 to clear
 # extrusion radii, end curls and elephant foot without moving the screw datum.
 if rev>=7:
  side=unit(np.cross(Z,n))
  low,high={'C':(-8.1,8.1),'E':(-8.05,8.05),'F':(-8.05,8.05),'G':(-8.05,6.05)}[k]
  # side = cross(Z,n), positive Y at G and positive X on the front posts
  mid=a+Z*((upper+lower)*.5)
  land=B(mid+side*((high+low)/2),[high-low,upper-lower+9,4],1.4,x=side,n=n)
  trim=B(mid-.34*n,[32,upper-lower+38,1.32],0,x=side,n=n).cut(land)
  g=g.cut(trim).clean()
 # central mount pad''')
Path('arm.py').write_text(s)
