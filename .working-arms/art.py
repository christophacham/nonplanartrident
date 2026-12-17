from show import *
ren.SetUseSSAO(False);ren.UseFXAAOn()
win.SetMultiSamples(4)
ren.SetBackground(.925,.939,.95);ren.SetBackground2(.986,.99,.995)
colors=[(.26,.281,.303),(.57,.62,.67),(.57,.62,.67),(.238,.42,.46),(.92,.029,.023)]+[(.105,.117,.138)]*2+[(.75,.48,.22)]*2+[(.12,.132,.15),(.78,.46,.216)]*4+[(.12,.135,.159)]*4+[(.47,.50,.53)]+[(.12,.16,.19)]*8+[(.78,.486,.188)]
def draw(n,c,shine=.2):
 a=show(n,c,shine)
 a.GetProperty().SetAmbient(.25)
 return a
def view(k,ver,detail=False):
 ren.RemoveAllViewProps()
 draw(ver+str(k),colors[0],.145)
 for j in range(1,31):
  if detail and j>4:continue
  if j in [6,8,10,12,14,16]:continue
  draw(('old' if ver in ['o','a','s','c'] and j<9 else 'obj')+str(k)+'_'+str(j),colors[j],.32 if j in [1,2,30] else .135)
 draw('ball',(.78,.542,.25),.55)
colors[6],colors[7]=colors[7],colors[6]
for k in [0,2]:
 view(k,'y')
 image('iso'+str(k),(.69,-1,.58),((-25 if k==0 else -37),-3,-13),47 if k==0 else 53,(1590,880))
 for ver in ['y','a','c','x','o']:
  view(k,ver)
  image('compare'+ver+str(k),(.16,-1,.22),((-6 if k==0 else -17),-3,-13),33.5,(1450,414))
 view(k,'cross',True)
 ren.RemoveAllViewProps()
 draw('cross'+str(k),(.264,.289,.303),.13)
 for i in [1,2,3]:draw("half"+str(i),colors[i])
 draw('ball',(.78,.542,.25),.44)
 image('hollow'+str(k),(1.,-.57,.255),(-24,-3,-12),41,(1024,780))
ren.RemoveAllViewProps()
for i in range(109):
 j=i-16
 index=j%31
 c=colors[index] if j>=0 else ((.548,.622,.706) if i==0 else ((.735,.779,.807) if i==5 else ((.77,.532,.227) if i>=10 else (.175,.187,.2))))
 draw('bed'+str(i),c,.19)
image('kit/Installed',(0.32,-1,.31),(-195,175,-340),144,(1940,1250))
image('front15',(0,-1,.045),(-195,175,-340),111,(1940,964))
