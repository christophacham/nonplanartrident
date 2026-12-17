from view import *
ren.SetUseSSAO(True);ren.SetSSAOBias(.32);ren.SetSSAORadius(4)
def scene(file,tag):
 ren.RemoveAllViewProps()
 a=tm.load(file)
 show(a,'41464c')
 for q in ['Left','Right']:
  show(tm.load(F/f'liveV_{q} rear corner - half hex.stl'),'3b4047')
  show(tm.load(F/f'liveV_{q} rear foot accent.stl'),'d51d19')
 for k in (235,248,251,231,250,258,261):
  show(tm.load(F/('Rplug%d.stl'%k)),'1d2c3b' if k in (235,248,251) else '637280')
 pic(tag+'socket',(-340,394,-551),(.36,1,-.14),82,660,425)
 pic(tag+'rim',(-54,394,-552),(-.55,1,-.28),80,660,430)
if __name__=='__main__':
 scene(F/'directCAD4.stl','old')
 scene(sys.argv[1]+'.stl','updated')
