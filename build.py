from pathlib import Path
from random import Random
from html import escape
r=Random(42)
def save(file,w,h,body):
 Path(file+'.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Segoe UI,Arial,sans-serif" fill="#fff4e6"><rect width="100%" height="100%" rx="16" fill="#090807"/>{body}</svg>',encoding='utf8')
stars=''.join(f'<circle cx="{r.randrange(460,995)}" cy="{r.randrange(315)}" r="{r.choice([.6,.8,1,1.4])}" opacity="{r.random():.2f}"/>' for _ in range(155))
save('banner',1000,320,stars+'''<defs>
<radialGradient id="a"><stop stop-color="#fa8035" stop-opacity=".52"/><stop offset="1" stop-color="#ef7317" stop-opacity="0"/></radialGradient>
<radialGradient id="b" cx=".22" cy=".12" r=".85"><stop stop-color="#fff0be"/><stop offset=".24" stop-color="#ffad62"/><stop offset=".6" stop-color="#944222"/><stop offset=".94" stop-color="#21120e"/><stop offset="1" stop-color="#100c0a"/></radialGradient>
<style>
.type{animation:typing 4.8s steps(21) infinite}
@keyframes typing{0%{transform:translateX(0)}45%,94%{transform:translateX(294px)}100%{transform:translateX(0)}}
.orbit{animation:spin 22s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
@media(prefers-reduced-motion:reduce){.type,.orbit{animation:none}.type{display:none}}
</style></defs>
<g transform="translate(793 156) rotate(-25)">
<circle r="200" fill="url(#a)"/>
<g stroke="#e99a58" fill="none"><circle r="139" opacity=".3"/><circle r="164" opacity=".15"/>
<ellipse rx="190" ry="38"/><ellipse rx="172" ry="32" opacity=".4"/></g>
<circle r="95" fill="url(#b)"/>
<path d="M-190 0a190 38 0 0 0 380 0" fill="none" stroke="#ffd6a5" stroke-width="3"/>
<path d="M-172 0a172 32 0 0 0 344 0" fill="none" stroke="#ffa450"/>
<g class="orbit"><circle cx="139" r="7" fill="#ffd6a5"/><circle cy="-164" r="4" fill="#e99a58"/></g></g>
<g font-family="monospace" fill="#ffaf69">
<text x="46" y="57" font-size="16" letter-spacing="3">VR / CHENNAI, IN</text>
<text x="45" y="251" font-size="23" textLength="294" lengthAdjust="spacingAndGlyphs">$ ./explore-projects</text>
<g class="type"><rect x="45" y="227" width="303" height="30" fill="#090807"/><rect x="46" y="229" width="10" height="25" fill="#ffa450"/></g></g>
<text x="42" y="139" font-size="64" font-weight="700" letter-spacing="-2">Vigneshwaran R</text>
<text x="46" y="188" font-size="26" fill="#ffd6a5">Full-stack developer · API integration</text>''')
for i,label in enumerate(['Portfolio','Résumé','LinkedIn','Email']):
 save('assets/link'+str(i),184,48,f'<rect x="1" y="1" width="182" height="46" rx="14" fill="{"#ffaf69" if not i else "#17120f"}" stroke="#875535"/><text x="92" y="31" text-anchor="middle" font-size="20" font-weight="600" fill="{"#170e08" if not i else "#ffd6a5"}">{label} ↗</text>')
for i,label in enumerate(['React','TypeScript','Node.js','Express','Python','Java','MuleSoft','PostgreSQL','MongoDB','Docker','Git']):
 w=51+len(label)*10
 save('assets/'+str(i),w,36,f'<circle cx="16" cy="18" r="4" fill="#e99a58"/><text x="30" y="24" font-family="monospace" font-size="16">{label}</text>')
