from irender import *
import iopt,irender
iopt.lights=[]
kit(records+pickle.load(open('p73.pkl','rb')))
irender.out=Path("nolit")
source=Path("irig.py").read_text().split("from irender import *")[1]
exec(source.replace("Trident R2 250     /     Camera placement","Trident R2 250     /     C, E and F").replace("Black rear panel fitted     •     Fixed mounts on three 2020 uprights     /     Front and rear views","Station 72     /     Three fixed 2020 mounts     /     Rear panel installed").replace("'irig')","'nolit/check')"))
