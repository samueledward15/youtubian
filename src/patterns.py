import math,random
I=dict(lens='<circle cx="10" cy="10" r="6"/><path d="M14.5 14.5L20 20"/>',folder='<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',steps='<ellipse cx="8" cy="8.5" rx="2.6" ry="3.6"/><ellipse cx="16" cy="15.5" rx="2.6" ry="3.6"/><path d="M6.8 14.2h2.4M14.8 21.2h2.4"/>',bell='<path d="M6 16v-5a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 20.5h4"/>',thumb='<path d="M7 11v9H4v-9zM7 11l4-7a2 2 0 0 1 2 2v4h5a2 2 0 0 1 2 2.3l-1.2 6A2 2 0 0 1 16.8 20H7"/>',plane='<path d="M21 3L3 10l7 3 3 7zM10 13l11-10"/>',tile='<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M10 9v6M14 9v6"/>',tag='<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="7.5" r="1.5"/>',q='<path d="M16 8.5A4.2 4.2 0 1 0 8.4 10.4C9.6 12.4 12 12 12 15"/><path d="M12 19.6v.1"/>',zz='<path d="M5 7H19L5 17H19"/>',bow='<path d="M12 12L4 7v10zM12 12l8-5v10z"/>',cap='<path d="M4 15C4 8 8 5 12 5s8 3 8 10M2 16.5C8 13.5 16 13.5 22 16.5"/><path d="M12 5V3"/>')
S={}
def svg(w,h,body,W=None,H=None):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{W or w}" height="{H or h}">{body}</svg>'
def wrap(x,y,w,h,g):return ''.join(f'<g transform="translate({x+dx} {y+dy})">{g}</g>' for dx in(-w,0,w) for dy in(-h,0,h) if -110<x+dx<w+110 and -110<y+dy<h+110)
def ico(n,s,rot,c,sw=1.9,f='none'):return f'<g transform="rotate({rot}) scale({s}) translate(-12 -12)" fill="{f}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{I[n]}</g>'
# 1 clues: detective props, tone on tone
L=['lens','q','tile','steps','tag','cap','folder','zz','bell','bow','plane','thumb']
def clues(bg,a,b):
    o=f'<rect width="640" height="480" fill="{bg}"/>';random.seed(4)
    for i in range(12):
        r,c=divmod(i,4);x=80+c*160+(80 if r%2 else 0);y=80+r*160
        o+=wrap(x,y,640,480,ico(L[(i*5+r)%12],4.0,[-14,10,-6,16,8,-12][i%6],a if i%3 else b))
    for i in range(12):
        r,c=divmod(i,4);x=160+c*160+(80 if r%2 else 0);y=80+r*160
        o+=wrap(x,y+70,640,480,f'<circle r="5" fill="{b}"/>')
    return svg(640,480,o)
for k,v in dict(cream=('#FFF6EC','#F4E3CD','#EFD9BE'),kraft=('#E7C9A6','#DBB88F','#D4AE82'),red=('#E30E0E','#B90B0E','#A30A0F'),ink=('#2E0E07','#54281A','#6B3A28'),gold=('#F5B731','#DC9A16','#CB8A0B')).items():S['clues-'+k]=clues(*v)
# 2 the cap tartan, woven for real
def tartan(bg,d,l,k=1):
    o=f'<rect width="240" height="240" fill="{bg}"/>'
    for a in('','transform="matrix(0 1 1 0 0 0)"'):
        o+=f'<g {a}><rect y="0" width="240" height="64" fill="{d}" opacity="{.34*k}"/><rect y="80" width="240" height="12" fill="{d}" opacity="{.42*k}"/><rect y="212" width="240" height="12" fill="{d}" opacity="{.42*k}"/><rect y="29" width="240" height="5" fill="{l}" opacity="{.5*k}"/><rect y="150" width="240" height="4" fill="{l}" opacity="{.6*k}"/></g>'
    return svg(240,240,o)
