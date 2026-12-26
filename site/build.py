#!/usr/bin/env python3
"""بيبني صفحات الموقع من picks.json وcourse.json. شغّله بعد أي تعديل: python3 site/build.py"""
import json,html,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));S=os.path.join(R,'site')
D=json.load(open(f'{S}/picks.json',encoding='utf-8'));C=json.load(open(f'{S}/course.json',encoding='utf-8'))
e=lambda s:html.escape(str(s),quote=True);U='https://z-youtubian.samueledward.com'
ar=lambda n:str(n).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
CH='https://www.youtube.com/@z-youtubian';FORM='https://forms.gle/tjXNGU5RRNHiiT1t6';PL='https://youtube.com/playlist?list=PLYJnO7zbMfTI'
SH=D['shelves'];allp=[(s,g,p) for s in SH for g in s['groups'] for p in g['picks']]
def dur(m):
    if m>=60:
        h,r=divmod(m,60);t={1:'ساعة',2:'ساعتين'}.get(h,ar(h)+' ساعات')
        return t+(f' و{ar(r)} د' if r else '')
    return f'{ar(m)} دقايق' if 3<=m<=10 else f'{ar(m)} دقيقة'
def page(path,title,desc,body,cls='',cur=''):
    nav=''.join(f'<a href="/{s["id"]}"{" aria-current=page" if cur==s["id"] else ""}>{s["name"]}</a>' for s in SH)+f'<a href="/course"{" aria-current=page" if cur=="course" else ""}>الكورس</a><a href="/calc/">الحاسبة</a>'
    url=U+('/' if path=='index' else '/'+path)
    out=f'''<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title>
<meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{U}/img/share.png"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#FFF6EC"><link rel="icon" href="/brand/assets/favicon.png"><link rel="stylesheet" href="/site/site.css"></head><body class="{cls}">
<a class="skip" href="#main">روح للمحتوى</a>
<header class="top"><a class="logo" href="/"><img src="/brand/assets/favicon.png" alt="" width="44" height="44"><span>اليوتيوبي<small dir="ltr">Z-Youtubian</small></span></a><nav aria-label="الأقسام">{nav}</nav><a class="btn sm" href="{CH}?sub_confirmation=1">اشترك</a></header>
<main id="main">{body}</main>
<footer><div class="in"><img src="/img/pose/love.webp" alt="" width="120" height="120" loading="lazy"><div><p class="big">يوتيوبي مش يوتيوبر</p><p>كل الفيديوهات والقنوات ملك أصحابها، وإحنا بندلّك عليها بس. اللينكات بتوديك ليوتيوب على طول.</p><p class="lk"><a href="{CH}">يوتيوب</a><a href="https://www.instagram.com/z_youtubian">إنستجرام</a><a href="https://www.tiktok.com/@z_youtubian">تيك توك</a><a href="https://www.facebook.com/zyoutubian">فيسبوك</a><a href="{FORM}">رشّحلي قناة</a><a href="/brand/">هوية القناة</a></p></div></div></footer>
<script src="/site/site.js"></script></body></html>
'''
    open(f'{R}/{path}.html','w',encoding='utf-8').write(out)
def card(s,g,p,h='h3'):
    w=f'https://www.youtube.com/watch?v={p["v"]}';ch=p.get('url') or (f'https://www.youtube.com/@{p["at"]}' if p.get('at') else '');reel=p.get('reel',g.get('reel') or s.get('reel'))
    txt=' '.join([p['ch'],p.get('at',''),p['for'],p['why'],p['vt'],s['name'],s['title'],g['name'],p.get('type','قناة')])
    tag='عربي' if p['lang']=='ar' else 'إنجليزي'
    chl=f'<a href="{e(ch)}">{"البلايليست كاملة" if p.get("url") else "القناة"}</a>' if ch else ''
    return f'''<article class="pick" data-l="{p['lang']}" data-m="{p['min']}" data-t="{e(txt)}"><a class="th" href="{w}" aria-label="اتفرج: {e(p['vt'])}"><img src="https://i.ytimg.com/vi/{p['v']}/{p.get('thumb','maxresdefault')}.jpg" alt="" width="1280" height="720" loading="lazy"><span class="du">{dur(p['min'])}</span></a><div class="bd"><p class="tg"><span>{p.get('type','قناة')}</span><span>{tag}</span>{'<span class="gem">جوهرة مخفية</span>' if p.get('gem') else ''}{f'<span class="st">{p["stamp"]}</span>' if p.get('stamp') else ''}</p><{h}><bdi>{e(p['ch'])}</bdi></{h}><p class="fo"><b>يناسبك لو:</b> {e(p['for'])}</p><p>{e(p['why'])}</p><p class="go"><a class="btn sm" href="{w}">ابدأ بالفيديو ده</a>{chl}{f'<a href="https://www.youtube.com/shorts/{reel}">الريل</a>' if reel else ''}</p><p class="vt"><bdi>{e(p['vt'])}</bdi></p></div></article>'''
