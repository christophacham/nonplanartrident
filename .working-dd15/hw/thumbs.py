from catalog20 import *
from render import actor, rgb, vtk, vn, Image
bg='#182328'
exec('def cad'+Path('../mockcam.py').read_text().split('def cad')[1].split('def sheet')[0].replace('win.SetOffScreenRendering(1)','win.SetOffScreenRendering(1);win.SetAlphaBitPlanes(1)').replace('ren.SetBackground(rgb(bg))','ren.SetBackground(rgb(bg));ren.SetBackgroundAlpha(0)').replace('snap.SetInput(win)','snap.SetInputBufferTypeToRGBA();snap.SetInput(win)').replace('reshape(h,w,3)','reshape(h,w,4)').replace('SetAmbient(.35)','SetAmbient(.48)'))
for k in codes20:
 p=[(mesh20(i),'#'+col20(i)) for i in ids20[k]]
 h=seat[k]*.5
 a=cad(p,(100,-350,h+45),(0,0,h),h*1.16,244,400,False)
 Image.fromarray(a).resize((122,200),Image.Resampling.LANCZOS).save('/home/redbull/.codex/worktrees/hardware/nonplanarslicer.com/public/hardware/head'+code(k)+'.webp',quality=92)
