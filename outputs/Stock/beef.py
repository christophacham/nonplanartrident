s=open('slim.py').read().replace('BOTTOM=-40.', 'BOTTOM=-45.').replace('5,-50,2.75','5,-55,2.75').replace('(-16,16,179.5','(-21,21,179.5').replace('-148,-135.8','-147,-135.8').replace('(148,205','(147,205')
s=s.replace('[(0,BOTTOM),(l,BOTTOM),(l,-1),(l-13,-1),(l-27,-10),(0,-10)]).close().extrude(17,both=True)','[(0,BOTTOM),(l,BOTTOM),(l,9 if rear else 7),(l-11,9 if rear else 7),(l-27,-2),(0,-2)]).close().extrude(21,both=True)')
s=s.replace('disk(p,18,BOTTOM,0)','disk(p,19,BOTTOM,0)')
# Original blind-joint access and simplified captive head
s=s.replace("3.55,22","3.5,22").replace("cq.Solid.makeCylinder(5,16,(.1,-95,46),(0,1,0))","cq.Solid.makeCylinder(4.5,6,(.1,-84,46),(0,1,0))")
s=s.replace("move(pin(0,0,0,14,4.25,5).rotate((0,0,0),(1,0,0),-90),(.1,-79,46))","move(tube(0,0,-5.,0,4.25).fuse(tube(0,0,0,12,2.5)).rotate((0,0,0),(1,0,0),-90),(.1,-78,46))")
open('pivot.py','w').write(s)
