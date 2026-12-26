#!/usr/bin/env python3
"""بيبني صفحات الموقع من content.py وcourse.json. شغّله بعد أي تعديل: python3 site/build.py"""
import json,html,os,sys
S=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(S);sys.path.insert(0,S);sys.dont_write_bytecode=True
import content as K
C=json.load(open(f'{S}/course.json',encoding='utf-8'))
e=lambda s:html.escape(str(s),quote=True);U='https://z-youtubian.samueledward.com'
ar=lambda n:str(n).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
CH='https://www.youtube.com/@z-youtubian';FORM='https://forms.gle/tjXNGU5RRNHiiT1t6';PL='https://youtube.com/playlist?list=PLYJnO7zbMfTI'
def rows(t,keys):
    out=[]
    for l in t.strip().splitlines():
        c=[x.strip() for x in l.split('|')];assert len(c)>=len(keys),l
        d=dict(zip(keys,c))
        for x in c[len(keys):]:k,_,v=x.partition('=');d[k]=v or True
        out.append(d)
    return out
F=rows(K.FIELDS,['id','name','title','line','icon','pose']);FN={f['id']:f['name'] for f in F}
chs=rows(K.CHANNELS,['f','ch','at','lang','for','why']);vids=rows(K.VIDEOS,['f','v','t','ch','lang','min','for','why']);lists=rows(K.LISTS,['f','id','v','t','ch','lang','n','for','why'])
for x in chs+vids+lists:assert x['f'] in FN and x['lang'] in('ar','en'),x
KINDS=[('channels','قنوات','القنوات','تابعها وسيب الباقي عليها.','قناة','قنوات',chs),('videos','فيديوهات','فيديوهات لازم تتفرج عليها','فيديو واحد يغيّر نظرتك لموضوع.','فيديو','فيديوهات',vids),('playlists','بلايليستات وكورسات','بلايليستات وكورسات','كورسات كاملة ببلاش، مستخبية قدام عينك.','كورس','كورسات',lists)]
def cnt(n,one,many):
    if n==1:return f'{one} {"واحدة" if one=="قناة" else "واحد"}'
    if n==2:return {'قناة':'قناتين','فيديو':'فيديوهين','كورس':'كورسين'}[one]
    return f'{ar(n)} {many if n<=10 else one}'
def dur(m):
    m=int(m)
    if m>=60:
        h,r=divmod(m,60);t={1:'ساعة',2:'ساعتين'}.get(h,ar(h)+' ساعات');return t+(f' و{ar(r)} د' if r else '')
    return f'{ar(m)} دقايق' if 3<=m<=10 else f'{ar(m)} دقيقة'
NAV=[('tour','الجولة','/tour'),('channels','قنوات','/channels'),('videos','فيديوهات','/videos'),('playlists','بلايليستات وكورسات','/playlists'),('course','كورس الفلوس','/course'),('calc','الحاسبة','/calc/'),('brand','الهوية','/brand/')]
def page(path,title,desc,body,cur=''):
    nav=''.join(f'<a href="{h}" data-n="{i}"{" aria-current=page" if cur==i else ""}>{n}</a>' for i,n,h in NAV);url=U+('/' if path=='index' else '/'+path)
    open(f'{R}/{path}.html','w',encoding='utf-8').write(f'''<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title>
<meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{U}/img/share.png"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#FFF6EC"><link rel="icon" href="/brand/assets/favicon.png"><link rel="stylesheet" href="/site/site.css?v=3"></head><body>
<a class="skip" href="#main">روح للمحتوى</a>
<header class="top"><a class="logo" href="/"><img src="/brand/assets/favicon.png" alt="" width="44" height="44"><span>اليوتيوبي<small dir="ltr">Z-Youtubian</small></span></a><nav aria-label="الأقسام">{nav}</nav><a class="btn sm" href="{CH}?sub_confirmation=1">اشترك</a></header>
<main id="main">{body}</main>
<footer><div class="in"><img src="/img/pose/love.webp" alt="" width="120" height="120" loading="lazy"><div><p class="big">يوتيوبي مش يوتيوبر</p><p>كل القنوات والفيديوهات ملك أصحابها، وإحنا بندلّك عليها بس. اللينكات بتوديك ليوتيوب على طول.</p><p class="lk"><a href="{CH}">يوتيوب</a><a href="https://www.instagram.com/z_youtubian">إنستجرام</a><a href="https://www.tiktok.com/@z_youtubian">تيك توك</a><a href="https://www.facebook.com/zyoutubian">فيسبوك</a><a href="{FORM}">رشّحلي قناة</a><a href="/tour">جولة في الموقع</a><a href="/brand/">هوية القناة</a></p></div></div></footer>
<script src="/site/site.js?v=3"></script></body></html>
''')
# ---- الكروت التلاتة
def tags(p,extra=''):
    return f'<p class="tg"><span>{FN[p["f"]]}</span><span>{"عربي" if p["lang"]=="ar" else "إنجليزي"}</span>{extra}{"<span class=gem>جوهرة مخفية</span>" if p.get("gem") else ""}{f"<span class=st>{p["stamp"]}</span>" if p.get("stamp") else ""}</p>'
