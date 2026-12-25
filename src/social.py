import sys,base64,os
from stickers import S,K,R,C,P,F,G,B,W,D
from patterns import vt
A='file:///home/claude/design/'
CSS='''@font-face{font-family:L;src:url(%sa/lalezar-arabic.woff2);unicode-range:U+0600-06FF,U+FB50-FDFF,U+FE70-FEFF}@font-face{font-family:L;src:url(%sa/lalezar-latin.woff2)}
@font-face{font-family:Bl;font-weight:800;src:url(%sa/baloo-arabic-800.woff2);unicode-range:U+0600-06FF,U+FB50-FDFF,U+FE70-FEFF}@font-face{font-family:Bl;font-weight:800;src:url(%sa/baloo-latin-800.woff2)}
@font-face{font-family:Rx;font-weight:100 900;src:url(%sa/readex-arabic.woff2);unicode-range:U+0600-06FF,U+FB50-FDFF,U+FE70-FEFF}@font-face{font-family:Rx;font-weight:100 900;src:url(%sa/readex-latin.woff2)}
*{box-sizing:border-box;margin:0}body{overflow:hidden;direction:rtl;color:#2E0E07;background:transparent}
#s{position:relative;overflow:hidden}#s>*,.a{position:absolute}.l{font-family:L;font-weight:400;line-height:1.02;white-space:nowrap}.b{font-family:Bl;font-weight:800;line-height:1.2;white-space:nowrap}.x{font-family:Rx;font-weight:600;line-height:1.5}
.r{color:#E30E0E}.w{color:#fff}.pill{display:inline-flex;align-items:center;justify-content:center;background:#E30E0E;color:#fff;border-radius:999px;border-style:solid;border-color:#2E0E07;font-family:Bl;font-weight:800;line-height:1;white-space:nowrap}
.card{background:#fff;border-style:solid;border-color:#2E0E07}img{display:block}'''.replace('%s',A)
def grid(s=96,bg=C,c='rgba(182,125,82,.2)',w=5):return f'background:{bg};background-image:linear-gradient({c} {w}px,transparent {w}px),linear-gradient(90deg,{c} {w}px,transparent {w}px);background-size:{s}px {s}px'
def pat(n,s):return f'background:url({A}pat/{n}.svg) 50% 50%/{s}'
def tile(k,x,y,w,rot=0):return f'<svg viewBox="-94 -62 188 126" style="left:{x-w/2}px;top:{y-w*.335}px;width:{w}px;height:{w*.67}px;transform:rotate({rot}deg);overflow:visible">{vt(k)}</svg>'
def m(n,x,y,h,ex=''):return f'<img src="{A}poses/{n}.png" style="left:{x}px;top:{y}px;height:{h}px;{ex}">'
def stk(n,x,y,w,rot=0):return f'<div style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg)">{S[n]}</div>'
def t(c,txt,size,pos,ex=''):return f'<div class="{c}" style="font-size:{size}px;{pos};{ex}">{txt}</div>'
def pill(txt,size,pos,bg=R,fg='#fff'):
    b=max(4,round(size*.13));return f'<div class="pill" style="{pos};font-size:{size}px;border-width:{b}px;padding:{size*.34:.0f}px {size*.72:.0f}px {size*.2:.0f}px;box-shadow:0 {b*1.3:.0f}px 0 {K};background:{bg};color:{fg}">{txt}</div>'
