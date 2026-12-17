from route import *
def pair(j):
 x=-152.13-j*2.54
 y=240.+2*j
 return [(x,284,-318.3),(x,260,-318.3),(x,245,-295.7),(x,y,-295.6),(-232,y,-295.6),(-241,y+4,-302.0),(-247,250.3+j*2.5,-304.8-j*2.1),(-252.91+j*2.61,257,-305.2-j*1.8),(-252.91+j*2.61,264,-309-j*1.7),(-253.4+j*3.1,266.4,-309-j*1.7),(-253.4+j*3.1,268,-309-j*1.7)]
def probe():
 for i in [0,1]:
  yield 'MZ%d probe lead'%(i+1),small(pair(i),.5),'9856d4','bed'
if __name__=='__main__':
 from near import sdf
 from check import tri,cm
 scene=cm([x for x in list(groups('lift'))if x[2]=='bed']+[(n,c,m,'other',g) for n,g,c,m in active() if m=='bed' and not n.startswith('MZ')])
 for n,g,c,m in probe():
  print(n,g.isValid(),g.Volume(),scene.in_collision_single(tri(g),return_names=True),flush=True)
  scene.add_object(n,tri(g))
