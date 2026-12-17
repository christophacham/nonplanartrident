from check79 import *
ms=models();cols.update({'Cover':'de321e',**{k:c for k,g,c in hardware()}})
camera=module|lead
def main():
 im=Image.new('RGB',(1400,990),'#eeeeee')
 for i,(o,t,w,g)in enumerate([([0,-135,0],[0,-20,44],83,head('CPAP')|ms|camera),([78,-120,30],[0,-18,44],84,head('4010')|ms|camera),([-18,90,8],[0,-21,43],83,ms|camera),([9,93,-126],[0,-17,13],48,head('4010')|ms|camera)]):
  p,_=show(g,np.array(o)+t,t,w,454 if i<3 else 940,670 if i<3 else 300,4)
  im.paste(p,(i*466,0)if i<3 else(200,676))
 im.save(work/'test.jpg',quality=94)
if __name__=='__main__':main()