def card(x,y,w,h,body='',b=8,rd=28,bg='#fff',rot=0,sh=None):return f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-width:{b}px;border-radius:{rd}px;background:{bg};box-shadow:0 {sh or b+4}px 0 {K};transform:rotate({rot}deg)">{body}</div>'
def stamp(txt,size,pos,rot=-7,c=R,bg='#FFF6EC'):return f'<div class="l" style="{pos};font-size:{size}px;color:{c};background:{bg};border:{size*.1:.0f}px solid {c};border-radius:{size*.24:.0f}px;padding:{size*.2:.0f}px {size*.36:.0f}px {size*.24:.0f}px;transform:rotate({rot}deg)">{txt}</div>'
def disc(x,y,d,bg,b=10,sh=12,body=''):return f'<div style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;background:{bg};border:{b}px solid {K};box-shadow:0 {sh}px 0 {K};overflow:hidden">{body}</div>'
HS='text-shadow:0 .055em 0 #2E0E07'
O={}
def rowtiles(rows,step,w,W0,off=0):
    o='';ks='wprdpwdrwdrp'
    for j,(y,sh) in enumerate(rows):
        for i in range(-1,int(W0/step)+2):o+=tile(ks[(i*1+j*5)%12],i*step+sh,y+(14 if i%2 else -10),w,[-6,5,-4,6,-5,4][(i+j)%6])
    return o
# ---------- YouTube banner
side=''.join(tile(*a) for a in [('w',70,600,270,-6),('r',362,722,262,5),('p',80,840,270,4),('d',2210,610,262,5),('p',2490,650,270,-5),('r',2215,832,262,-4),('w',2495,880,270,5)])
O['Main-2560x1440']=(grid(128,w=6),rowtiles([(110,60),(352,260),(1090,60),(1335,260)],400,330,2560)+side+
 m('search',540,520,400)+t('b','بدوّرلك على <span class="r">أحسن حاجة</span>',118,'right:530px;top:520px')+t('b','في يوتيوب',118,'right:530px;top:650px')+
 pill('youtube.com/@z-youtubian',46,'right:530px;top:818px;direction:ltr'))
# ---------- thumbnails
O['Thumbnail-list-1280x720']=(pat('rays-cream','cover'),m('love',26,150,560)+pill('تتفرج على إيه لو…',50,'right:46px;top:40px')+t('l','بتحب',230,'right:46px;top:138px')+t('l r','الأفلام؟',230,'right:46px;top:342px')+stk('popcorn',520,60,220,-10)+
 card(790,592,340,100,t('l a','٤ قنوات',78,'inset:0;text-align:center;padding-top:7px'),8,26,G))
