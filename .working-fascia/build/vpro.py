from pathlib import Path
s=Path('../flush/after.py').read_text()
s=s[:s.index("place('zmount'")]+'''def part(name,mat,bevel=.1,dx=0,dy=0):
 ob=place(name,mat,bevel);ob.location.x+=(195+dx)*.01;ob.location.y+=(-195+dy)*.01;return ob
for name in ['Rch508','Rch509','Rch510']:
 part(name,alu,.26)
for j in [489,499]:part('Rch'+str(j),rubber,.18)
for k in [235,248,251]:part('Rplug'+str(k),grill,.15)
for k in [231,250,258,261]:part('Rplug'+str(k),alu,.07)
for k in ['L','R']:
 part('ch'+k+'foot',plastic,.22);part('ch'+k+'pad',red,.24)
for k in [2,3]:
 part('tidySide'+str(k),plastic,.09)
 for j in range(3):part('clamp'+str(k)+str(j),plastic,.22)
 part('hiddenbolts'+str(k),alu,.1)
for j in [0,1]:part('Rspace'+str(j),grill,0)
for j in [0,1,2,3,5,6,8,9]:part('sidefan'+str(j),rubber,.06,(-.8 if j<4 else .8))
part('endsRev',plastic,.15)
mesh=mat('Woven black',(.014,.018,.022),.46,0,.24)
for k in [2,3,4,5]:part('screena'+str(k),mesh,.025)
def rect(loc,dims,material):
 b.ops.mesh.primitive_cube_add(size=1,location=loc)
 o=b.context.object;o.dimensions=dims;o.data.materials.append(material)
for x in [-1.95,1.95]:
 for y in [-1.95,1.95]:rect((x,y,2.1),(.20,.20,2.2),alu)
rect((0,0,1.02),(3.695,3.69,.04),rubber)
rect((0,0,.17),(3.69,3.69,.03),rubber)
rect((0,1.78,.55),(1.28,.055,.68),grill)
rect((0,.3,.55),(2.94,2.6,.64),grill)
''' +s[s.index('b.ops.mesh.primitive_plane_add'):]
s=s[:s.index('sz=int')]+'''render("rearfinish",(.43,1,.21),(.17,1.57,.725),4.95,(1680,666))
render("backdetail",(.94,1,.24),(1.66,1.61,.54),1.86,(1210,768))
render("grilleflush",(1,.16,.12),(1.89,0,.565),3.77,(1460,436))
'''
s=s.replace('light((.3,2.4,3.5),285','light((-.7,5.1,3.3),345').replace("light((3.1,-1.2,2.4),135","light((4.2,1.2,1.2),195")
Path('showupgrade.py').write_text(s)
