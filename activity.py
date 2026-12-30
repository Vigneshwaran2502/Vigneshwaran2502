import datetime as dt, json, re, sys, urllib.request
from pathlib import Path

def read(url):
    with urllib.request.urlopen(url, timeout=25) as response:
        return response.read().decode()

if len(sys.argv)>1:
    html=Path(sys.argv[1]).read_text(encoding='utf8')
    stats=json.loads(Path(sys.argv[2]).read_text())
else:
    html=read('https://github.com/users/Vigneshwaran2502/contributions')
    stats=json.loads(read('https://vigneshwaranr.vercel.app/api/profiles'))
days=sorted(re.findall(r'data-date="([0-9-]{10})"[^>]+data-level="([0-4])"',html))
assert 364<=len(days)<=371
start=dt.date.fromisoformat(days[0][0])
assert start.weekday()==6
assert all(type(stats[k]) is int for k in ['repos','solved','badges'])
palette=['#251d17','#603620','#a35629','#e99049','#ffda99']
svg=['''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="294" viewBox="0 0 1000 294" font-family="monospace" fill="#ffd6a5">
<style>@media(prefers-reduced-motion:reduce){.snake{display:none}}</style>
<rect width="100%" height="100%" rx="18" fill="#090807"/>''']
for i,(n,label) in enumerate([(stats['repos'],'Public repos'),(sum(l!='0' for d,l in days),'Active days'),(stats['solved'],'HackerRank solves'),(stats['badges'],'Language badges')]):
    x=35+i*242
    svg.append(f'<text x="{x}" y="50" font-size="32">{n}</text><text x="{x}" y="78" font-size="18" fill="#c5b9ad">{label}</text>')
coords=[]
for i,(date,level) in enumerate(days):
    assert dt.date.fromisoformat(date)==start+dt.timedelta(days=i)
    x,y=32+i//7*18,103+i%7*18
    svg.append(f'<rect x="{x}" y="{y}" width="14" height="14" rx="3" fill="{palette[int(level)]}"/>')
    coords.append((x+7,y+7))
path='M'+' '.join(f'{x},{y}' for row in range(7) for x,y in coords[row::7][::1 if row%2==0 else -1])
svg.append('<g class="snake">')
for j in reversed(range(9)):
    svg.append(f'<circle cx="0" cy="0" r="{7-j*.34}" opacity="{1-j*.09:.2f}" fill="#fff4e6"><animateMotion dur="40s" begin="-{1-j*.105}s" repeatCount="indefinite" path="{path}"/></circle>')
svg.append(f'</g><text x="32" y="267" font-size="16">GitHub · {days[0][0]} to {days[-1][0]}</text><text x="966" text-anchor="end" y="267" font-size="16">Profile stats · {dt.date.fromisoformat(stats["date"])}</text></svg>')
Path('assets/activity.svg').write_text(''.join(svg),encoding='utf8')