O['Thumbnail-number-1280x720']=(pat('rays-red','cover'),f'<svg viewBox="0 0 1280 720" style="inset:0;width:1280px;height:720px"><path d="M-20 -10H560L430 730H-20Z" fill="{C}" stroke="{K}" stroke-width="12"/></svg>'+m('wow',-62,130,520,'clip-path:inset(0 13% 0 0)')+t('l w','٢٬٧٤٣',262,'right:44px;top:130px',HS)+t('l w','قناة في سنة!',138,'right:50px;top:420px',HS))
O['Thumbnail-verdict-1280x720']=(pat('clues-kraft','760px'),card(40,90,520,330,f'<div class="a" style="inset:0;border-radius:20px;{pat("wall-cream","520px")}"></div>',10,34,rot=-5)+f'<img src="{A}a/lens.svg" style="left:170px;top:130px;width:470px">'+t('l','يستاهل',205,'right:46px;top:130px')+t('l r','وقتك؟',240,'right:46px;top:330px')+stamp('تم الفحص',84,'left:70px;top:540px',-6))
O['Thumbnail-money-1280x720']=(pat('rays-gold','cover'),m('sad',14,150,540)+pill('قضية الفلوس',54,'right:46px;top:42px')+t('l','مرتبك بيروح',158,'right:46px;top:150px')+t('l r','فين؟',290,'right:46px;top:300px')+card(700,620,300,34,'',7,17,'#fff')+f'<div style="left:707px;top:627px;width:62px;height:20px;border-radius:10px;background:{R}"></div>')
O['Thumbnail-versus-1280x720']=(f'background:{C}',f'<div style="left:640px;top:0;width:640px;height:720px;{pat("print-cream","cover")}"></div><div style="left:0;top:0;width:640px;height:720px;{pat("print-ink","cover")}"></div>'+f'<div style="left:632px;top:0;width:14px;height:720px;background:{K}"></div>'+t('l r','تحفة',230,'right:0;width:640px;top:70px;text-align:center')+t('l w','اتضحك',180,'left:0;width:640px;top:50px;text-align:center')+t('l w','علينا؟',180,'left:0;width:640px;top:205px;text-align:center')+m('love',810,352,340)+f'<div style="left:176px;top:412px;width:290px;height:290px;border-radius:50%;background:{F}"></div>'+m('sad',182,400,290)+disc(545,265,184,G,11,13)+t('l','ضد',104,'left:545px;width:184px;top:310px;text-align:center'))
person=f'<svg viewBox="0 0 520 640" style="left:20px;top:80px;width:520px;height:640px"><path d="M20 660C24 500 90 446 196 428C216 480 304 480 324 428C430 446 496 500 500 660Z" fill="{C}" stroke="{K}" stroke-width="12"/><path d="M200 350V430C220 474 300 474 320 430V350Z" fill="{F}" stroke="{K}" stroke-width="12"/><path d="M140 190C130 70 200 30 262 30S394 70 380 190C376 300 330 380 260 380S144 300 140 190Z" fill="{F}" stroke="{K}" stroke-width="12"/><path d="M130 200C110 60 190 8 262 8S414 60 390 200C370 150 350 130 300 126C240 122 170 130 130 200Z" fill="{B}" stroke="{K}" stroke-width="12"/></svg>'
O['Thumbnail-oncamera-1280x720']=(pat('tartan-cap','300px'),f'<div style="left:500px;top:40px;width:860px;height:560px;background:{C};border:12px solid {K};border-radius:40px;box-shadow:0 16px 0 {K};transform:rotate(-2deg)"></div>'+person+t('l','ليه بتتفرج',150,'right:50px;top:96px','transform:rotate(-2deg)')+t('l r','وتنسى؟',225,'right:50px;top:262px','transform:rotate(-2deg)')+pill('وشّك هنا',38,'left:200px;top:640px',K)+m('think',600,480,230))
O['Thumbnail-1280x720']=O['Thumbnail-list-1280x720']
# ---------- end screen: YouTube puts the real videos over the two frames and the circle
def slot(x,y,w,h):return f'<div style="left:{x-12}px;top:{y-12}px;width:{w+24}px;height:{h+24}px;border-radius:26px;background:{K};box-shadow:0 14px 0 {K}"></div><div style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:14px;{pat("tartan-cream","200px")}"></div>'
O['End-screen-1920x1080']=(grid(96),''.join(tile(*a) for a in[('p',60,90,240,-8),('r',50,1010,250,7),('w',1880,980,250,-7),('d',1870,70,230,6)])+slot(150,190,740,416)+slot(150,744,0,0).replace('left:138px','left:-999px')+
 pill('شوف دي بعدها',52,'left:334px;top:86px')+slot(1030,190,740,416)+pill('يوتيوب بيقترح لك',52,'left:1190px;top:86px',K)+
 disc(330,690,300,'#fff',12,14)+m('point',660,690,330)+t('b','القضية <span class="r">لسه مفتوحة</span>',76,'right:150px;top:716px;font-size:66px')+t('x','اشترك عشان توصلك اللي بعدها',34,'right:150px;top:826px'))
