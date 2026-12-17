from pathlib import Path
s=Path('straight.py').read_text()
s=s.replace('def prof(k,t=0):',"""options.update({
'N':(19.85,13.62,3.5,17.4,-6.78,-6.18,-5.18,54,0),
'P':(19.65,13.55,3.50,16.9,-7.35,-6.4,-5.50,52,0),
'R':(19.96,13.89,3.15,16.5,-6.80,-6.16,-5.12,49,0),
'S':(19.95,13.65,3.35,16.65,-6.78,-6.03,-5.16,57,0),
'T':(19.77,13.42,3.26,16.80,-6.55,-6.40,-5.72,54,0),
'V':(19.8,13.4,3.3,16.2,-7.18,-6.8,-5.6,57,0)})
def prof(k,t=0):""")
s=s.replace('29.76,2.33,58,10.35','29.92,2.33,58,10.35').replace('31.29,5.14,71,9.8','31.92,5.14,71,9.45').replace('32.27,7.04,81,9.8+2*t,11.22','32.58,7.32,81,9.7+2*t,10.68')
# use exactly the same lower surface as in the solid designer
s=s.replace("export(octs(prof(k,1.28)[:5]),'out'+k)","export(octs(prof(k,1.54)[:5]),'out'+k)")
Path('refine.py').write_text(s)
