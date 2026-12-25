import io
from PIL import Image
from playwright.sync_api import sync_playwright
h='''<!doctype html><meta charset=utf8><link rel=stylesheet href=a/fonts.css><style>body{margin:0}#s{position:absolute;left:0;top:0;width:1080px;height:1080px}#c{position:absolute;left:0;top:1080px;width:1080px;height:560px}</style><div id=s></div><div id=c></div><script src=rig.js></script><script src=reactions.js></script><script src=cta.js></script><script>window.R=reactMount(s);window.C=ctaMount(c)</script>'''
open('stage.html','w').write(h)
T=dict(laugh=[.35,.8,1.2,1.55],doubt=[.3,.8,1.3,1.7],love=[.4,.8,1.2,1.6],sad=[.4,1,1.5,2.1],win=[.35,.6,.95,1.5],point=[.2,.6,1,1.6],talk=[.1,.3,.5,.75])
U=dict(sub=[.35,1.3,1.6,2.1,3.2],like=[.4,.9,1.2,1.7,2.3],share=[.5,1.1,1.5,1.9,2.5],follow=[.35,1.3,1.6,2.0,2.6],comment=[.5,1.0,1.3,2.0,2.6],save=[.4,.8,1.05,1.5,2.2])
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=1080,height=1640));g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/mascot/stage.html');g.wait_for_load_state('networkidle');g.evaluate("document.fonts.load('800 50px \"Baloo Bhaijaan 2\"','اشترك @z')");g.wait_for_timeout(300)
    A=Image.new('RGB',(4*300,7*300),'#E7C9A6')
    for r,(n,ts) in enumerate(T.items()):
        for c,t in enumerate(ts):
            g.evaluate(f"R('{n}',{t})");i=Image.open(io.BytesIO(g.screenshot(clip=dict(x=0,y=0,width=1080,height=1080),omit_background=True))).resize((300,300));A.paste(i,(c*300,r*300),i)
    A.save('out/s1.png')
    A=Image.new('RGB',(5*400,6*207),'#8FA3A8')
    for r,(n,ts) in enumerate(U.items()):
        for c,t in enumerate(ts):
            g.evaluate(f"C('{n}',{t})");i=Image.open(io.BytesIO(g.screenshot(clip=dict(x=0,y=1080,width=1080,height=560),omit_background=True))).resize((400,207));A.paste(i,(c*400,r*207),i)
    A.save('out/s2.png');b.close()
