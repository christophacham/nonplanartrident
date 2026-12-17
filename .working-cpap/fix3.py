from pathlib import Path
s=Path('reach2.py').read_text().replace('  # keep the return',"""  # Rear-left 2020 corner post extends the full height.
  vx=np.maximum(p[:,0]+380,0);vy=np.maximum(380-p[:,1],0)
  rr=np.sqrt(vx*vx+vy*vy+1.e-8)
  er=np.maximum(0,13.15-rr)
  energy+=210*(er@er)
  gp[:,0]-=420*er/rr*vx
  gp[:,1]+=420*er/rr*vy
  # keep the return""")
Path('reach3.py').write_text(s)
p=Path('many48.py').read_text().replace('reach2','reach3').replace('48,name','44,name').replace("48,'normal'","44,'normal'").replace("b48_%d","motion%d")
Path('many3.py').write_text(p)
