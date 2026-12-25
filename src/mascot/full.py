import sys,os,subprocess
from playwright.sync_api import sync_playwright
R=dict(wow=1.8,think=2.2,smart=1.8,bored=2.4,search=2.6,stamp=2.2,laugh=2,doubt=2.2,love=2.1,sad=2.4,win=2.2,point=2.2,pointr=2.2,talk=2);C=dict(sub=4,like=2.8,share=3,follow=3.2,comment=3.2,save=2.8)
os.makedirs('out/web',exist_ok=True);run=lambda *a:subprocess.run(['ffmpeg','-y','-v','error',*map(str,a)],check=True)
mode=sys.argv[1]
if len(sys.argv)>2:R={k:v for k,v in R.items() if k==sys.argv[2]};C={}
with sync_playwright() as p:
    b=p.chromium.launch()
    if mode=='banner':
        os.makedirs('frames/banner',exist_ok=True)
        g=b.new_page(viewport=dict(width=1920,height=1080),device_scale_factor=4/3);g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/mascot/banner.html');g.wait_for_load_state('networkidle');g.evaluate("Promise.all([document.fonts.load('800 50px Baloo','اشترك'),document.fonts.load('800 50px Baloo','abc')])");g.wait_for_timeout(300)
        for i in range(360):
            g.evaluate(f"at({i/30})");g.screenshot(path=f'frames/banner/{i:03d}.jpg',type='jpeg',quality=94)
        run('-framerate',30,'-i','frames/banner/%03d.jpg','-c:v','libx264','-crf',17,'-pix_fmt','yuv420p','-movflags','+faststart','out/web/zy-video-banner-2560x1440.mp4')
        run('-framerate',30,'-i','frames/banner/%03d.jpg','-vf','scale=1280:-2','-c:v','libx264','-crf',22,'-pix_fmt','yuv420p','-movflags','+faststart','out/web/banner-1280.mp4')
    else:
        g=b.new_page(viewport=dict(width=1080,height=1640));g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/mascot/stage.html');g.wait_for_load_state('networkidle');g.evaluate("document.fonts.load('800 50px \"Baloo Bhaijaan 2\"','اشترك @z')");g.wait_for_timeout(300)
        for S,fn,y,h,pre in((R,'R',0,1080,'react'),(C,'C',1080,560,'cta')):
            for n,d in S.items():
                k=f'{pre}-{n}';os.makedirs('frames/'+k,exist_ok=True)
                for f in os.listdir('frames/'+k):os.remove(f'frames/{k}/{f}')
                for i in range(round(d*30)):
                    g.evaluate(f"{fn}('{n}',{i/30}{',{pop:'+('false' if n=='talk' else 'true')+'}' if fn=='R' else ''})");g.screenshot(path=f'frames/{k}/{i:03d}.png',omit_background=True,clip=dict(x=0,y=y,width=1080,height=h))
                run('-framerate',30,'-i',f'frames/{k}/%03d.png','-c:v','prores_ks','-profile:v','4444','-pix_fmt','yuva444p10le','-alpha_bits',8,'-qscale:v',18,f'out/web/zy-{k}.mov')
                run('-framerate',30,'-i',f'frames/{k}/%03d.png','-c:v','libvpx-vp9','-pix_fmt','yuva420p','-crf',26,'-b:v',0,'-cpu-used',4,f'out/web/zy-{k}.webm')
                print(k,flush=True)
    b.close()
