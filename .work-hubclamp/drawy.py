from pathlib import Path
import base64,os
p=Path(os.environ['AR']);v=p/'Views'
s=['''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1800" height="904" viewBox="0 0 900 452"><rect width="900" height="452" fill="#f1f5f8"/><g font-family="Noto Sans,sans-serif" fill="#173347"><text x="30" y="28" font-size="14" font-weight="bold" letter-spacing="1.5">Y120    /    ONE OF THREE SUPPORTS</text><g transform="translate(0 40)">''']
s.append('<image width="900" height="412" xlink:href="data:image/png;base64,'+base64.b64encode((v/'Joint hardware.png').read_bytes()).decode()+'"/>')
def label(x,y,a,b,tx,ty,n,t,side='start'):
 s.append(f'<path d="M{x} {y}L{a} {b}" fill="none" stroke="#638495" stroke-width="1.4"/><circle cx="{x}" cy="{y}" r="2.6" fill="#23475b"/><text x="{tx}" y="{ty}" font-size="15" font-weight="bold" text-anchor="{side}">{n}  {t}</text>')
label(114,135,114,84,114,73,'A','Roll shaft','middle')
label(244,193,244,264,244,284,'B','Thrust shim','middle')
label(333,128,333,84,333,73,'C','Bushing','middle')
label(546,128,546,84,546,73,'C','Bushing','middle')
label(440,245,440,298,440,317,'D','Carrier','middle')
label(630,193,630,264,630,284,'B','Thrust shim','middle')
label(683,120,683,84,683,73,'E','PHS6','middle')
label(791,96,779,96,775,101,'F','Spacer','end')
label(791,212,779,212,775,217,'F','Spacer','end')
label(790,30,755,30,742,35,'','M5 locknut','end')
label(802,331,760,331,748,336,'G','Fork pin','end')
s.append('<text x="30" y="386" font-size="13" fill="#4b687b">Exploded view from below. The printed fork and linear rail are hidden.</text></g></g></svg>')
Path('map120.svg').write_text(''.join(s))
