from arc import *
def cut(t):
 # small secondary radius where the internal web meets the rim
 a=make(t,'arc')
 print('first',a.isValid(),flush=True)
 m=-544.9553626085;u=-34.359992765
 k=q.Workplane('XZ',origin=(0,396,m)).moveTo(-37,14.9848062218).threePointArc((-35.1033648691,12.3427855655),(u,11.8356805185)).lineTo(u,-11.8356805185).threePointArc((-35.1033648691,-12.3427855655),(-37,-14.9848062218)).close().extrude(8.95).val()
 b=a.cut(k,k.mirror('YZ',(-195,0,0)),tol=1e-5)
 print('second',b.isValid(),b.Volume(),flush=True)
 return b
if __name__=='__main__':test(cut(read('endsRev')),'blend')
