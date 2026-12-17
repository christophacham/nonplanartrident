from pics import *
def source(tag,j):return cq.Shape.importBrep(f'{tag}direct{j}.brep')
def donor(tag,idx,origin=(0,0,0),rotate=0):
 a=Group()
 for j,c in idx:
  p=source(tag,j).translate(tuple(-np.array(origin)))
  if rotate:p=p.rotate((0,0,0),(1,0,0),rotate)
  a.put(str(j),c,p)
 return a
def readcx():
 a=donor('cx',[(j,c)for j,c in [(0,steel),(1,gold),(2,gray),(4,gray),(5,silver),(10,silver),(23,teal),(35,gray),(36,steel),(37,white),(45,gray),(46,steel),(75,red),(79,gold),(57,black),(50,gray)]],[19.95,-23.25,-17.7],-90)
 draw('cx',a,[.13,-1,.26],[3,0,-9],69,1490,1140)
def readchim():
 a=donor('chimera',[(i,c) for i,c in [(19,teal),(55,gray),(56,steel),(57,gold),(58,gray),(59,gold),(60,steel),(61,gray),(62,gray),(63,silver),(64,steel),(65,steel),(66,'CD7039'),(67,silver),(68,silver)]],[4.35,-9.84,31.49])
 a.Z('Strand','C53649',0,0,-17,.875,53)
 draw('hg',a,[.47,1,.38],[1,1,10],59,1610,1190)
def readsherpa():
 a=donor('sherpa',[(j,c) for j,c in [(0,steel),(1,gray),(3,gold),(4,steel),(5,silver),(6,black),(10,gray),(18,gold),(19,steel)]+[(i,gray)for i in range(20,36)]],[4.30,0,10],-90)
 draw('bmg',a,[.56,-1,.32],[0,0,0],25,1350,915)
if __name__=='__main__':
 for arg in sys.argv[1:]:globals()['read'+arg]();print('done '+arg,flush=True)
