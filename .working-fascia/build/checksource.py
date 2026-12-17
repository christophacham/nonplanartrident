from join import *
r=c.importers.importStep('../../outputs/R2 250/Curved front/51B Curved front and feet.step').val()
for x in r.Solids():
 show('part',x)
 print(x.isValid())