def attrs(p,k):
    f=next(x for x in F if x['id']==p['f']);t=' '.join([p['ch'],p.get('at',''),p.get('t',''),p['for'],p['why'],f['name'],f['title']])
    return f'data-k="{k}" data-f="{p["f"]}" data-l="{p["lang"]}" data-t="{e(t)}"'
reel=lambda p:f'<a href="https://www.youtube.com/shorts/{p["reel"]}">الريل بتاعنا</a>' if p.get('reel') else ''
TONE=['r','k','p','w']
def av(p,i=0,cls='av'):
    if os.path.exists(f'{R}/img/ch/{p["at"]}.webp'):return f'<img class="{cls}" src="/img/ch/{p["at"]}.webp" alt="" width="144" height="144" loading="lazy">'
    w=p['ch'].replace('The ','').split();m=(w[0][0]+w[1][0]).upper() if p['ch'].isascii() and len(w)>1 else w[0].removeprefix('ال').lstrip('اأإ')[0].upper()
    ic=next(f['icon'] for f in F if f['id']==p['f'])
    return f'<span class="avw" aria-hidden="true"><span class="{cls} mono {TONE[sum(map(ord,p["at"]))%4]}">{m}</span><img src="/brand/elements/svg/obj-{ic}.svg" alt="" width="34" height="34"></span>'
def c_ch(p,h='h3'):
    u=f'https://www.youtube.com/@{p["at"]}'
    return f'<article class="pick chn" {attrs(p,"channels")}><div class="hdr">{av(p)}<div><{h}><bdi>{e(p["ch"])}</bdi></{h}>{tags(p)}</div></div><p class="fo"><b>يناسبك لو:</b> {e(p["for"])}</p><p>{e(p["why"])}</p><p class="go"><a class="btn sm" href="{u}">افتح القناة</a>{reel(p)}</p></article>'
def cover(p,big=''):return f'<img src="https://i.ytimg.com/vi/{p["v"]}/{p.get("thumb","maxresdefault")}.jpg" alt="" width="1280" height="720" loading="lazy">'
def c_vi(p,h='h3'):
    u=f'https://www.youtube.com/watch?v={p["v"]}'
    return f'<article class="pick vid" {attrs(p,"videos")}><a class="th" href="{u}" tabindex="-1" aria-hidden="true">{cover(p)}<span class="du">{dur(p["min"])}</span></a><div class="bd">{tags(p)}<{h}><bdi>{e(p["t"])}</bdi></{h}><p class="by"><bdi>{e(p["ch"])}</bdi></p><p class="fo"><b>يناسبك لو:</b> {e(p["for"])}</p><p>{e(p["why"])}</p><p class="go"><a class="btn sm" href="{u}">اتفرج</a>{reel(p)}</p></div></article>'
def c_pl(p,h='h3'):
    own=p['id'].startswith('/');u=p['id'] if own else f'https://www.youtube.com/playlist?list={p["id"]}';im='<img src="/img/course/01.webp" alt="" width="800" height="450" loading="lazy">' if own else cover(p)
    return f'<article class="pick pls" {attrs(p,"playlists")}><a class="th" href="{u}" tabindex="-1" aria-hidden="true">{im}<span class="du">{ar(p["n"])} {"فيديوهات" if int(p["n"])<=10 else "فيديو"}</span></a><div class="bd">{tags(p)}<{h}><bdi>{e(p["t"])}</bdi></{h}><p class="by"><bdi>{e(p["ch"])}</bdi></p><p class="fo"><b>يناسبك لو:</b> {e(p["for"])}</p><p>{e(p["why"])}</p><p class="go"><a class="btn sm" href="{u}">ابدأ الكورس</a>{reel(p)}</p></div></article>'