# ---------- Facebook / LinkedIn
O['FB-cover-1640x624']=(grid(82),''.join(tile(*a) for a in[('w',70,90,230,-7),('p',60,300,240,5),('r',90,520,230,-5),('p',1575,80,230,6),('d',1590,300,220,-6),('w',1550,530,240,5),('d',330,30,190,5),('r',1320,20,190,-5),('p',560,622,200,-5),('w',830,640,200,5),('r',1100,625,200,-4)])+m('search',250,110,390)+t('b','بدوّرلك على <span class="r">أحسن حاجة</span>',84,'right:230px;top:130px')+t('b','في يوتيوب',84,'right:230px;top:228px')+t('x','قنوات وفيديوهات وبلايليستات تستاهل وقتك',31,'right:230px;top:342px')+pill('youtube.com/@z-youtubian',34,'right:230px;top:412px;direction:ltr'))
O['LinkedIn-banner-1584x396']=(grid(79),''.join(tile(*a) for a in[('p',60,60,200,-6),('r',270,80,190,5),('w',90,215,190,5),('d',1562,50,140,6),('p',1566,340,150,-5),('r',1590,200,130,4)])+m('smart',420,56,300)+t('b','I dig through YouTube',68,'right:130px;top:56px;direction:ltr')+t('b r','so you don’t have to',68,'right:130px;top:132px;direction:ltr')+t('x','بدوّرلك على أحسن حاجة في يوتيوب',29,'right:130px;top:226px')+pill('youtube.com/@z-youtubian',30,'right:130px;top:290px;direction:ltr'))
# ---------- community vote
def vote(x,s,txt,k):return card(x,392,450,390,f'<div class="a" style="left:131px;top:34px;width:170px">{S[k]}</div>'+t('b a',txt,60,'left:0;right:0;top:232px;text-align:center'),9,36)+disc(x+178,740,94,R,8,9)+t('l w',s,62,f'left:{x+178}px;width:94px;top:760px;text-align:center')
O['Community-post-1080x1080']=(pat('clues-cream','700px'),pill('إنت القاضي',50,'left:50%;top:62px;transform:translateX(-50%)')+t('l','القضية الجاية <span class="r">في إيه؟</span>',128,'left:0;right:0;top:196px;text-align:center')+vote(570,'أ','أفلام','clapper')+vote(60,'ب','تاريخ','book')+m('think',90,846,214)+t('b','اكتب حرفك في الكومنتات',58,'right:70px;top:914px'))
# ---------- shorts covers (title inside 420–1500)
def short(p,big,red,pose,k,ps):
    return (pat(p,'cover' if 'rays' in p or 'print' in p else '760px'),pill(ps,60,'left:50%;top:436px;transform:translateX(-50%)')+t('l',big,210,'left:0;right:0;top:580px;text-align:center')+t('l r',red,250,'left:0;right:0;top:770px;text-align:center')+m(pose,0,1060,560,'left:50%;transform:translateX(-50%)')+(stk(k,770,1290,210,10) if k else ''))
