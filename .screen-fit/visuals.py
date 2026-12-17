from pathlib import Path
s=Path('render.py').read_text().replace('\nren.RemoveAllLights()','\nren.SetSSAOBlur(True);ren.SetSSAORadius(2.6);ren.SetSSAOBias(.16);ren.SetSSAOKernelSize(160)\nren.RemoveAllLights()')
s=s.replace("for i in [1,0]:","for i in [1]:").replace("pic('kit/Installed'", "pic('kit/Front mesh',(0,-24,-555),(0,-1,0),92,1638,360)\n  pic('kit/Installed'")
s=s.replace("pic('corner'+str(i)", "pic('angle'+str(i)")
exec(s)