CARD={'channels':c_ch,'videos':c_vi,'playlists':c_pl}
def fil(fields=True,only=None):
    b='<div class="fi" role="group" aria-label="اللغة" data-g="l"><button data-v="" aria-pressed="true">كل اللغات</button><button data-v="ar" aria-pressed="false">بالعربي</button><button data-v="en" aria-pressed="false">بالإنجليزي</button></div>'
    if fields:b='<div class="fi" role="group" aria-label="المجال" data-g="f"><button data-v="" aria-pressed="true">كل المجالات</button>'+''.join(f'<button data-v="{f["id"]}" aria-pressed="false">{f["name"]}</button>' for f in F if f['id'] in only)+'</div>'+b
    return f'<div class="fbar">{b}</div>'
CK=f'<p class="em" id="no" hidden>مفيش حاجة بالفلتر ده لسه. <a href="{FORM}">رشّحلي حاجة</a>.</p><p class="ck">آخر مراجعة للينكات: {K.CHECKED}. لقيت لينك واقع أو عندك ترشيح أحسن؟ <a href="{FORM}">قولي</a>.</p>'
# ---- الرئيسية
LOGO=[next(c for c in chs if c['at']==a) for a in ['kurzgesagt','FilmGamed','crashcourse' if any(c['at']=='crashcourse' for c in chs) else 'TEDEd','a5drcom','veritasium','TwoCentsPBS','EasyGerman','MokhbirEqtisadi']]
def wall():
    o='';j=0
    for i,k in enumerate('wLprLdLpLwrLpLdL'):
        if k=='L':o+=f'<i class="tl"><img src="/img/ch/{LOGO[j%8]["at"]}.webp" alt=""></i>';j+=1
        else:o+=f'<i class="t{k}"></i>'
    return f'<div class="wall" aria-hidden="true">{o}</div>'