O['Short-cover-1080x1920']=short('rays-cream','بتحب','الأفلام؟','love','popcorn','تتفرج على إيه لو…')
O['Short-cover-money-1080x1920']=short('clues-kraft','مرتبك بيروح','فين؟','sad','','قضية الفلوس')
O['Short-cover-story-1080x1920']=(pat('print-ink','cover'),pill('حكايات يوتيوب',60,'left:50%;top:436px;transform:translateX(-50%)')+t('l w','أول فيديو',210,'left:0;right:0;top:580px;text-align:center')+t('l','اتنشر إمتى؟',190,'left:0;right:0;top:785px;text-align:center',f'color:{F}')+disc(240,1040,600,C,16,20)+m('search',300,1090,500))
# ---------- carousel, 4 slides
foot=lambda s:t('x','@z_youtubian',30,'left:70px;bottom:52px;direction:ltr',f'color:{B}')+t('x',s,30,'right:70px;bottom:52px',f'color:{B}')
O['Carousel-cover-1080x1350']=(grid(108),''.join(tile(*a) for a in[('p',80,120,280,-7),('r',1000,110,270,6),('w',1030,700,260,-6),('d',40,690,250,7)])+pill('تتفرج على إيه لو…',56,'left:50%;top:216px;transform:translateX(-50%)')+t('l','بتحب <span class="r">الأفلام؟</span>',200,'left:0;right:0;top:344px;text-align:center')+t('b','٤ قنوات، كل واحدة بتعمل حاجة',56,'left:0;right:0;top:572px;text-align:center')+m('love',0,690,520,'left:50%;transform:translateX(-50%)')+foot('اسحب ←'))
def row(i,n,d,y,hi=0):return card(70,y,940,196,t('b a',n,60,'right:180px;top:22px')+t('x a',d,33,'right:180px;top:108px',f'color:{B}'),8,32,G if hi else '#fff')+disc(850,y+45,106,R,7,0)+t('l w',i,70,f'left:850px;width:106px;top:{y+68}px;text-align:center')
O['Carousel-steps-1080x1350']=(grid(108),t('b','مين <span class="r">يعمل إيه؟</span>',100,'right:70px;top:60px')+row('١','فيلم جامد','بيراجع الفيلم من غير حرق',240)+row('٢','من غير مونتاج','كلام طويل بعد ما تخرج من السينما',474)+row('٣','فيلملوخية','بيطلّع أخطاء الأفلام وبيضحّكك',708)+row('٤','Thomas Flight','إزاي الأفلام بتتعمل · بالإنجليزي',942)+foot('اسحب ←'))
O['Carousel-one-1080x1350']=(grid(108),card(70,90,940,540,f'<div class="a" style="inset:0;border-radius:32px;{pat("tartan-cream","260px")}"></div><div class="a" style="left:352px;top:150px;width:220px">{S["clapper"]}</div>',12,44)+pill('القناة ١',50,'right:110px;top:52px')+t('b','فيلم جامد',120,'right:70px;top:670px')+t('x','بيقولك الفيلم يستاهل التذكرة ولا لأ،<br>من غير ما يحرق عليك حاجة.',44,'right:70px;top:836px')+stamp('لازم تتفرج',72,'left:80px;top:1010px')+m('point',0,0,0)+t('x','ابدأ بآخر مراجعة نزلت',38,'right:70px;top:1034px',f'color:{D}')+foot('اسحب ←'))
O['Carousel-cta-1080x1350']=(pat('clues-kraft','760px'),card(70,130,940,1050,'',12,56,C)+m('talk' if 0 else 'win',0,190,470,'left:50%;transform:translateX(-50%)')+t('l','ابعتها لصاحبك',150,'left:0;right:0;top:690px;text-align:center')+t('l r','بتاع الأفلام',150,'left:0;right:0;top:840px;text-align:center')+pill('@z_youtubian',56,'left:50%;top:1024px;transform:translateX(-50%);direction:ltr')+t('x','كل الكريديت لأصحاب القنوات',30,'left:0;right:0;bottom:62px;text-align:center'))
# ---------- highlights: Instagram shows only the middle circle and writes the name itself
for n,k,p in(('start','flag','rays-cream'),('cases','folder','clues-cream'),('course','coin','tartan-cream'),('questions','question','clues-kraft'),('collab','envelope','print-cream')):
    O[f'HL-{n}-1080x1920']=(pat(p,'cover' if p[:5] in('rays-','print') else '520px'),stk(k,300,712,480))
