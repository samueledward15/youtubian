# python3 render.py stills|full
import sys,json,os,subprocess,pathlib
from playwright.sync_api import sync_playwright
os.chdir(pathlib.Path(__file__).parent);FPS=30
D=dict(wow=1.8,think=2.2,smart=1.8,bored=2.4,search=2.6,stamp=2.2)
html='''<!doctype html><meta charset=utf8><style>body{margin:0;background:transparent}#s{position:absolute;left:0;top:0;width:1080px;height:1080px}</style><div id=s></div><script src=rig.js></script><script src=reactions.js></script><script>window.R=reactMount(s)</script>'''
open('stage.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport=dict(width=1080,height=1080));pg.on('pageerror',lambda e:print('ERR',e))
    pg.goto('file://'+os.path.abspath('stage.html'));pg.wait_for_load_state('networkidle')
    if sys.argv[1]=='stills':
        from PIL import Image;import io
        T=dict(wow=[0,.1,.35,.6,1.0,1.5],think=[.2,.5,.8,1.3,1.8,2.1],smart=[.15,.45,.6,.9,1.2,1.55],bored=[.4,.7,1.2,1.7,1.95,2.3],search=[.2,.4,1.0,1.7,2.0,2.4],stamp=[.2,.42,.55,.65,1.2,1.95])
        sh=Image.new('RGB',(6*330,6*330),'#E7C9A6')
        for r,(n,ts) in enumerate(T.items()):
            for c,t in enumerate(ts):
                pg.evaluate(f"R('{n}',{t})");im=Image.open(io.BytesIO(pg.screenshot(omit_background=True))).resize((330,330));sh.paste(im,(c*330,r*330),im)
        sh.save('out/sheet.png')
    else:
        for n,d in D.items():
            os.makedirs(f'frames/{n}',exist_ok=True)
            for i in range(round(d*FPS)):
                pg.evaluate(f"R('{n}',{i/FPS},{{pop:true}})");pg.screenshot(path=f'frames/{n}/{i:03d}.png',omit_background=True)
            print(n,flush=True)
    b.close()
