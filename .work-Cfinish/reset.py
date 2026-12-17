from pathlib import Path
old=Path('before.py').read_text()
s=old[:old.index('@lru_cache(None)\ndef body(')].replace('.work-printedC','.work-Cfinish').replace('250/Printed Crossbow C','250/Crossbow C unified').replace('Same pin path as station C','Keep the V17 pin path')
s+=Path('shell.inc').read_text()+'\n'
s+=old[old.index('@lru_cache(None)\ndef fixtures'):old.index('@lru_cache(None)\ndef rock')]
s+=Path('lever.inc').read_text()+'\n'
s+=old[old.index('@lru_cache(None)\ndef arm_pair'):old.index('@lru_cache(None)\ndef adapter')].replace("'546CB4'","'CB202B'")
s+=Path('drive.inc').read_text()+'\n'
s+=old[old.index('@lru_cache(None)\ndef drive_pair'):].replace("('Horn adapter',adapter(),red)","('Horn adapter',adapter(),'414D5C')").replace("('M2 shoulder follower',shoulder_y(shaftX+R,107,20.55,3.,5.,2,5.,2,1.5),steel)","('M2 shoulder follower',shoulder_y(shaftX+R,107,20.55,3.,5.,2,5.,2,1.5),gray)")
s=s.replace('body(),graph','body(),\x272D3742\x27').replace("('MG90S envelope',place(motor(),2).translate((0,-.85,0)),black)","('MG90S envelope',place(motor(),2).translate((0,-.85,0)),black)").replace('3.,2.),steel)','3.,2.),gray)')
Path('prod.py').write_text(s)
