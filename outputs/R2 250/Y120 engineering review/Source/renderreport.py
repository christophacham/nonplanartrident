from pathlib import Path
import re,html,base64,json,csv
d=Path(__file__).resolve().parent.parent
def src(x):return 'data:image/png;base64,'+base64.b64encode((d/x).read_bytes()).decode()
def line(x):
 x=html.escape(x)
 x=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',x)
 return re.sub(r'\*\*([^*]+)\*\*',r'<b>\1</b>',x)
s=['''<!doctype html><html lang="en"><meta charset="utf-8"><title>Y120 engineering review</title><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{color:#1e3747;background:#edf3f5;font:16px/1.55 system-ui,sans-serif;margin:0}main{max-width:960px;background:white;margin:auto;padding:4vw 5vw}h1{font-size:32px;margin:0}h2{border-top:2px solid #16897f;padding-top:20px;margin-top:36px;font-size:23px}table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums;font-size:14px}th,td{padding:10px;text-align:right}th:first-child,td:first-child{text-align:left}th{background:#14344b;color:white}tr:nth-child(odd){background:#eef4f6}a{color:#006e65}aside{background:#eef6f5;padding:16px;margin:15px 0}img{width:100%}section{display:flex;gap:14px}figure{margin:0;flex:1}figcaption{font-weight:600;color:#305661;font-size:14px}div{overflow:auto}li{margin:14px 0}button{background:white;border:1px solid #559990;border-radius:5px;padding:7px 10px;margin-right:4px;cursor:pointer}button.on{background:#075f56;color:white}output{display:block;margin-top:10px;font-weight:600}@media print{main{padding:0}table,section,li,aside{break-inside:avoid}}</style><main>''']
intab=False
for x in (d/'Review.md').read_text().splitlines():
 if not x.startswith('|') and intab:s.append('</table></div>');intab=False
 if not x:continue
 if x.startswith('##'):s.append('<h2>'+line(x[3:])+'</h2>')
 elif x.startswith('# '):s.append('<h1>'+line(x[2:])+'</h1>')
 elif x.startswith('!'):s.append('<section>'+''.join('<figure><img src="'+src('Views/'+n+'.png')+'"><figcaption>'+caption+'</figcaption></figure>'for n,caption in [('rearTie','Current rear fork'),('rearShort','Trial · 7 mm rib in gold')])+'</section>')
 elif x.startswith('|'):
    if x.startswith('|---'):continue
    kind='td' if intab else 'th'
    if not intab:s.append('<div><table>');intab=True
    s.append('<tr>'+''.join('<'+kind+'>'+line(item.strip())+'</'+kind+'>'for item in x.strip('|').split('|'))+'</tr>')
 elif x.startswith('**Decision'):s.append('<aside>'+line(x)+'</aside>')
 elif x.startswith('- ') or x[0:1].isdigit() and x[1:3]=='. ':s.append('<li>'+line(x[2:] if x.startswith('- ') else x)+'</li>')
 else:
    s.append('<p>'+line(x)+'</p>')
    if x.startswith('Gravity equilibrium'):
        rows=[r for r in list(csv.reader(open(d/'Analysis/Reactions.csv')))[1:] if r[0]=='Full box 25%']
        s.append('<aside><b>4.39 kg example · select a tilt</b><p id="buttons"></p><output id="note"></output></aside><script>const rows='+json.dumps(rows)+''';for(let r of rows){let b=document.createElement('button');b.textContent=r[1]+'°';b.onclick=()=>{for(let a of document.querySelectorAll('button'))a.className='';b.className='on';document.getElementById('note').textContent='Peak rear reaction '+(+r[3]).toFixed(1)+' N · '+(r[4]<0?'Peak uplift ':'Minimum vertical reaction ')+Math.abs(r[4]).toFixed(2)+' N'};document.getElementById('buttons').append(b);if(r[1]=='20')b.click()}</script>''')
s.append('</main></html>')
(d/'Review.html').write_text(''.join(s))
