from pathlib import Path
s=Path('tune.py').read_text()
s=s.replace(" mass[k]=m",""" if k in ['F00','F01','F02','K01','Z0','Z1','S01','K02','K03','K04','K05']:m[1]=0.
 if k in ['PU1','K01']:m[-2]=0.
 if k=='PU2':m[1]=0.
 if k.startswith('FL'):m[5,2]=1
 mass[k]=m""")
s=s.replace(" A=coo_matrix",'''  # Encourage a single layer at the web plane, yield at local crossings or a clamp.
  if step<17:
   for j,x0 in enumerate(R[k]['path']):
    if x0[1]<25 or j==0 or j==len(R[k]['path'])-1 or not mass[k][j,2]:continue
    depth=-508-x0[2]-radi[k]
    if depth<.12:continue
    if depth>27 or k in ('A01','A33','A34','A35','S12','F10','F11','F12') or (k.startswith('Z')and j>=len(R[k]['path'])-4):continue
    if k.startswith('D0') and j in (1,9):continue
    if k.startswith('FL') and j<5:continue
    if k.startswith('FR') and j<2:continue
    if k.startswith('B') and j>=len(R[k]['path'])-4:continue
    w= .18 if step<12 else .09
    constraint([start[k]+j*3+2],[mass[k][j,2]],min(2.15,depth-.1),w)
 A=coo_matrix''').replace('if t==0 and st>=4','if t==0 and st>=19').replace('range(29)','range(37)')
Path('seat.py').write_text(s)