# ---------- stories
O['Story-question-1080x1920']=(pat('clues-cream','760px'),pill('سؤال القضية',60,'left:50%;top:300px;transform:translateX(-50%)')+t('l','آخر قناة',190,'left:0;right:0;top:440px;text-align:center')+t('l r','اشتركت فيها؟',190,'left:0;right:0;top:625px;text-align:center')+card(110,880,860,330,'',12,48)+m('think',110,1290,400)+t('b','جاوب هنا',64,'right:160px;top:1330px'))
O['Story-newvideo-1080x1920']=(pat('rays-cream','cover'),pill('قضية جديدة',64,'left:50%;top:290px;transform:translateX(-50%)')+t('l','الفيديو <span class="r">نزل!</span>',210,'left:0;right:0;top:420px;text-align:center')+f'<div style="left:90px;top:690px;width:900px;height:506px;border-radius:40px;border:14px solid {K};box-shadow:0 18px 0 {K};{pat("tartan-cap","240px")}"></div>'+tile('r',540,940,330,-5)+m('point',0,1290,400,'left:50%;transform:translateX(-50%)'))
O['Quote-post-1080x1350']=(pat('print-cream','cover'),t('l r','”',420,'right:70px;top:70px')+t('l','يوتيوبي',240,'right:80px;top:330px')+t('l r','مش يوتيوبر',210,'right:80px;top:570px')+t('b','أنا بتفرج كتير عشان إنت تتفرج صح.',50,'right:80px;top:830px')+m('smart',70,900,370)+t('x','@z_youtubian',32,'right:80px;bottom:70px;direction:ltr'))
O['Course-cover-1920x1080']=(pat('clues-cream','760px'),card(90,150,820,720,f'<div class="a" style="inset:0;border-radius:44px;{pat("tartan-cap","300px")}"></div>',14,60,F,-3)+disc(210,220,580,C,16,18)+m('search',318,322,390)+pill('كورس الاستثمار',62,'right:110px;top:150px')+t('b','قضية',180,'right:110px;top:300px')+t('b r','الفلوس',230,'right:110px;top:490px')+t('x','للتعليم فقط، مش نصيحة استثمار',38,'right:110px;top:826px',f'color:{B}'))
O['Avatar-800x800']=(f'background:{G}',m('idle',0,96,600,'left:50%;transform:translateX(-50%)'))
O['Share-1200x630']=(grid(79),''.join(tile(*a) for a in[('p',40,60,200,-6),('r',30,560,200,6),('w',1160,60,200,6),('d',1165,560,200,-5)])+m('search',130,130,400)+t('b','هوية <span class="r">اليوتيوبي</span>',96,'right:120px;top:170px')+t('x','الماسكوت، الباترنز، والثامبنيل',36,'right:120px;top:310px')+pill('youtubian.samueledward.com',32,'right:120px;top:400px;direction:ltr'))
def html(css,body,w,h):return f'<!DOCTYPE html><meta charset="utf-8"><style>{CSS}body{{width:{w}px;height:{h}px}}#s{{width:{w}px;height:{h}px;{css}}}</style><div id="s">{body}</div>'
def size(n):return tuple(map(int,n.rsplit('-',1)[1].split('x')))
if __name__=='__main__':
    from playwright.sync_api import sync_playwright
    from PIL import Image,ImageOps
    only=sys.argv[1:]
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page();open('_.html','w').write('')
        for n,(css,body) in O.items():
            if only and not any(o in n for o in only):continue
            w,h=size(n);g.set_viewport_size(dict(width=w,height=h));open('_.html','w').write(html(css,body,w,h));g.goto(A+'_.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(120);g.screenshot(path=f'out/{n}.png')
        b.close()
    def sheet(L,cols,cw,ch,f):
        A=Image.new('RGB',(cols*cw,-(-len(L)//cols)*ch),'#777')
        for i,n in enumerate(L):A.paste(ImageOps.contain(Image.open(f'out/{n}.png').convert('RGB'),(cw-10,ch-10)),((i%cols)*cw,(i//cols)*ch))
        A.save(f)
    N=list(O);sheet([n for n in N if n.startswith('Thumb') and n!='Thumbnail-1280x720'],2,980,555,'/tmp/s1.png')
    sheet(['Main-2560x1440','End-screen-1920x1080','FB-cover-1640x624','LinkedIn-banner-1584x396','Course-cover-1920x1080'],2,980,555,'/tmp/s2.png')
    sheet([n for n in N if size(n)[1]>=1080 and size(n)[0]==1080 and not n.startswith('HL')],6,330,590,'/tmp/s3.png')