wall=lambda:'<div class="wall" aria-hidden="true">'+''.join(f'<i class="t{k}"></i>' for k in 'wprdwpdrwprdpwrd')+'</div>'
FI='<div class="fi" role="group" aria-label="فلتر"><button data-f="all" aria-pressed="true">الكل</button><button data-f="ar" aria-pressed="false">بالعربي</button><button data-f="en" aria-pressed="false">بالإنجليزي</button><button data-f="short" aria-pressed="false">أقل من ربع ساعة</button></div>'
# ---- home
n=len(allp)
shelves=''.join(f'''<a class="shelf c{i}" href="/{s['id']}"><img class="ob" src="/brand/elements/svg/obj-{s['icon']}.svg" alt=""><h3>{e(s['name'])}</h3><p>{e(s['line'])}</p><b>{ar(sum(len(g['picks']) for g in s['groups']))} ترشيح{'ات' if sum(len(g['picks']) for g in s['groups'])<=10 else ''}</b></a>''' for i,s in enumerate(SH))
grid=''.join(card(*x) for x in allp)
page('index','اليوتيوبي | أحسن حاجة في يوتيوب، في كل مجال','قنوات وفيديوهات وبلايليستات تستاهل وقتك، متقسمة على رفوف: أفلام، فلوس، مذاكرة، علوم وتاريخ. وكل ترشيح معاه ليه، وتبدأ منين.',f'''
<section class="hero">{wall()}<div class="in"><div class="hm"><div id="mas"><img src="/img/pose/search.webp" alt="ماسكوت اليوتيوبي ماسك عدسة" width="420" height="420"></div></div><div class="ht"><h1>عايز تتفرج على إيه؟</h1><p>أحسن ما في يوتيوب، في كل مجال. إنت اتفرج، والتدوير عليّا.</p><form id="sf" role="search"><label class="vh" for="q">دوّر في الترشيحات</label><input id="q" type="search" placeholder="أفلام، مرتبي، مذاكرة…" autocomplete="off"><button class="btn">دوّر</button></form><button class="rnd" id="rnd">مش عارف؟ اختارلي إنت</button></div></div></section>
<section class="in" id="res" hidden><div class="sh"><h2 id="rh" aria-live="polite"></h2><button class="rnd" id="clr">ارجع للرفوف</button></div><div class="grid">{grid}</div><p id="no" class="em" hidden>ملقتش حاجة بالكلمة دي لسه. <a href="{FORM}">اطلبها مني</a> وأنا أدوّرلك.</p></section>
<div id="hm2"><section class="in"><h2>اختار رف</h2><div class="shelves">{shelves}</div></section>
<section class="band"><div class="in two"><div><h2>كورس الفلوس، ببلاش</h2><p>محاضرات بالترتيب من «يعني إيه فلوس؟» لحد «أول مليون»، بالعامية ومن الصفر.</p><p class="go"><a class="btn" href="/course">افتح الكورس</a></p></div><a class="cv" href="/course"><img src="/img/course/01.webp" alt="المحاضرة ١: الفلوس أصلًا إيه؟" width="800" height="450" loading="lazy"><img src="/img/course/06.webp" alt="المحاضرة ٦: القسط حابسك؟" width="800" height="450" loading="lazy"></a></div></section>
<section class="in two tool"><div class="ca"><img src="/img/calc.webp" alt="شاشة الحاسبة" width="780" height="900" loading="lazy"></div><div><h2>فلوسك هتبقى كام بعد سنين؟</h2><p>حط مبلغ البداية والقسط الشهري، والحاسبة تقولك الرصيد، وقيمته بفلوس النهارده بعد التضخم.</p><p class="go"><a class="btn" href="/calc/">افتح الحاسبة</a></p></div></section>
<section class="ask"><div class="in"><h2>مش لاقي اللي بتدوّر عليه؟</h2><p>قولي عايز تتعلم أو تتفرج على إيه، وأنا أفتحلك قضية.</p><a class="btn" href="{FORM}">رشّحلي قناة</a></div></section></div>''','home')
# ---- shelves
for s in SH:
    k=sum(len(g['picks']) for g in s['groups'])
    b=f'''<section class="hd c{SH.index(s)}"><div class="in"><img src="/img/pose/{s['pose']}.webp" alt="" width="260" height="260"><div><p class="pill">تتفرج على إيه…</p><h1>{e(s['title'])}</h1><p>{e(s['line'])}</p></div></div></section><section class="in">{f'<p class="note">{e(s["note"])}</p>' if s.get('note') else ''}{FI}'''
    for g in s['groups']:b+=f'<div class="gr">{f"<h2>{e(g["name"])}</h2>" if g['name'] else ''}<div class="grid">{"".join(card(s,g,p,"h3" if g["name"] else "h2") for p in g["picks"])}</div></div>'
    b+=f'<p class="em" id="no" hidden>مفيش حاجة بالفلتر ده في الرف لسه.</p><p class="ck">آخر مراجعة للينكات: {D["checked"]}. لقيت لينك واقع أو عندك ترشيح أحسن؟ <a href="{FORM}">قولي</a>.</p></section>'
    page(s['id'],f'{s["title"]}: {ar(k)} ترشيح | اليوتيوبي',f'{s["line"]} قنوات وفيديوهات متفحصة، ومع كل واحدة تناسب مين وتبدأ منين.',b,'',s['id'])