S['tartan-cap']=tartan('#B67D52','#4A2618','#FFE3BF');S['tartan-red']=tartan('#D90D0D','#5E0508','#FFB9A0',.8);S['tartan-cream']=tartan('#FFF6EC','#C9925F','#E30E0E',.42);S['tartan-ink']=tartan('#3A150B','#1A0703','#B67D52',.9)
# 3 pause bars, the mascot's eyes
def pause(bg,a,b):
    o=f'<rect width="240" height="240" fill="{bg}"/>'
    for x,y,c,r in((60,60,a,0),(180,180,a,0),(180,60,b,90),(60,180,b,90)):o+=f'<g transform="translate({x} {y}) rotate({r})" fill="{c}"><rect x="-27" y="-36" width="20" height="72" rx="6"/><rect x="7" y="-36" width="20" height="72" rx="6"/></g>'
    return svg(240,240,o)
S['pause-red']=pause('#E30E0E','#FFF6EC','#A30A0F');S['pause-cream']=pause('#FFF6EC','#E30E0E','#F1DCC4');S['pause-kraft']=pause('#E7C9A6','#2E0E07','#D0A578')
# 4 Z mouth
def zed(bg,a,b):
    o=f'<rect width="240" height="160" fill="{bg}"/>'
    for y,c in((40,a),(120,b)):
        for x in(-120,0,120,240):
            X=x+(60 if y>80 else 0);o+=f'<path d="M{X-34} {y-20}H{X+34}L{X-34} {y+20}H{X+34}" fill="none" stroke="{c}" stroke-width="13" stroke-linejoin="round" stroke-linecap="round"/>'
    return svg(240,160,o)
S['z-red']=zed('#E30E0E','#FFFFFF','#B90B0E');S['z-cream']=zed('#FFF6EC','#E30E0E','#EBCFB0');S['z-ink']=zed('#2E0E07','#E30E0E','#54281A')
# 5 video wall
def vt(k):
    K='#2E0E07';base=f'<rect x="-88" y="-47" width="176" height="104" rx="18" fill="{K}"/>'
    f={'r':'#E30E0E','w':'#fff','d':K,'p':'#B67D52'}[k]
    i={'r':'<rect x="-22" y="-24" width="15" height="48" rx="4" fill="#fff"/><rect x="7" y="-24" width="15" height="48" rx="4" fill="#fff"/>','w':'<rect x="-62" y="24" width="124" height="9" rx="4.5" fill="#F1DCC4"/><rect x="-62" y="24" width="54" height="9" rx="4.5" fill="#E30E0E"/>','d':'<circle r="20" fill="none" stroke="#F1DCC4" stroke-width="7"/>','p':'<path d="M-85 -20H85M-85 16H85M-44 -53V53M0 -53V53M44 -53V53" stroke="#5A3829" stroke-width="6" opacity=".6"/>'}[k]
    return base+f'<rect x="-85" y="-56" width="170" height="104" rx="16" fill="{f}" stroke="{K}" stroke-width="7"/><g transform="translate(0 -4)">{i}</g>'
def wall(bg,g):
    o=f'<rect width="960" height="640" fill="{bg}"/><path d="M0 0H960M0 160H960M0 320H960M0 480H960M0 0V640M160 0V640M320 0V640M480 0V640M640 0V640M800 0V640" stroke="{g}" stroke-width="5"/>'
    for i in range(16):
        r,c=divmod(i,4);o+=wrap(120+c*240+(120 if r%2 else 0),80+r*160,960,640,f'<g transform="rotate({[-5,4,-3,6,3,-6][i%6]}) scale(.86)">{vt("rwpdwdrp"[(i+r*3)%8])}</g>')
    return svg(960,640,o)
