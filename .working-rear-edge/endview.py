from view import *
ren.SetUseSSAO(False)
def endshot(name):
 ren.RemoveAllViewProps()
 show(tm.load(name+'.stl'),'676d71')
 show(tm.load(F/'liveV_Right rear corner - half hex.stl'),'565d60')
 pic(name+'end',(-35,391,-533),(-.57,1,-.13),17,575,360)
for tag in sys.argv[1:]:endshot(tag)
