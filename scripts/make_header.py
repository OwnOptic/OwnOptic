import sys
out = sys.argv[1]
T = {
 'dark': dict(bg0='#2A3B4E', bg1='#1B2633', border='none', name='#FFFFFF', sub='#F26F21', body='#C9D3DE',
              edge='#F26F21', edgeop='0.55', hubin='#2A3B4E', nodefill='#2A3B4E', nodestroke='#F26F21', dot='#FFFFFF', packet='#FFFFFF'),
 'light': dict(bg0='#FFFFFF', bg1='#FDF1E9', border='#E5E7EB', name='#2A3B4E', sub='#D85E14', body='#4B5563',
              edge='#2A3B4E', edgeop='0.35', hubin='#FFFFFF', nodefill='#FFFFFF', nodestroke='#2A3B4E', dot='#F26F21', packet='#F26F21'),
}
H = (900,150)
nodes = [(800,80,14),(1010,70,16),(1080,170,18),(980,240,14),(810,220,12)]
edges = [(H,(800,80)),(H,(1010,70)),(H,(1080,170)),(H,(980,240)),(H,(810,220)),((1010,70),(1080,170)),((1080,170),(980,240))]
for k,c in T.items():
    L = []
    a = L.append
    a('<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="300" viewBox="0 0 1200 300">')
    a(f'<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["bg0"]}"/><stop offset="1" stop-color="{c["bg1"]}"/></linearGradient>')
    a('''<style>
.f{font-family:'Segoe UI',Inter,Helvetica,Arial,sans-serif}
.in{opacity:0;animation:rise .8s cubic-bezier(.2,.7,.2,1) forwards}
.d1{animation-delay:.15s}.d2{animation-delay:.45s}.d3{animation-delay:.75s}.d4{animation-delay:.95s}
.bar{transform-box:fill-box;transform-origin:left;transform:scaleX(0);animation:grow .6s ease-out forwards}
.edge{stroke-dasharray:200;stroke-dashoffset:200;animation:draw 1s ease-out forwards}
.node{transform-box:fill-box;transform-origin:center;transform:scale(0);animation:pop .5s cubic-bezier(.3,1.6,.5,1) forwards}
.hub{transform-box:fill-box;transform-origin:center;animation:pop .6s cubic-bezier(.3,1.6,.5,1) both,beat 2.4s ease-in-out 1.6s infinite}
.ring{transform-box:fill-box;transform-origin:center;opacity:0;animation:ring 2.4s ease-out 1.6s infinite}
.pk{opacity:0;animation:show .01s linear 2s forwards}
@keyframes rise{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
@keyframes grow{to{transform:scaleX(1)}}
@keyframes draw{to{stroke-dashoffset:0}}
@keyframes pop{from{transform:scale(0)}to{transform:scale(1)}}
@keyframes beat{0%,100%{transform:scale(1)}50%{transform:scale(1.08)}}
@keyframes ring{0%{opacity:.7;transform:scale(1)}100%{opacity:0;transform:scale(2.2)}}
@keyframes show{to{opacity:1}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;opacity:1!important;transform:none!important;stroke-dashoffset:0!important}.ring,.pk{display:none}}
</style></defs>''')
    if c['border']=='none':
        a('<rect width="1200" height="300" rx="16" fill="url(#bg)"/>')
    else:
        a(f'<rect x="1" y="1" width="1198" height="298" rx="16" fill="url(#bg)" stroke="{c["border"]}" stroke-width="2"/>')
    a('<rect class="bar" x="64" y="64" width="56" height="6" rx="3" fill="#F26F21"/>')
    a(f'<text class="f in d1" x="64" y="132" font-size="56" font-weight="700" fill="{c["name"]}">Elliot Margot</text>')
    a(f'<text class="f in d2" x="64" y="176" font-size="24" font-weight="600" fill="{c["sub"]}">Microsoft MVP · Microsoft 365 Copilot &amp; Copilot Studio</text>')
    a(f'<text class="f in d3" x="64" y="214" font-size="20" fill="{c["body"]}">I design and ship AI agents and automations on the</text>')
    a(f'<text class="f in d4" x="64" y="242" font-size="20" fill="{c["body"]}">Microsoft stack, from first idea to production.</text>')
    a(f'<g stroke="{c["edge"]}" stroke-width="2.5" stroke-opacity="{c["edgeop"]}" fill="none">')
    for i,((x1,y1),(x2,y2)) in enumerate(edges):
        a(f'<path id="e{i}" class="edge" style="animation-delay:{.4+i*.08:.2f}s" d="M{x1} {y1} L{x2} {y2}"/>')
    a('</g>')
    a(f'<circle class="ring" cx="900" cy="150" r="30" fill="none" stroke="#F26F21" stroke-width="3"/>')
    a(f'<g class="hub"><circle cx="900" cy="150" r="30" fill="#F26F21"/><circle cx="900" cy="150" r="12" fill="{c["hubin"]}"/></g>')
    for i,(x,y,r) in enumerate(nodes):
        a(f'<g class="node" style="animation-delay:{1.0+i*.1:.2f}s"><circle cx="{x}" cy="{y}" r="{r}" fill="{c["nodefill"]}" stroke="{c["nodestroke"]}" stroke-width="3"/>' + (f'<circle cx="{x}" cy="{y}" r="{max(4,r//3)}" fill="{c["dot"]}"/>' if i<3 else '') + '</g>')
    # packets travelling along edges (SMIL)
    for i,(e,dur,beg,rev) in enumerate([(1,2.2,2.0,False),(2,2.6,2.6,False),(0,2.4,3.1,True),(3,2.8,2.3,True),(5,3.0,3.4,False),(4,2.5,3.8,True)]):
        kp = 'keyPoints="1;0" keyTimes="0;1" calcMode="linear"' if rev else ''
        a(f'<circle opacity="0" r="4" fill="{c["packet"]}"><animateMotion dur="{dur}s" begin="{beg}s" repeatCount="indefinite" {kp}><mpath href="#e{e}"/></animateMotion><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.15;.85;1" dur="{dur}s" begin="{beg}s" repeatCount="indefinite"/></circle>')
    a('</svg>')
    open(f'{out}/header-{k}.svg','w',encoding='utf-8').write('\n'.join(L))
