import os,io
from social import *
E={}
def V(w,h,b,sw=0):return f'<svg viewBox="0 0 {w} {h}" style="left:0;top:0;width:{w}px;height:{h}px" fill="none" stroke-linecap="round" stroke-linejoin="round">{b}</svg>'
def mk(d,c=R,w=22,o=14):return f'<path d="{d}" stroke="{K}" stroke-width="{w+o}"/><path d="{d}" stroke="{c}" stroke-width="{w}"/>'
# marks drawn over video
E['mark-circle-500x340']=V(500,340,mk('M330 44C210 10 40 60 34 172C28 290 200 316 300 300C420 282 486 210 462 130C438 56 300 26 190 46',w=16))
E['mark-underline-600x110']=V(600,110,mk('M30 46C200 26 400 24 570 38C430 44 300 56 210 78',w=18))
E['mark-arrow-curve-360x300']=V(360,300,mk('M40 50C70 190 170 240 310 220M236 156L316 220L246 272'))
E['mark-arrow-left-360x200']=V(360,200,f'<g transform="translate(0 10)"><path d="M150 24L30 90L150 156V120H330V60H150Z" fill="{K}" stroke="{K}" stroke-width="14"/></g><path d="M150 24L30 90L150 156V120H330V60H150Z" fill="{G}" stroke="{K}" stroke-width="14"/>')
E['mark-check-260x230']=V(260,230,mk('M40 120L104 184L222 44',w=34,o=18))
E['mark-cross-230x230']=V(230,230,mk('M45 45L185 185M185 45L45 185',w=34,o=18))
E['mark-burst-420x420']=V(420,420,''.join(f'<path transform="rotate({i*45} 210 210)" d="M210 28V{92 if i%2 else 74}" stroke="{K}" stroke-width="30"/><path transform="rotate({i*45} 210 210)" d="M210 28V{92 if i%2 else 74}" stroke="{G}" stroke-width="16"/>' for i in range(8)))
E['mark-highlight-640x130']=V(640,130,f'<path d="M20 34L612 14L624 92L34 116Z" fill="{G}"/>')
E['mark-string-900x260']=V(900,260,f'<path d="M50 60C300 220 600 220 850 60" stroke="{K}" stroke-width="16"/><path d="M50 60C300 220 600 220 850 60" stroke="{R}" stroke-width="8"/>'+''.join(f'<circle cx="{x}" cy="68" r="28" fill="{K}"/><circle cx="{x}" cy="60" r="28" fill="{R}" stroke="{K}" stroke-width="8"/><path d="M{x-10} 50l8-6" stroke="#fff" stroke-width="7"/>' for x in(50,850)))
# numbers
for i,(a,l) in enumerate(zip('١٢٣٤٥','12345'),1):
    for q,ch in(('ar',a),('en',l)):E[f'num-{q}-{i}-240x256']=disc(10,8,220,R,12,14)+t('l w',ch,158 if q=='ar' else 150,f'left:10px;width:220px;top:{45 if q=="ar" else 48}px;text-align:center')
