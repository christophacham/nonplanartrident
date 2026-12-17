from pathlib import Path
s=Path('sups.py').read_text().replace("tm.load(fn+str(i)+'.stl')","pose(tm.load(fn+str(i)+'.stl'),MX(180))")
s=s.replace("'support_threshold_angle':'32'","'support_threshold_angle':'29'")
Path('opens.py').write_text(s)
s=Path('toolpath.py').read_text().replace("    cen=tm.load(split+str(j)+'.stl').bounds.mean(0)","    v=tf.rotation_matrix(np.pi,[1,0,0]);t=v@t;cen=tm.load(split+str(j)+'.stl').apply_transform(v).bounds.mean(0)")
Path('toolcheck.py').write_text(s)
