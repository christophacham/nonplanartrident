from wide import *
def deck(name,r):
 g=widened(r,1.55)
 # Reinforce the loaded end with a local pair of divergent webs under the rails.
 v=tunnel(r,w=12.05,b=-29.0,h=-12.55,c=4.05)
 for x,t,a,span in [(27.6,2.75,0.,5.1),(17.,2.3,-21.,7.3),(1.,2.2,21.,7.3),(-22.,2.1,-20.,8.5)]:
  v=v.cut(brace(x,t,a,span))
 g=one(g.cut(v,*highcells(r,12.8,8.05)))
 g=openings(g,r,name)
 # Position narrow pockets behind each bearing face between the bolt pairs.
 cells=[*tree(r),*keel(r)]
 if r:
  cells.extend([line((-103.2,-30.7),(-101.6,-23.1),1.35,-29.15,7.),
                line((-86.,17.),(-73.,17.),1.4,-29.15,8.45)])
 else:
  cells.append(line(tolocal(-64,-46.),tolocal(-60,-39.),1.35,-29.15,8.3))
 # Return a continuous perimetric spine on both sides below the nose.
 for s in (-1,1):
  cells.append(line((s*0.-6.8,s*14.5),(9.,s*14.1),1.28,-29.2,-17.7))
 return one(g.cut(*cells))
if __name__=='__main__':make('H',deck)