vv=lambda n:f'<video muted loop playsinline preload="none" poster="/img/pose/{n[1]}.webp"><source src="/brand/media/zy-react-{n[0]}.mov" type=\'video/mp4; codecs="hvc1"\'><source src="/brand/media/zy-react-{n[0]}.webm" type="video/webm"></video>'
cl=''.join(av(next(c for c in chs if c['at']==a),0,'av a%d'%i) for i,a in enumerate(['Primateeconomics','OverSimplified','osloop','numberphile','MarkRober','ElMekaneky','bbclearningenglish','TED','SouthernShotty']))
kinds=f'''<a class="kind k1" href="/channels"><div class="art cl"><div>{cl}</div></div><h3>قنوات</h3><p>تابعها وسيب الباقي عليها.</p><b>{cnt(len(chs),"قناة","قنوات")}</b></a>
<a class="kind k2" href="/videos"><div class="art fan">{''.join(cover(v) for v in (vids[2],vids[7],vids[6]))}</div><h3>فيديوهات لازم تتفرج عليها</h3><p>فيديو واحد يغيّر نظرتك لموضوع.</p><b>{cnt(len(vids),"فيديو","فيديوهات")}</b></a>
<a class="kind k3" href="/playlists"><div class="art stk">{cover(lists[2])}</div><h3>بلايليستات وكورسات</h3><p>كورسات كاملة ببلاش، مستخبية قدام عينك.</p><b>{cnt(len(lists),"كورس","كورسات")}</b></a>'''
tot=lambda i:sum(x['f']==i for x in chs+vids+lists)
fields=''.join(f'<a class="fld" href="/{f["id"]}"><img src="/brand/elements/svg/obj-{f["icon"]}.svg" alt="" width="72" height="72"><span><b>{f["name"]}</b><small>{ar(tot(f["id"]))} ترشيح{"ات" if 3<=tot(f["id"])<=10 else ""}</small></span></a>' for f in F)
FACES=[('wow','wow','واو!'),('think','think','بفكّر'),('smart','smart','اختيار ذكي'),('bored','bored','ممل'),('search','search','بدوّر'),('stamp','win','تم الفحص')]
faces=''.join(f'<button data-a="{a}" data-p="{p}" aria-pressed="{"true" if a=="wow" else "false"}">{t}</button>' for a,p,t in FACES)
brand=f'''<section class="brd"><div class="in"><div class="stage">{vv(("wow","wow"))}</div><div><h2>مين اليوتيوبي؟</h2><p>محقق بيدوّر في يوتيوب مكانك. طاقية تحقيق، وعدسة، وبِيونة. دوس وشوف وشوشه:</p><div class="faces" role="group" aria-label="وشوش الماسكوت">{faces}</div><div class="pal" aria-hidden="true">{"".join(f'<i style="background:{c}"></i>' for c in ("#E30E0E","#2E0E07","#FFF6EC","#B67D52","#F5B731","#E7C9A6"))}</div><p class="go"><a class="btn" href="/brand/">جولة في هوية القناة</a><a href="/brand/#colors">الألوان والخطوط والاستيكرات</a></p></div></div></section>'''
_l=''.join(f'<img src="/img/ch/{c["at"]}.webp" alt="" width="68" height="68" loading="lazy">' for c in chs[::-1] if os.path.exists(f'{R}/img/ch/{c["at"]}.webp'));MQ=_l*2
grid=''.join(CARD[k](x) for k,*_,L in KINDS for x in L)
page('index','اليوتيوبي | أحسن حاجة في يوتيوب، في كل مجال','قنوات وفيديوهات وبلايليستات تستاهل وقتك في ١١ مجال: أفلام، فلوس، مذاكرة، علوم، هندسة، تصميم، لغات وغيرهم. وكل ترشيح معاه يناسب مين وليه.',f'''
<section class="hero">{wall()}<div class="in"><div id="mas">{vv(("pointr","smart"))}</div><div class="ht"><h1>عايز تتفرج على إيه؟</h1><p>أحسن ما في يوتيوب، في كل مجال. إنت اتفرج، والتدوير عليّا.</p><form id="sf" role="search"><label class="vh" for="q">دوّر في الترشيحات</label><input id="q" type="search" placeholder="أفلام، مرتبي، ألماني…" autocomplete="off"><button class="btn">دوّر</button></form><p class="sub"><a class="btn wh sm" href="/tour">ابدأ الجولة<i class="pl"></i></a><button class="rnd" id="rnd">مش عارف؟ اختارلي إنت</button></p></div></div></section>
<section class="in" id="res" hidden><div class="sh"><h2 id="rh" aria-live="polite"></h2><button class="rnd" id="clr">ارجع للرئيسية</button></div><div class="grid">{grid}</div><p id="no" class="em" hidden>ملقتش حاجة بالكلمة دي لسه. <a href="{FORM}">اطلبها مني</a> وأنا أدوّرلك.</p></section>
<div id="hm2"><a class="mq" href="/channels" aria-label="كل القنوات" style="display:block"><div>{MQ}</div></a><section class="in"><h2>قضية النهارده</h2><div class="dayw"><img class="stm" src="/brand/elements/png/stamp-must.png" alt=""><div id="day"></div></div></section><section class="in" style="padding-top:10px"><h2>تحب تبدأ بإيه؟</h2><div class="kinds">{kinds}</div></section>
<section class="flds"><div class="in"><h2>ولا عندك مجال في دماغك؟</h2><div class="fgrid">{fields}</div></div></section>
<section class="in own"><a class="ow" href="/course"><img src="/img/course/01.webp" alt="" width="800" height="450" loading="lazy"><div><h2>كورس الفلوس، ببلاش</h2><p>من «يعني إيه فلوس؟» لحد «أول مليون»، بالعامية ومن الصفر.</p><span class="btn sm">افتح الكورس</span></div></a><a class="ow" href="/calc/"><div class="ca"><img src="/img/calc.webp" alt="" width="780" height="900" loading="lazy"></div><div><h2>فلوسك هتبقى كام بعد سنين؟</h2><p>احسب الرصيد، وقيمته بفلوس النهارده بعد التضخم.</p><span class="btn sm">افتح الحاسبة</span></div></a></section>
{brand}
<section class="ask"><div class="in"><h2>مش لاقي اللي بتدوّر عليه؟</h2><p>قولي عايز تتعلم أو تتفرج على إيه، وأنا أفتحلك قضية.</p><a class="btn" href="{FORM}">رشّحلي قناة</a></div></section></div>''')
# ---- صفحات الأنواع
def head(cls,pose,pill,h1,line,extra='',obj=''):return f'<section class="hd {cls}"><div class="in">{f"<img class=obj src=/brand/elements/svg/obj-{obj}.svg alt=>" if obj else ""}<img src="/img/pose/{pose}.webp" alt="" width="260" height="260"><div><p class="pill">{pill}</p><h1>{e(h1)}</h1><p>{e(line)}</p>{extra}</div></div></section>'
for (k,n,ti,line,one,many,L),po in zip(KINDS,('wow','love','smart')):
    b=head(k,po,cnt(len(L),one,many),ti,line)+'<section class="in">'+fil(True,{x['f'] for x in L})
    for f in F:
        g=[x for x in L if x['f']==f['id']]
        if g:b+=f'<div class="gr" id="{f["id"]}"><div class="sh"><h2>{f["name"]}</h2><a href="/{f["id"]}">كل حاجة في {f["name"]}</a></div>'+(f'<p class="note">{K.NOTES[f["id"]]}</p>' if f['id'] in K.NOTES else '')+f'<div class="grid">{"".join(CARD[k](x) for x in g)}</div>'+(f'<button class="more" data-v="{f["id"]}" hidden></button>' if len(g)>6 else '')+'</div>'
    page(k,f'{ti}: {cnt(len(L),one,many)} | اليوتيوبي',f'{line} متقسمة على المجالات، وكل ترشيح معاه يناسب مين وليه.',b+CK+'</section>',k)