# ---- course
it=''.join(f'''<li><a href="https://www.youtube.com/watch?v={v['v']}"><img src="/img/course/{v['img']}.webp" alt="" width="800" height="450" loading="lazy"><div><h2>{e(v['t'])}</h2><p>{e(v['d'])}</p><span>{dur(v['min'])}</span></div></a></li>''' for v in C)
page('course','قضية الفلوس: كورس محو الأمية المالية ببلاش | اليوتيوبي','كورس كامل ببلاش بالعامية المصرية: الميزانية، التحويش، البنوك، القروض، التضخم، والاستثمار للمبتدئين.',f'''<section class="hd c1"><div class="in"><img src="/img/pose/smart.webp" alt="" width="260" height="260"><div><p class="pill">كورس ببلاش</p><h1>قضية الفلوس</h1><p>من «يعني إيه فلوس؟» لحد «أول مليون». امشي بالترتيب، محاضرة في الأسبوع كفاية.</p><p class="go"><a class="btn" href="{PL}">البلايليست على يوتيوب</a> <a class="btn wh" href="/calc/">الحاسبة</a></p></div></div></section><section class="in"><p class="note">الكورس للتعليم، مش نصيحة استثمارية. النسب والأسعار اللي في المحاضرات وقت نشرها (سبتمبر وأكتوبر ٢٠٢٦)، فراجع الرقم الحالي.</p><ol class="les">{it}</ol></section>''','','course')
page('404','القضية دي مش موجودة | اليوتيوبي','الصفحة مش موجودة.','<section class="in nf"><img src="/img/pose/sad.webp" alt="" width="300" height="300"><h1>القضية دي مش موجودة</h1><p>يمكن اللينك قديم أو ناقص حرف.</p><a class="btn" href="/">ارجع للرفوف</a></section>')
open(f'{R}/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{U}/{x}</loc></url>' for x in ['']+[s['id'] for s in SH]+['course','calc/','brand/'])+'</urlset>')
open(f'{R}/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {U}/sitemap.xml\n')
print(n,'picks')
