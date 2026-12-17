from cartridge import *
src=root/'outputs/R2 250/Chainless wiring'
a=cq.Assembly.load(str(src/'60 Chainless wiring.step'),importType='STEP')
print(a.name,len(a.children))
for i,v in enumerate(a.children):
 print(i,v.name,v.color.toTuple() if v.color else None,len(v.children),v.loc.toTuple(),v.obj is None)