S['wall-cream']=wall('#FFF6EC','#F3E2CC');S['wall-kraft']=wall('#E7C9A6','#DDBB93')
# 6 footprints on a trail
def steps(bg,c,d):
    o=f'<rect width="360" height="360" fill="{bg}"/>'
    foot=lambda x,y,r,c:wrap(x,y,360,360,f'<g transform="rotate({r})" fill="{c}"><path d="M0-36C14-36 19-22 17-8C16 2 10 8 0 8S-16 2-17-8C-19-22-14-36 0-36Z"/><path d="M-12 16H12C13 30 8 36 0 36S-13 30-12 16Z"/></g>')
    for i in range(3):
        o+=foot(40+i*120,320-i*120,45,c)+foot(88+i*120,340-i*120-30,45,d)
    return svg(360,360,o)
S['steps-cream']=steps('#FFF6EC','#E8C6A2','#F0D8BC');S['steps-ink']=steps('#2E0E07','#5A2C1D','#471F13')
# big scenes 1920x1080
def finger(bg,c):
    o=f'<rect width="1920" height="1080" fill="{bg}"/>';random.seed(9)
    for i in range(24):
        rx=34+i*47;ry=52+i*54;C=math.pi*(rx+ry);a=C*random.uniform(.18,.34);b=random.uniform(26,60)
        o+=f'<ellipse cx="{960+18*math.sin(i*.8):.0f}" cy="{560+i*7}" rx="{rx}" ry="{ry}" fill="none" stroke="{c}" stroke-width="17" stroke-linecap="round" stroke-dasharray="{a:.0f} {b:.0f} {a*.55:.0f} {b:.0f}" transform="rotate({random.uniform(-9,9)+i*13:.0f} 960 560)"/>' if i<5 else f'<ellipse cx="960" cy="{560+i*7}" rx="{rx}" ry="{ry}" fill="none" stroke="{c}" stroke-width="17" stroke-linecap="round" stroke-dasharray="{a:.0f} {b:.0f} {a*.55:.0f} {b:.0f}" stroke-dashoffset="{random.uniform(0,600):.0f}"/>'
    return svg(1920,1080,o)
S['print-cream']=finger('#FFF6EC','#F3DDC3');S['print-red']=finger('#E30E0E','#C80C0E');S['print-ink']=finger('#2E0E07','#45190D');S['print-gold']=finger('#F5B731','#EBA71C')
def rays(bg,c,n=16):
    o=f'<rect width="1920" height="1080" fill="{bg}"/>'
    for i in range(n):
        a=2*math.pi*i/n;b=a+math.pi/n;o+=f'<path d="M960 540L{960+1300*math.cos(a):.0f} {540+1300*math.sin(a):.0f}L{960+1300*math.cos(b):.0f} {540+1300*math.sin(b):.0f}Z" fill="{c}"/>'
    return svg(1920,1080,o)
S['rays-red']=rays('#E30E0E','#C80C0E');S['rays-cream']=rays('#FFF6EC','#F8E5CD');S['rays-gold']=rays('#F5B731','#EFA91D')
if __name__=='__main__':
    from playwright.sync_api import sync_playwright
    from PIL import Image
    import re,io
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page()
        A=Image.new('RGB',(6*330,5*210),'#888')
        for i,(n,s) in enumerate(S.items()):
            open(f'pat/{n}.svg','w').write(s);w,h=map(int,re.search(r'viewBox="0 0 (\d+) (\d+)"',s).groups());k=1 if w>1000 else 2
            g.set_viewport_size(dict(width=w*k,height=h*k));g.set_content(f'<style>body{{margin:0}}svg{{display:block;width:{w*k}px;height:{h*k}px}}</style>'+s);g.screenshot(path=f'pat/{n}.png')
            g.set_viewport_size(dict(width=1280,height=800));g.set_content(f'<body style="margin:0;height:800px;background:url(data:image/svg+xml;base64,{__import__("base64").b64encode(s.encode()).decode()}) 0 0/{w if w<1000 else 1280}px"></body>');m=Image.open(io.BytesIO(g.screenshot())).resize((320,200));A.paste(m,((i%6)*330,(i//6)*210))
        A.save('/tmp/pat.png');b.close();print(len(S))
