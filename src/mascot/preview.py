import base64,subprocess,os,numpy as np,wave
from playwright.sync_api import sync_playwright
R=[('wow','واو','بعد أغرب معلومة',1.8),('think','بفكّر','قبل السؤال',2.2),('smart','اختيار ذكي','مع الخطوة الصح',1.8),('bored','ممل','لما الفيديو يطوّل',2.4),('search','بيدوّر','أول القضية',2.6),('stamp','تم الفحص','مع الحكم',2.2)]
f=base64.b64encode(open('a/baloo.woff2','rb').read()).decode()
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=1080,height=1920))
    for k,a,s,d in R:
        g.set_content(f'''<style>@font-face{{font-family:B;src:url(data:font/woff2;base64,{f})}}body{{margin:0;width:1080px;height:1920px;background:#FFF6EC;font-family:B;direction:rtl;text-align:center;color:#2E0E07}}
.p{{position:absolute;inset:0;background:repeating-linear-gradient(0deg,#5A3829 0 5px,transparent 5px 120px),repeating-linear-gradient(90deg,#5A3829 0 5px,transparent 5px 120px),#B67D52}}
.c{{position:absolute;inset:70px;background:#FFF6EC;border:10px solid #2E0E07;border-radius:56px;box-shadow:0 14px 0 #2E0E07}}
h1{{position:absolute;top:1290px;width:100%;margin:0;font-size:150px;line-height:1.2;color:#E30E0E}}h2{{position:absolute;top:1490px;width:100%;margin:0;font-size:62px;color:#5A3829}}</style><div class=p></div><div class=c></div><h1>{a}</h1><h2>{s}</h2>''');g.wait_for_timeout(250);g.screenshot(path=f'frames/bg-{k}.png')
    b.close()
cues=dict(wow=[('swish',.12),('bubble',.2),('pop',.58)],think=[('tick',.45),('tick',.73),('pop',1.01)],smart=[('swish',.3),('ding',.74)],bored=[('tick',.6),('tick',.72),('tick',.99),('bubble',1.82)],search=[('pop',.12),('swish',.9),('tick',1.95)],stamp=[('swish',.3),('thud',.55)])
os.makedirs('out/pack',exist_ok=True)
run=lambda *a:subprocess.run(['ffmpeg','-y','-v','error',*map(str,a)],check=True)
tot=sum(r[3] for r in R);A=np.zeros(int(48000*tot)+48000);T=0
for k,a,s,d in R:
    for n,t in cues[k]:
        w=np.frombuffer(wave.open(f'sfx/{n}.wav').readframes(10**7),np.int16)/32768;i=int((T+t)*48000);A[i:i+len(w)]+=w*.6
    T+=d
    run('-framerate',30,'-i',f'frames/{k}/%03d.png','-c:v','prores_ks','-profile:v','4444','-pix_fmt','yuva444p10le',f'out/pack/zy-react-{k}.mov')
    run('-framerate',30,'-i',f'frames/{k}/%03d.png','-c:v','libvpx-vp9','-pix_fmt','yuva420p','-crf',24,'-b:v',0,'-cpu-used',4,f'out/pack/zy-react-{k}.webm')
    run('-loop',1,'-framerate',30,'-i',f'frames/bg-{k}.png','-framerate',30,'-i',f'frames/{k}/%03d.png','-filter_complex','[0][1]overlay=0:180:shortest=1,format=yuv420p','-c:v','libx264','-crf',16,f'frames/p-{k}.mp4')
A=np.clip(A[:int(48000*tot)],-1,1)
with wave.open('frames/a.wav','w') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes((A*32767).astype(np.int16).tobytes())
open('frames/l.txt','w').write(''.join(f"file 'p-{r[0]}.mp4'\n" for r in R))
run('-f','concat','-i','frames/l.txt','-i','frames/a.wav','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart','out/Mascot-Reactions-Preview.mp4')
