from pathlib import Path
from generate import *
import sys
mode=sys.argv[1] if len(sys.argv)>1 else 'first'
def process():
 s=read('../flow/liveleft')
 fs=[f for f in s.Faces() if bounds(f)[0]==bounds(f)[1]==-359.6 and bounds(f)[4]>-300 and abs(f.Center().y-181)>35]
 assert len(fs)==6
 a=s.fuse(*[cq.Solid.extrudeLinear(f.outerWire(),[],(1,0,0)) for f in fs]).clean()
 assert a.isValid()
 print(a.Volume(),len(a.Faces()))
 a.exportStl('newblack.stl',.007,.08,relative=False)
 a.exportBrep('newblack.brep')
if mode=='first' and not Path('newblack.stl').exists():process()
s=tr.load(('newblack' if mode=='first' else 'liveleft')+'.stl')
exec(Path('finishrender.py').read_text().split('s=tr.load')[1].split('\n',1)[1].split('src=Path')[0])
src=Path('render_wave.py').read_text().split('a=show')[0].replace('UseSSAO(True)','UseSSAO(False)')
exec(src)
show('occluded',(.108,.114,.125),.018)
show('housing',(.276,.302,.325),.15)
show('fan',(.137,.154,.171),.09)
show(mode,(.87,.031,.028),.185)
show(mode+'screw',(.095,.111,.132),.2)
reader=vtk.vtkSTLReader();reader.SetFileName('fan.stl')
edges=vtk.vtkFeatureEdges();edges.SetInputConnection(reader.GetOutputPort());edges.FeatureEdgesOn();edges.SetFeatureAngle(30);edges.ColoringOff()
mapper=vtk.vtkPolyDataMapper();mapper.SetInputConnection(edges.GetOutputPort());mapper.ScalarVisibilityOff()
outline=vtk.vtkActor();outline.SetMapper(mapper); outline.GetProperty().SetLineWidth(1.8);outline.GetProperty().SetColor(.025,.03,.04);outline.SetPosition(.1,0,0);ren.AddActor(outline)
cam=ren.GetActiveCamera();cam.ParallelProjectionOn()
for dest,look,cen,scale,wh in [
 (mode+'preview',(1,-.29,.24),(-368,181,-350),173,(1000,1240)),
 (mode+'close',(1,-.21,.23),(-361,181,-326),125,(1320,1200)),
 (mode+'straight',(1,0,.03),(-359,181,-322),124,(970,920))]:
 exec("if True:\n"+Path('render_wave.py').read_text().split('(1440,590))]:\n')[1])