# ---- صفحات المجالات
for f in F:
    b=head(f'alt{F.index(f)%3}',f['pose'],'تتفرج على إيه…',f['title'],f['line'],'',f['icon'])+'<section class="in">'+(f'<p class="note">{K.NOTES[f["id"]]}</p>' if f['id'] in K.NOTES else '')+fil(False)
    for k,n,ti,_,one,many,L in KINDS:
        g=[x for x in L if x['f']==f['id']]
        if g:b+=f'<div class="gr"><div class="sh"><h2>{ti}</h2><a href="/{k}">{n} في كل المجالات</a></div><div class="grid">{"".join(CARD[k](x) for x in g)}</div></div>'
    page(f['id'],f'{f["title"]}: {ar(tot(f["id"]))} ترشيح | اليوتيوبي',f'{f["line"]} قنوات وفيديوهات وكورسات، وكل ترشيح معاه يناسب مين وليه.',b+CK+'</section>',f['id'])
# ---- الكورس
it=''.join(f'''<li><a href="https://www.youtube.com/watch?v={v['v']}"><img src="/img/course/{v['img']}.webp" alt="" width="800" height="450" loading="lazy"><div><h2>{e(v['t'])}</h2><p>{e(v['d'])}</p><span>{dur(v['min'])}</span></div></a></li>''' for v in C)
page('course','قضية الفلوس: كورس محو الأمية المالية ببلاش | اليوتيوبي','كورس كامل ببلاش بالعامية المصرية: الميزانية، التحويش، البنوك، القروض، التضخم، والاستثمار للمبتدئين.',head('fd','smart','كورس ببلاش','قضية الفلوس','من «يعني إيه فلوس؟» لحد «أول مليون». امشي بالترتيب، محاضرة في الأسبوع كفاية.',f'<p class="go"><a class="btn" href="{PL}">البلايليست على يوتيوب</a> <a class="btn wh" href="/calc/">الحاسبة</a></p>')+f'<section class="in"><p class="note">الكورس للتعليم، مش نصيحة استثمارية. النسب والأسعار اللي في المحاضرات وقت نشرها (سبتمبر وأكتوبر ٢٠٢٦)، فراجع الرقم الحالي.</p><ol class="les">{it}</ol></section>','course')
page('404','القضية دي مش موجودة | اليوتيوبي','الصفحة مش موجودة.','<section class="in nf"><img src="/img/pose/sad.webp" alt="" width="300" height="300"><h1>القضية دي مش موجودة</h1><p>يمكن اللينك قديم أو ناقص حرف.</p><a class="btn" href="/">ارجع للرئيسية</a></section>')
exec(open(f'{S}/tour.py',encoding='utf-8').read())
open(f'{R}/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{U}/{x}</loc></url>' for x in ['']+[k[0] for k in KINDS]+[f['id'] for f in F]+['tour','course','calc/','brand/'])+'</urlset>')
open(f'{R}/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {U}/sitemap.xml\n')
print(len(chs),'channels',len(vids),'videos',len(lists),'lists')
