import sys
lines = ["Hi, I'm Elliot! \U0001F44B", "Microsoft MVP for Copilot Studio", "Agents on Copilot Studio & Foundry", "I build agents that ship.", "Based in Lausanne, Switzerland"]
FS=30; CW=FS*0.6; W=900; H=60
TYPE=0.07; HOLD=1.8; ERASE=0.03; GAP=0.3
segs=[]; t=0
for s in lines:
    n=len(s)
    segs.append((t,n)); t+=n*TYPE+HOLD+n*ERASE+GAP
T=t
out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
 '<style>.t{font-family:Consolas,"Cascadia Code","SF Mono",Menlo,monospace;font-size:%dpx;fill:#F26F21;dominant-baseline:middle;text-anchor:start}</style>'%FS]
for i,(s,(t0,n)) in enumerate(zip(lines,segs)):
    # emoji/flag count as ~2 chars wide; estimate pixel width for centering
    vis=sum(2 if ord(ch)>0xFFFF else 1 for ch in s) - (1 if '\U0001F1E8' in s else 0)
    x0=(W-vis*CW)/2
    # keyframes for clip width (discrete per char)
    times=[0]; vals=[0]
    for k in range(1,n+1):
        times.append(t0+k*TYPE); vals.append(k)
    te=t0+n*TYPE+HOLD
    for k in range(n-1,-1,-1):
        times.append(te+(n-k)*ERASE); vals.append(k)
    times.append(T); vals.append(0)
    if times[1]==0: pass
    # convert char count to px (approx by proportion of vis width)
    px=[round(v/n*vis*CW+ (2 if v else 0),1) for v in vals]
    kt=';'.join(f'{x/T:.4f}' for x in times); kt=kt.replace(kt.split(';')[-1],'1') if True else kt
    # ensure monotonic and unique ends
    kts=[x/T for x in times]; kts[-1]=1
    kt=';'.join(f'{x:.4f}' for x in kts)
    v=';'.join(str(p) for p in px)
    out.append(f'<clipPath id="c{i}"><rect x="{x0:.1f}" y="0" height="{H}" width="0"><animate attributeName="width" values="{v}" keyTimes="{kt}" dur="{T:.2f}s" calcMode="discrete" repeatCount="indefinite"/></rect></clipPath>')
    out.append(f'<text class="t" x="{x0:.1f}" y="{H/2+2}" clip-path="url(#c{i})">{s.replace("&","&amp;")}</text>')
    cx=';'.join(f'{x0+p:.1f}' for p in px)
    op=';'.join('1' if (times[j]>=t0 and times[j]<times[-1]-0.0001 and not (j==len(times)-2)) else '0' for j in range(len(times)))
    out.append(f'<rect y="{H/2-FS/2}" width="3" height="{FS}" fill="#F26F21" opacity="0"><animate attributeName="x" values="{cx}" keyTimes="{kt}" dur="{T:.2f}s" calcMode="discrete" repeatCount="indefinite"/><animate attributeName="opacity" values="{op}" keyTimes="{kt}" dur="{T:.2f}s" calcMode="discrete" repeatCount="indefinite"/></rect>')
out.append('</svg>')
open(sys.argv[1],'w',encoding='utf-8').write('\n'.join(out))
print(round(T,2))
