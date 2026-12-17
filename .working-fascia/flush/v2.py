import sys
sys.path.append('../ideas')
from shapes import *
from inspectbase import near,mesh
import manifold3d as m, trimesh as tr
def refine(t,d):
 a=m.Manifold(m.Mesh(np.array(t.vertices,np.float32),np.array(t.faces,np.uint32)))
 assert a.status()==m.Error.NoError
 a=a.refine_to_length(d).to_mesh()
 return tr.Trimesh(a.vert_properties[:,:3],a.tri_verts,process=False)
def bend(p,layer=0):
 # Keep the tab and outside stiles flat. Blend the face into the display angle.
 x,y,z=p.T.copy()
 u=np.clip((148-x)/66.,0,1)
 depth=np.where(x>=152,0,np.where(x>136,(152-x)**2/32.,144-x))
 f=np.clip((-520-z)/52,0,1)
 height=np.clip((-520-z)/51,0,1)
 height=np.where(z<-566,1-0.098*np.maximum(0,1-( -z-566)/10)**2,height)
 # compress the cell depth toward the display, retaining the original outer edge
 scale=1-.55*np.minimum(1,1.7*u)
 depth *= 1.01 - .08*np.clip((115-x)/38,0,1)**2
 Y=-10+(y+10)*scale-depth*height
 return np.c_[x-.25,Y,z*.992-.008*553]
def together(pos):
 r=pos.copy();r.apply_scale([-1,1,1]);return tr.util.concatenate([pos,r])
def wing():
 s=tr.load('crop.stl')
 if not Path('refine.npz').exists():
  t=refine(s,1.72)
  np.savez('refine.npz',v=t.vertices,f=t.faces)
 f=np.load('refine.npz')
 g=tr.Trimesh(bend(f['v']),f['f'],process=False)
 print(g.is_volume,len(g.faces),g.volume)
 together(g).export('sweep.stl')
 # dark interior liner over plug stack, inside the flanks
 b=refine(tr.creation.box(extents=[61.9,1.55,55]).apply_translation([107.3,11.15,-553]),2.25)
 b=tr.Trimesh(bend(b.vertices),b.faces,process=False)
 together(b).export('closed.stl')
def centre():
 # Thin centre bezel, 35 degrees, shallow recessed accent below the glass
 rim0=rim(77.75,-.5,96.1,5.2)
 line=flat([(-71,92.55),(71,92.55),(68.4,95.15),(-68.4,95.15)],.64,1.0)
 # straight dark side reveal
 cap=side([(-9.02,-524.6),(-12,-525.1),(-80.8,-574.8),(-80.1,-579.3),(-74,-585.55),(-10,-585.55)],72.7,76.9)
 ports=block(-81.1,-66,-44.5,1.5,-579.5,-544.2).intersect(flat([(-82,-4),(-64,-4),(-64,85),(-82,85)],-90,-13.5))
 lip=plan([(-76.6,-62),(-76.6,-75.2),(-71.6,-80.2),(71.6,-80.2),(76.6,-75.2),(76.6,-62)],-585.6,-575.5)
 paint([rim0,cap,cap.mirror('YZ').cut(ports),lip],'newbody')
 paint([line],'newred')
 paint([block(-156,156,52,53,-582,-522)],'newback')
 paint([block(-184,184,10.4,162,-510,-501),block(-184,184,11,162,-584,-582),block(-184,184,152,162,-582,-502),block(-183,-182,12,159,-582,-520),block(182,183,12,159,-582,-520)],'interior')
if __name__=='__main__':wing()
