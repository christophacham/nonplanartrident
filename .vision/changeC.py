from pathlib import Path
p=Path('imx.py');s=Path('oldimx.py').read_text();s=s[:s.index("  holes=[a+Z*b for b in (-196")] +"""  a=np.array([-399.99970015,390.,0]);n=-X
  holes=[a+Z*b for b in (-85,-135)]
  plate=B(a+2*n-110*Z,[18,64,4],1.9,x=Y,n=X)
  base=bridge(a+n*3.5,a+n*23,-98,-99,-122,-120,15.5)
  t=np.array([-451,355,0])
  reach=bridge(a+n*15,t,-100,-101,-120,-117,16)
  rise=bridge(t+[4,3,0],[-471,339,0],-101,-78,-117,-94,16)
  post=base.fuse(reach,rise)
""" +s[s.index(" else:\n  h=-222"):]
s=s.replace("np.array([0.,399.99970015,0]) if k=='C' else ","").replace("n=Y if k=='C' else -Y","n=-Y")
p.write_text(s)
p=Path('ibuild.py');s=p.read_text().replace('Rear right','Rear left').replace('477,478,480','477,479,480').replace('rotation_matrix(np.pi/2,[1,0,0])','rotation_matrix(-np.pi/2,[1,0,0])');p.write_text(s)
p=Path('ilabels.py');p.write_text(p.read_text().replace('Rear right facing rear\',176,225','Rear left facing left\',65,115'))
p=Path('irender.py');p.write_text(p.read_text().replace('Rear right     /     Back wall and reverse view','Rear left     /     Back wall and gantry').replace('Open back','Rear panel fitted'))
p=Path('irig.py');p.write_text(p.read_text().replace('[730,1390,337]','[-1170,1150,392]').replace('Open frame','Black rear panel fitted').replace('C looks past the drive and hose through the open back.','C looks through the left opening above the side rail.'))
p=Path('imodel.py');p.write_text(p.read_text().replace('Rear right','Rear left').replace('Open rear required','Above the open left side').replace('[200,46,-230],[34,-26,10],39','[232,60,-265],[44,-26,-2],42').replace('[-193,0,-239],[-28,-33,14],40','[-221,28,-262],[-39,-37,1],43').replace('[-165,52,-190],[-12,-20,21],35','[-159,57,-207],[-36,-29,34],37'))
