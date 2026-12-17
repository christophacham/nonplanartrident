from pathlib import Path
import sys
base=sys.argv[1] if len(sys.argv)>1 else 'closed'
exec(Path('whyview.py').read_text().replace("'live'","'"+base+"'").split("if __name__")[0])
ren.SetLightFollowCamera(True)
l=vtk.vtkLight();l.SetLightTypeToHeadlight();l.SetIntensity(.82);ren.AddLight(l)
for i,x in enumerate([1,-1]):
 view('fix'+str(i),(159.5*x,4,-552),(-.33*x,1,.32),(-x,0,0),34,30)
 view('back'+str(i),(x*158,5,-552),(-.27*x,1,-.16),(0,0,1),36,0)
 view('front'+str(i),(x*155,0,-552),(-.3*x,-1,.13),(0,0,1),40,0)
