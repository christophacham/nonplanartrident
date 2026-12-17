from pathlib import Path
t=Path('../FullTilt/seat.py').read_text()
t=t.replace("prefix='FE'+str(k)+'_'+str(h)","prefix=sys.argv[3]+'_'+str(h)").replace("str(HERE/'STEP parts'/(LABELS[k]+' carriage.step'))","sys.argv[3]+'.step'").replace('for pos in [*np.arange(-12.,28.,2.),27.465,27.5,28.]:','for pos in ([-11.39,0.,12.,27.465] if k==2 else [-8.28,0.,12.,27.955]):').replace('if k==2 and pos==27.465: np.savez_compressed("rear30.npz",','if pos>27: np.savez_compressed(prefix+".npz",')
t=t[:t.index('if k==2:np.savez_compressed')]
Path('runfe.py').write_text(t)
