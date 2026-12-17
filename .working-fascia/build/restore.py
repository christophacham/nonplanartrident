from revprobe import *
def box(x,X,y,Y,z,Z):return c.Solid.makeBox(X-x,Y-y,Z-z,(x,y,z))
def restore(i):
 o,x,s,y,z,shift=calc(i)
 a,b=sorted([x+2*s,x-22*s])
 # Recover the neighboring clean hex profiles and the original rails.
 ds=25
 tools=[]
 for p in [0,50,75,125]:
  tools+=[box(a,b,y+p-6.3,y+p+6.3,-533.1,-520.5),box(a,b,y+p-6.3,y+p+6.3,-581.98,-564.5)]
 crop=c.Compound.makeCompound(tools)
 clean=o.translate((0,-ds,0)).intersect(crop)
 print('copy',len(clean.Solids()),clean.isValid(),flush=True)
 cut=o.cut(*tools)
 print('cut',cut.isValid(),len(cut.Solids()),flush=True)
 part=cut.fuse(*clean.Solids(),tol=.0001)
 print('joined',part.Volume(),part.isValid(),len(part.Solids()),flush=True)
 if part.isValid() and len(part.Solids())==1:
  if part.clean().isValid():part=part.clean()
  export(part,'rest'+str(i))
 return part
if __name__=='__main__':restore(int(sys.argv[1]))
