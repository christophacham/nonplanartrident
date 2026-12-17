from pathlib import Path
s=Path("generator.py").read_text().replace("src=here.parent/'shape'","src=here.parents[1]/'.alps-cooling/shape'").replace("def tilt(x,y,z):return 0","""slope=float(sys.argv[6]) if len(sys.argv)>6 else 20.
args.tilt=slope
tan=np.tan(np.deg2rad(slope))
def tilt(x,y,z):return tan*x*np.maximum(0.,(26-z)/26.2)""").replace("coord=(abs(X) if two else X,Y,Z)","coord=(abs(X) if two else X,Y,Z+tilt(X,Y,Z))").replace("np.ix_(*map(mid,(x,y,z)))","np.ix_(*map(mid,(x,y,z)))").replace("+(Z-20.085)**2","+(Z+tilt(X,Y,Z)-20.085)**2").replace("(Y<18)&(Z>=23.5)","(Y<18)&(Z+tilt(X,Y,Z)>=23.5)").replace("tilt=0,pitch=0,k0","tilt=slope,pitch=0,k0").replace("purgeWrite 3","purgeWrite 4").replace("nNonOrthogonalCorrectors 0","nNonOrthogonalCorrectors 1")
s=s.replace("(.36,.74,.62,1.42)","(.36,.82,.69,1.55)").replace("(97.589799,1.4","(97.589799,1.65")
Path("generator.py").write_text(s)
p=Path("analyze.py");s=p.read_text().replace(" speeds=np.linalg.norm(ui((ax,ay,np.full_like(ax,.35))),axis=2)",""" # Measure in the plane at 0.55 mm normal distance from the tilted sheet
 angle=np.deg2rad(float(a['tilt']))
 dx=ax*np.cos(angle)-.55*np.sin(angle)
 dz=ax*np.sin(angle)+.55*np.cos(angle)-.20
 zeta=(dz-26*np.tan(angle)*dx/26.2)/(1-np.tan(angle)*dx/26.2)
 speeds=np.linalg.norm(ui((dx,ay,zeta)),axis=2)""")
p.write_text(s)
