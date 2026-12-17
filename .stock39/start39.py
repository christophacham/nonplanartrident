from workspace import *
# DownDraft 250, V21 lever and post datums. Passive kinematic proposal only.
gph='364453';iron='667685';jet='242F3A';crim='D02533'; honey='E39C33'; cyan='008D94';bright='D3DDE4'
shift=np.array([1.,0,1.])
def slide(h):return shift*float(h)
def capsule2(x,z,a,b,y,width,r):return cross(x,z,y,width,a,b,r)
def blank(coords,y,d,r=0):
 g=xz(coords,y,d)
 if r:g=fil(g,r,'|Y')
 return g
def axes():
 a=fixtures()
 return [(n,g,c) for n,g,c in a[2:6]]
def meshgroup(l):return {n:mesh(g) for n,g,c in l}
