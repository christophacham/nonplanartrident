# Functions run in the same frame as the skirt
from layout import *
def plan(z,Z,pts):
 return c.Solid.extrudeLinear(c.Wire.makePolygon([(x,y,z) for x,y in pts],close=True),[],(0,0,Z-z))
def side(x,X,pts):
 return c.Solid.extrudeLinear(c.Wire.makePolygon([(x,y,z) for y,z in pts],close=True),[],(X-x,0,0))
def hood(body,colors):
 outer=[(-77,-42),(-94,-42),(-119,-31),(-136,-10),(-138,-4),(-138,12),(-77,12)]
 inner=[(-73,-39.4),(-93.5,-39.4),(-117.4,-28.9),(-133.6,-8.7),(-135.4,-3.5),(-135.4,14),(-73,14)]
 roof=[(-43,-551),(-10,-531.2),(-5.8,-531.2),(-5.8,-545),(13,-545),(13,-576.9),(10,-576.9),(0,-582),(-43,-582)]
 hollow=[(-40,-552.3),(-9,-533.7),(-8.5,-533.7),(-8.5,-547.5),(15,-547.5),(15,-574.4),(10,-574.4),(0,-579.5),(-40,-579.5)]
 shell=plan(-590,-525,outer).intersect(side(-142,-74,roof))
 void=plan(-590,-525,inner).intersect(side(-142,-72,hollow))
 # Downstream saddle, tie entrances on either side
 deck=[(-138,8),(-100,8),(-100,37),(-104,41),(-134,41),(-138,37)]
 add=[shell,plan(-576.9,-573,deck)]
 for x in [-133.9,-126.9,-119.9,-112.9,-105.9]:
  add.append(box(x-.7,x+.7,12,37,-574,-571.4))
 # cover the port opening at front edge and add support underneath the connectors
 add.extend([box(-79,-73.6,-45,-38.5,-581,-552),box(-77.5,-49,-40,1,-582,-579.5)])
 body=body.fuse(*add).clean()
 # scalloped transition into cradle
 cuts=[void,box(-96,-82,-4,14,-558,-526),box(-136.95,-134.95,26,30.5,-580,-569),box(-104.8,-102.8,26,30.5,-580,-569)]
 # clearance in front of wing for cable path and tie seats
 for x in [-130.4,-123.4,-116.4,-109.4]:
  cuts.append(box(x-3,x+3,10,42,-574.4,-572.6))
 body=body.cut(*cuts).clean()
 print('hood',body.isValid(),len(body.Solids()))
 return body
