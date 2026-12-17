# Functions run in the same frame as the skirt
from layout import *
def plan(z,Z,pts):
 return c.Solid.extrudeLinear(c.Wire.makePolygon([(x,y,z) for x,y in pts],close=True),[],(0,0,Z-z))
def side(x,X,pts):
 return c.Solid.extrudeLinear(c.Wire.makePolygon([(x,y,z) for y,z in pts],close=True),[],(X-x,0,0))
def hood(body,colors):
 outer=[(-77,-42),(-94,-42),(-119,-31),(-136,-10),(-138,-4),(-138,12),(-77,12)]
 inner=[(-73,-39.4),(-93.5,-39.4),(-117.4,-28.9),(-133.6,-8.7),(-135.4,-3.5),(-135.4,14),(-73,14)]
 roof=[(-43,-553),(-10,-536.5),(-5.8,-536.5),(-5.8,-545),(13,-545),(13,-576.9),(1.5,-576.9),(-11,-582),(-43,-582)]
 hollow=[(-40,-554.4),(-9,-538.9),(-8.5,-538.9),(-8.5,-547.5),(15,-547.5),(15,-574.4),(1.5,-574.4),(-11,-579.5),(-40,-579.5)]
 shell=plan(-590,-525,outer).intersect(side(-142,-74,roof))
 void=plan(-590,-525,inner).intersect(side(-142,-72,hollow))
 # Downstream saddle, tie entrances on either side
 deck=[(-138,8),(-100,8),(-100,37),(-104,41),(-134,41),(-138,37)]
 add=[shell,plan(-576.9,-573,deck)]
 for x in [-133.9,-126.9,-119.9,-112.9,-105.9]:
  add.append(box(x-.7,x+.7,12,37,-574,-571.4))
 # cover the port opening at front edge and add support underneath the connectors
 add.extend([box(-79,-73.6,-45,-38.5,-581,-549),box(-77.5,-49,-41,4,-582,-579.5),side(-70,-57,[(-32,-581),(0,-581),(0,-559.7),(-30,-580.706)])])
 body=body.fuse(*add).clean()
 # scalloped transition into cradle
 cuts=[void,box(-96,-82,-4,14,-558,-526),box(-136.95,-134.95,26,30.5,-580,-569),box(-104.8,-102.8,26,30.5,-580,-569)]
 # clearance in front of wing for cable path and tie seats
 for x in [-130.4,-123.4,-116.4,-109.4]:
  cuts.append(box(x-3,x+3,10,42,-574.4,-572.6))
 cuts += [box(-65.8,-61.2,-39.85,-37.65,-586,-578),box(-65.8,-61.2,0.3,2.5,-586,-578),c.Solid.makeCylinder(3.55,66,(-86,0,-592))]
 # Three diagonal blind grooves on the closed cover
 for x in (-112,-104,-96):
  cuts.append(plan(-560,-526,[(x,-14),(x+3.4,-14),(x+11.4,-32),(x+8,-32)]).intersect(side(-128,-77,[(-34,-549.5),(-11,-538),(-11,-528),(-34,-528)])))
 body=body.cut(*cuts).clean().fuse(side(-100.5,-97.5,[(-29,-579.8),(-29,-574),(-17,-574),(-9,-567.8),(1,-567.8),(3,-574),(3,-575.7),(-11,-579.8)])).clean()
 # Side screen conceals the turn from the last open hex. Leave the inner tie accessible.
 body=body.fuse(side(-139.4,-137.3,[(7,-576.0),(7,-545),(14,-545),(34,-561),(34,-575.5),(32,-576.6),(12,-576.6)]),side(-138,-102,[(11,-545),(14,-545),(23,-554),(23,-557.4),(13,-547.4),(11,-547.4)])).clean()
 # Set back the left accent at the transition. Continue across the lower facets
 colors[1]=c.Solid.extrudeLinear(c.Wire.makePolygon([(x,-10.65,z) for x,z in [(-136.7,-583.1),(-139.1,-580.7),(-159,-580.7),(-159,-583.1)]],close=True),[],(0,.67,0))
 colors.append(plan(-580,-577.6,[(-136.55,-10.25),(-119.37,-31.55),(-94.15,-42.65),(-81,-42.65),(-81,-41.94),(-93.95,-41.94),(-118.92,-30.94),(-135.8,-10.15)]))
 print('hood',body.isValid(),len(body.Solids()))
 return body
