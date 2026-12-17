import cadquery as cq,numpy as np
from pathlib import Path
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.TCollection import TCollection_ExtendedString
from OCP.XCAFDoc import XCAFDoc_DocumentTool
from OCP.TDF import TDF_LabelSequence,TDF_Label
from OCP.TDataStd import TDataStd_Name
from OCP.TopLoc import TopLoc_Location
from OCP.Quantity import Quantity_Color
from OCP.XCAFDoc import XCAFDoc_ColorType as CT
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
import pickle,sys
out=Path('../outputs/R2 250')
def read(f):
 d=TDocStd_Document(TCollection_ExtendedString('stock'));r=STEPCAFControl_Reader();r.SetColorMode(True);r.ReadFile(str(f));r.Transfer(d);t=XCAFDoc_DocumentTool.ShapeTool_s(d.Main());ct=XCAFDoc_DocumentTool.ColorTool_s(d.Main());L=TDF_LabelSequence();t.GetFreeShapes(L)
 def traverse(label,loc,path='',col=''):
  name=TDataStd_Name()
  if label.FindAttribute(TDataStd_Name.GetID_s(),name):path+='/'+name.Get().ToExtString()
  c=Quantity_Color()
  if any(ct.GetColor_s(label,k,c) for k in (CT.XCAFDoc_ColorSurf,CT.XCAFDoc_ColorGen)):col=c.Values(__import__('OCP.Quantity',fromlist=['Quantity_TOC_sRGB']).Quantity_TOC_sRGB)
  if t.IsReference_s(label):
   v=TDF_Label();t.GetReferredShape_s(label,v);yield from traverse(v,loc.Multiplied(t.GetLocation_s(label)),path,col)
  elif t.IsAssembly_s(label):
   q=TDF_LabelSequence();t.GetComponents_s(label,q)
   for j in range(1,q.Length()+1):yield from traverse(q.Value(j),loc,path,col)
  else:
   for s in cq.Shape.cast(t.GetShape_s(label).Moved(loc)).Solids():
    yield path,s,col
 for i in range(1,L.Length()+1):yield from traverse(L.Value(i),TopLoc_Location())
def bb(s,fast=False):
 b=Bnd_Box()
 if fast:BRepBndLib.Add_s(s.wrapped,b)
 else:BRepBndLib.AddOptimal_s(s.wrapped,b,False,False)
 return np.array(b.Get()).reshape(2,3)
def load(p):
 return [(name,cq.Shape.importBrep(f'cache/{p}{i}.brep'),c)for i,(name,c) in enumerate(pickle.load(open(f'cache/{p}.pkl','rb')))]
if __name__=='__main__':
 for p,f in [('h',out/'Hybrid Main/CAD/V37 Hybrid V2 installed.step'),('s','20A Stock R2 bed.step')]:
  if p!=sys.argv[1]:continue
  rows=[]
  for i,(n,g,col)in enumerate(read(f)):
   g.exportBrep(f'cache/{p}{i}.brep')
   print(i,n.split('/')[-1][:52],''.join('%02x'%round(v*255)for v in col),*(bb(g).ravel().round(2)),flush=True)
   rows.append((n,col))
  pickle.dump(rows,open(f'cache/{p}.pkl','wb'))
