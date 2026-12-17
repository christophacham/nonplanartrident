from whole import *
im=Image.new('RGB',(1456,812))
for j,xy in enumerate([(11,0),(0,0),(0,10.32718)]):
 g=geometry(state(*xy),'detail')
 for k,eye in enumerate(([1,.44,.04],[1,.05,.13],[1,.29,-.12],[1,.55,.3])):
  v=draw(g,eye,[25,22,106],75,(364,270),1)
  im.paste(v,(364*k,270*j))
im.save(tmp/'shots.png')
