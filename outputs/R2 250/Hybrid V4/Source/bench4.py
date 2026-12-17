from verify import *
def bench():
    # Test critical bore, thrust and mating geometry at selected and limiting positions.
    for k in [0,1,2]:
        parts=station(k)
        for t,h in [(0,0),(20,5),(30,101),(30,346),(30,0),(30,270)]:
            pose=compute(t,h)
            local=[]
            for n,g,c,m in parts:
                if m=='bed' or n.startswith('MGN') or n.startswith('Carrier M3'):continue
                a=moving(put(g,k),*change(k,m,pose))
                local.append((n,a,c,m))
            errors=[]
            for j,(na,ga,ca,ma) in enumerate(local):
                for nb,gb,cb,mb in local[:j]:
                    if ma==mb:continue
                    if ma=="block" and mb=="eye" and "shim" not in nb:continue
                    v=overlap(ga,gb)
                    if v>.0001:errors.append((na,nb,v))
            print(k,t,h,errors,flush=True)
        for x,y in corners:
            # Carrier screws come up before the clevis is fitted.
            sh=post(CART+x,y,-45,face-8.01,2.7)
            for n,g,c,m in parts:
                if m in ['eye','block'] and overlap(g,sh)>1.e-4:print('driver conflict',k,x,y,n,flush=True)
        # Fit both M5 bridge screws before the rail and block.
        for x,y in adapter(k)[1]:
            assert overlap(post(x,y,-15.,DECK-.01,3.5),holesPlate(k))<1.e-4
        for left in [True,False]:
            block=next(g for n,g,c,m in parts if 'carriage' in n).translate(((-23. if left else 11.),0,0))
            for x in ([45.,70.] if left else [-5.,20.]):
                assert overlap(block,post(x,0,-35,DECK-6.51,2.65))<1.e-4
    print('Bench complete')
if __name__=='__main__':bench()
