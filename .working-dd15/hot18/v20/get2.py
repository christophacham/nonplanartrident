from repos import *
z=[('tricornhotend/tricornhotend.com','Tricorn Hotends.step','T.step'),('VoronDesign/Voron-Stealthburner','CAD/Printheads/Stealthburner_Printhead_RevoVoron.step','E.step'),('Armchair-Heavy-Industries/Xol-Toolhead','CAD/assemblies/Xol Toolhead Assembly Guide 20240615.zip','xol.zip')]
def go(x):
 try:f(*x)
 except Exception as e:print(x,e)
with ThreadPoolExecutor(5) as T:list(T.map(go,z))