# frames: the middle is really empty, put the picture under them
def hole(w,h,x,y,iw,ih,r,b,c,extra=''):return V(w,h,f'<path fill-rule="evenodd" fill="{K}" d="{rr(x-b,y-b+16,iw+2*b,ih+2*b,r+b)}{rr(x,y,iw,ih,r)}"/><path fill-rule="evenodd" fill="{c}" stroke="{K}" stroke-width="10" d="{rr(x-b,y-b,iw+2*b,ih+2*b,r+b)}{rr(x,y,iw,ih,r)}"/>'+extra)
def rr(x,y,w,h,r):return f'M{x+r} {y}h{w-2*r}a{r} {r} 0 0 1 {r} {r}v{h-2*r}a{r} {r} 0 0 1 {-r} {r}h{-(w-2*r)}a{r} {r} 0 0 1 {-r} {-r}v{-(h-2*r)}a{r} {r} 0 0 1 {r} {-r}Z'
tape=lambda x,y,a:f'<g transform="translate({x} {y}) rotate({a})"><path d="M-90 -26L-78 -13L-90 0L-78 13L-90 26H90L78 13L90 0L78 -13L90 -26Z" fill="{F}" stroke="{K}" stroke-width="7"/></g>'
E['frame-screenshot-1400x900']=hole(1400,900,70,70,1260,740,14,24,'#fff',tape(120,92,-38)+tape(1280,92,38))
E['frame-video-1400x860']=hole(1400,860,50,40,1300,731,22,16,R)
E['frame-short-700x1200']=hole(700,1200,40,40,620,1102,34,18,C)
E['frame-phone-660x1300']=hole(660,1300,50,90,560,1100,20,34,K,f'<rect x="250" y="66" width="160" height="14" rx="7" fill="{B}"/><rect x="270" y="1212" width="120" height="10" rx="5" fill="{B}"/>')
E['frame-camera-circle-640x660']=V(640,660,f'<circle cx="320" cy="330" r="291" stroke="{K}" stroke-width="54"/><circle cx="320" cy="314" r="291" stroke="{K}" stroke-width="54"/><circle cx="320" cy="314" r="291" stroke="{R}" stroke-width="34"/>')
E['frame-polaroid-760x860']=hole(760,860,70,70,620,560,6,34,'#fff',f'<path d="M36 640H724V820a16 16 0 0 1-16 16H52a16 16 0 0 1-16-16Z" fill="{K}"/><path d="M36 640H724V804a16 16 0 0 1-16 16H52a16 16 0 0 1-16-16Z" fill="#fff" stroke="{K}" stroke-width="10"/><path d="M41 624H719V660H41Z" fill="#fff"/><path d="M70 630H690" stroke="{K}" stroke-width="10"/>')
# labels for on-camera
E['label-name-900x250']=card(20,30,760,150,t('b a','صامويل إدوارد',76,'right:44px;top:20px'),9,34)+pill('اليوتيوبي',46,'right:150px;top:150px')
E['label-name-blank-900x250']=card(20,30,760,150,'',9,34)+f'<div style="right:150px;top:156px;width:290px;height:66px;border-radius:60px;background:{R};border:6px solid {K};box-shadow:0 8px 0 {K}"></div>'
E['label-source-760x120']=card(14,12,730,84,f'<div class="a" style="right:0;top:0;bottom:0;width:190px;background:{B};border-radius:0 12px 12px 0"></div>'+t('b a w','المصدر',44,'right:26px;top:10px'),7,20)
E['label-case-760x190']=f'<div style="right:40px;top:14px;width:290px;height:80px;background:{P};border:8px solid {K};border-radius:20px 20px 0 0"></div>'+card(14,70,732,96,'',8,22,F)+t('b w','ملف القضية',46,'right:72px;top:22px;line-height:1')
E['label-stat-620x420']=card(16,14,588,376,f'<div class="a" style="left:50px;right:50px;bottom:44px;height:18px;border-radius:9px;background:#F1DCC4"></div><div class="a" style="left:50px;width:260px;bottom:44px;height:18px;border-radius:9px;background:{R}"></div>',11,44)
E['label-quote-1000x480']=card(16,14,968,436,t('l a r','”',250,'right:40px;top:26px'),11,46,C)
E['label-versus-300x320']=disc(12,10,276,G,14,16)+t('l','ضد',158,'left:12px;width:276px;top:76px;text-align:center')
E['label-warning-760x150']=pill('للتعليم فقط، مش نصيحة استثمار',46,'right:16px;top:24px',K)
for n,tx in(('checked','تم الفحص'),('must','لازم تتفرج'),('gem','جوهرة مخفية'),('free','لو فاضي'),('experts','للمتخصصين'),('skip','وفّر وقتك'),('shock','مش معقول!'),('closed','القضية اتقفلت')):E[f'stamp-{n}-760x260']=stamp(tx,120,'left:50%;top:40px;margin-left:0;translate:-50% 0',-5)
def bub(w,tx,c,fg):return V(w,250,f'<g transform="translate(0 14)"><path d="M50 14H{w-50}a34 34 0 0 1 34 34V126a34 34 0 0 1-34 34H150L96 216V160H50a34 34 0 0 1-34-34V48a34 34 0 0 1 34-34Z" fill="{K}" stroke="{K}" stroke-width="12"/></g><path d="M50 14H{w-50}a34 34 0 0 1 34 34V126a34 34 0 0 1-34 34H150L96 216V160H50a34 34 0 0 1-34-34V48a34 34 0 0 1 34-34Z" fill="{c}" stroke="{K}" stroke-width="12"/>')+t('b',tx,68,f'left:0;width:{w}px;top:46px;text-align:center;color:{fg}')
E['bubble-question-760x250']=bub(760,'عايز ترشيحات في إيه؟','#fff',K);E['bubble-found-560x250']=bub(560,'لقيتلك قناة!',R,'#fff');E['bubble-blank-760x250']=bub(760,'','#fff',K);E['bubble-blank-red-560x250']=bub(560,'',R,'#fff')
def tag(tx,w,c=P,fg='#fff'):return card(12,10,w-24,120,t('b a',tx,64,'left:0;right:0;top:14px;text-align:center',f'color:{fg}'),9,30,c)
for n,tx,w in(('science','علوم',300),('history','تاريخ',300),('movies','أفلام',300),('tech','تكنولوجيا',420),('money','فلوس',300),('learn','تعليم',300),('fun','ضحك',300),('blank','',360)):E[f'tag-{n}-{w}x150']=tag(tx,w,P,C)
E['tag-first-420x150']=tag('المركز الأول',420,G,K)
E['sticker-subscribe-520x240']=pill('اشترك',92,'left:50%;top:14px;transform:translateX(-50%)')
IC=dict(lens='<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.4 15.4L20.5 20.5"/>',folder='<path d="M3 7.5a2 2 0 0 1 2-2h4.2l2.2 2.3H19a2 2 0 0 1 2 2v7.2a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M3 11.5h18"/>',stamp='<path d="M9.2 13.5c0-3-1.7-4-1.7-6.2a4.5 4.5 0 0 1 9 0c0 2.2-1.7 3.2-1.7 6.2M5.5 13.5h13a1.5 1.5 0 0 1 1.5 1.5v2H4v-2a1.5 1.5 0 0 1 1.5-1.5zM4.5 20.8h15"/>',steps='<g fill="CC" stroke-width="1"><path d="M8 3.2c2.3 0 3 2.1 2.7 4.3-.2 1.7-1.2 2.6-2.7 2.6S5.500 9.200 5.300 7.500C5 5.300 5.700 3.200 8 3.200zM6.200 11.800h3.600c.2 1.800-.5 2.700-1.800 2.700s-2-.9-1.800-2.700zM16 9.200c2.300 0 3 2.100 2.700 4.300-.2 1.700-1.200 2.600-2.700 2.600s-2.500-.9-2.700-2.600c-.3-2.200.4-4.300 2.700-4.300zM14.200 17.800h3.600c.2 1.800-.5 2.700-1.800 2.700s-2-.9-1.800-2.700z"/></g>',bell='<path d="M6 16.200v-5.400a6 6 0 0 1 12 0v5.400l1.800 1.800H4.200zM10 21h4M12 4.800V3"/>',thumb='<path d="M7.500 11l3.700-7.200c1.600 0 2.500 1 2.500 2.500v3.200h4.600a2 2 0 0 1 2 2.400l-1.200 6.200a2.200 2.200 0 0 1-2.200 1.800H7.500zM3.500 11h4v8.900h-4z"/>',plane='<path d="M21 3L3 10.200l7 3.100 3.200 7.200zM10 13.300L21 3"/>',tile='<rect x="2.800" y="5" width="18.400" height="14" rx="3"/><path d="M10 9.200v5.600M14 9.200v5.600"/>',tag='<path d="M3.200 12V4.700A1.500 1.500 0 0 1 4.700 3.200H12l8.800 8.800-8.800 8.800z"/><circle cx="7.900" cy="7.900" r="1.200"/>',list='<path d="M9 6h12M9 12h12M9 18h12"/><path d="M3.800 6h.1M3.800 12h.1M3.800 18h.1" stroke-width="3.600"/>',chat='<path d="M5 4h14a2 2 0 0 1 2 2v8.500a2 2 0 0 1-2 2h-7L7 21v-4.500H5a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/>',save='<path d="M6 3.500h12v17l-6-4.700-6 4.700z"/>',cam='<path d="M4.500 7.500h3L9 5h6l1.500 2.500h3A1.500 1.500 0 0 1 21 9v9a1.500 1.500 0 0 1-1.500 1.500h-15A1.500 1.500 0 0 1 3 18V9a1.500 1.500 0 0 1 1.500-1.500z"/><circle cx="12" cy="13" r="3.600"/>',clock='<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.500 2.500"/>')
def icon(n):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="{K}" stroke-width="2.300" stroke-linecap="round" stroke-linejoin="round">{IC[n].replace("CC",K)}</svg>'
def btn(n):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 128"><rect x="4" y="12" width="112" height="112" rx="32" fill="{K}"/><rect x="7.500" y="7.500" width="105" height="105" rx="28" fill="{R}" stroke="{K}" stroke-width="7"/><g transform="translate(26 26) scale(2.830)" fill="none" stroke="#fff" stroke-width="2.300" stroke-linecap="round" stroke-linejoin="round">{IC[n].replace("CC","#fff")}</g></svg>'
if __name__=='__main__':
    from playwright.sync_api import sync_playwright
    from PIL import Image,ImageOps
    os.makedirs('kit/svg',exist_ok=True)
    ims=[]
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(device_scale_factor=1.5)
        def shot(n,css,body,w,h):
            g.set_viewport_size(dict(width=w,height=h));open('_.html','w').write(html(css,body,w,h));g.goto(A+'_.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(60);g.screenshot(path=f'kit/{n}.png',omit_background=True);ims.append(n)
        for n,body in E.items():
            w,h=size(n);k=n.rsplit('-',1)[0];shot(k,'',body,w,h)
            if n.startswith('mark-'):
                i=body.index('<svg');open(f'kit/svg/{k}.svg','w').write(body.replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" ',1))
        for n,s in S.items():open(f'kit/svg/obj-{n}.svg','w').write(s);shot('obj-'+n,'',f'<div style="inset:0">{s}</div>',400,414)
        for n in IC:
            open(f'kit/svg/icon-{n}.svg','w').write(icon(n));shot('icon-'+n,'',f'<div style="inset:0">{icon(n)}</div>',300,300)
            open(f'kit/svg/button-{n}.svg','w').write(btn(n));shot('button-'+n,'',f'<div style="inset:0">{btn(n)}</div>',300,320)
        from patterns import S as PT
        g2=b.new_page();os.makedirs('bgs',exist_ok=True)
        for n in PT:
            big=n[:4] in('prin','rays');z='cover' if big else {'clue':'700px','tart':'300px','paus':'300px','z-re':'300px','z-cr':'300px','z-in':'300px','wall':'1100px','step':'460px'}[n[:4]]
            for w,h in((1920,1080),(1080,1920)):
                g2.set_viewport_size(dict(width=w,height=h));open('_.html','w').write(html(pat(n,z),'',w,h));g2.goto(A+'_.html');g2.wait_for_timeout(50);g2.screenshot(path=f'bgs/{n}-{w}x{h}.png')
        b.close()
    X=Image.new('RGB',(9*215,-(-len(ims)//9)*190),'#8FA3A0')
    for i,n in enumerate(ims):
        m_=ImageOps.contain(Image.open(f'kit/{n}.png'),(205,180));X.paste(m_,((i%9)*215,(i//9)*190),m_)
    X.save('/tmp/k.png');print(len(ims))
