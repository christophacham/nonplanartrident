from pathlib import Path
p=Path("slicing.py")
s=p.read_text()
s=s[:s.index("if plate=='Fit':jobs")]+"""if plate=='Fit':jobs=[(1,160,155)]
elif plate=='Red':jobs=[(0,160,155)]
else:raise ValueError(plate)
"""+s[s.index('t=[]'):]
s=s.replace('if i==0:m.apply_transform','if i==0:m.apply_transform')
p.write_text(s)
p=Path("elastic.py")
s=p.read_text().replace('V24 slide. mm, MPa, N. python strength.py loaded 1.2','39C axial screw slide. mm, MPa, N. python elastic.py loaded 1.1')
s=s.replace('seat=(np.abs(np.hypot(x-33.56,y-27.45)-1.54)<.02)&(z>=95)&(z<100.76)','''seat=(np.abs(np.hypot(x-33.56,y-27.2)-2.002)<.022)&(z>=98.59)&(z<102.61)''').replace('upper=seat&(z>99.65)','upper=seat&(z>101.65)').replace('lower=seat&(z<96.2)','lower=seat&(z<99.55)')
s=s.replace('transverse pin force on the bore','Side force on the screw, borne only by the insert')
p.write_text(s)
