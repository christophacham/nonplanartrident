from repos import *
z=[("Armchair-Heavy-Industries/Xol-Toolhead","CAD/parts/Xol_HE_Mount-Dragon-Ace"+k+"_Fan.step",n+".step") for k,n in [("","A"),("_Extender","M")]]
def go(x):
 try:f(*x)
 except Exception as e:print(x,e)
with ThreadPoolExecutor(5) as T:list(T.map(go,z))
