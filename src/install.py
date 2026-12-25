import re,glob,os,shutil,json
from PIL import Image
D='/home/claude/design/';W='/home/claude/site/';os.chdir(W)
from sys import path;path.insert(0,D)
# files
keep={'lens','tile-red','tile-cream','tile-dark','tile-plaid'}
for f in glob.glob('elements/*/*'):
    if os.path.basename(f).rsplit('.',1)[0] not in keep:os.remove(f)
for f in glob.glob(D+'kit/*.png'):
    m=Image.open(f)
    if '/frame-' not in f:x0,y0,x1,y1=m.getbbox();m=m.crop((max(0,x0-6),max(0,y0-6),min(m.width,x1+6),min(m.height,y1+6)))
    m.save('elements/png/'+os.path.basename(f))
for f in glob.glob(D+'kit/svg/*.svg'):shutil.copy(f,'elements/svg/')
for f in glob.glob(D+'out/*.png'):
    n=os.path.basename(f);Image.open(f).convert('RGB').save('social/'+n);m=Image.open(f).convert('RGB');m.thumbnail((1280,1100));m.save('social/'+n[:-3]+'webp',quality=88)
os.makedirs('patterns',exist_ok=True)
for f in glob.glob(D+'pat/*.svg')+glob.glob(D+'bgs/*.png'):shutil.copy(f,'patterns/')
for e in('mov','webm'):shutil.copy(f'/home/claude/mascot/out/web/zy-react-pointr.{e}','media/')
s=open('js/reactions.js').read()
if 'pointr' not in s:
    src=open('/home/claude/mascot/reactions.js').read();i=src.index("  if(name=='point'");ln=src[i:src.index('\n',i)];j=s.index("  if(name=='point'");s=s[:j]+ln+s[s.index('\n',j):]
    s=s.replace('point:2.2,talk','point:2.2,pointr:2.2,talk').replace('win point talk','win point pointr talk');open('js/reactions.js','w').write(s)
for f in glob.glob(D+'bgs/*1920x1080.png'):
    m=Image.open(f).convert('RGB').resize((640,360),Image.LANCZOS);m.save('patterns/'+os.path.basename(f)[:-14]+'.webp',quality=86)
# data
J=open('js/site.js').read();q=lambda l:json.dumps(l,ensure_ascii=False)
svg=lambda n:os.path.exists(f'elements/svg/{n}.svg')
def E(g,l):return f"...E({q(g)}, {q([[i,n]+([] if svg(i) else [1]) for i,n in l])})"
ic=[('lens','بحث'),('folder','ملف قضية'),('stamp','ختم'),('steps','خطوات'),('bell','جرس'),('thumb','لايك'),('plane','شير'),('tile','فيديو'),('tag','تاج'),('list','قايمة'),('chat','كومنت'),('save','حفظ'),('cam','كاميرا'),('clock','وقت')]
els=[E('أشياء',[('lens','العدسة')]+[('obj-'+a,b) for a,b in[('folder','ملف القضية'),('envelope','جواب'),('question','سؤال'),('coin','جنيه'),('clock','ساعة'),('bulb','فكرة'),('camera','كاميرا'),('mic','مايك'),('clapper','كلاكيت'),('popcorn','فشار'),('book','كتاب'),('chart','رسم بياني'),('warning','تحذير'),('phone','موبايل'),('headphones','سماعات'),('cap','كاب المحقق'),('bow','بابيون'),('heart','قلب'),('star','نجمة'),('pin','دبوس'),('lock','قفل'),('flag','علم')]]+[('tile-red','كارت فيديو أحمر'),('tile-cream','كارت فيديو كريمي'),('tile-dark','كارت فيديو غامق'),('tile-plaid','كارت فيديو كاروهات')]),
E('علامات',[('mark-circle','دايرة'),('mark-underline','خط تحت الكلمة'),('mark-arrow-curve','سهم ملفوف'),('mark-arrow-left','سهم دهبي'),('mark-check','صح'),('mark-cross','غلط'),('mark-burst','فرقعة'),('mark-highlight','هايلايتر'),('mark-string','خيط الأدلة')]),
E('براويز',[('frame-screenshot','سكرين شوت بلزق'),('frame-video','فيديو بالعرض'),('frame-short','فيديو بالطول'),('frame-phone','موبايل'),('frame-camera-circle','وشّك في دايرة'),('frame-polaroid','صورة فورية')]),
E('كروت',[('label-name','اسمك'),('label-name-blank','اسم فاضي'),('label-source','المصدر'),('label-case','ملف القضية'),('label-stat','كارت رقم'),('label-quote','كارت اقتباس'),('label-versus','ضد'),('label-warning','تنبيه الفلوس'),('bubble-question','فقاعة سؤال'),('bubble-found','فقاعة رد'),('bubble-blank','فقاعة فاضية'),('bubble-blank-red','فقاعة حمرا فاضية'),('sticker-subscribe','اشترك')]),
E('أختام',[('stamp-'+a,b) for a,b in[('must','لازم تتفرج'),('checked','تم الفحص'),('gem','جوهرة مخفية'),('free','لو فاضي'),('experts','للمتخصصين'),('skip','وفّر وقتك'),('shock','مش معقول!'),('closed','القضية اتقفلت')]]),
E('تاجات',[('tag-'+a,b) for a,b in[('first','المركز الأول'),('science','علوم'),('history','تاريخ'),('movies','أفلام'),('tech','تكنولوجيا'),('money','فلوس'),('learn','تعليم'),('fun','ضحك'),('blank','تاج فاضي')]]),
E('أرقام',[(f'num-ar-{i}','٠١٢٣٤٥'[i]) for i in range(1,6)]+[(f'num-en-{i}',str(i)) for i in range(1,6)]),
E('أيقونات',[x for a,b in ic for x in((f'icon-{a}',b),(f'button-{a}',b+'، زرار'))])]
have={os.path.basename(f)[:-4] for f in glob.glob('elements/png/*.png')};used=set(re.findall(r'"((?:[a-z]+-)?[a-z0-9-]+)", "',' '.join(els)));print('unlisted',have-used,'missing',{u for u in used if u not in have})
J=re.sub(r'const ELS = \[.*\];\n',lambda m:'const ELS = ['+', '.join(els)+'];\n',J,count=1)
soc=[('يوتيوب','Main-2560x1440','البانر الثابت'),('يوتيوب','End-screen-1920x1080','شاشة النهاية'),('يوتيوب','Community-post-1080x1080','تصويت الكوميونتي'),('يوتيوب','Course-cover-1920x1080','غلاف الكورس'),
('ثامبنيل','Thumbnail-list-1280x720','قايمة ترشيحات'),('ثامبنيل','Thumbnail-number-1280x720','رقم غريب'),('ثامبنيل','Thumbnail-verdict-1280x720','حكم'),('ثامبنيل','Thumbnail-money-1280x720','فلوس'),('ثامبنيل','Thumbnail-versus-1280x720','رأي ضد رأي'),('ثامبنيل','Thumbnail-oncamera-1280x720','بوشّك'),
('ريلز وشورتس','Short-cover-1080x1920','غلاف: ترشيحات'),('ريلز وشورتس','Short-cover-money-1080x1920','غلاف: فلوس'),('ريلز وشورتس','Short-cover-story-1080x1920','غلاف: حكايات'),
('إنستجرام','Carousel-cover-1080x1350','كاروسيل ١: الغلاف'),('إنستجرام','Carousel-one-1080x1350','كاروسيل ٢: قناة واحدة'),('إنستجرام','Carousel-steps-1080x1350','كاروسيل ٣: القايمة'),('إنستجرام','Carousel-cta-1080x1350','كاروسيل ٤: الختام'),('إنستجرام','Quote-post-1080x1350','بوست جملة'),
('ستوري','Story-newvideo-1080x1920','فيديو جديد'),('ستوري','Story-question-1080x1920','سؤال')]+[('هايلايت',f'HL-{a}-1080x1920',b) for a,b in[('start','ابدأ هنا'),('cases','القضايا'),('course','الكورس'),('questions','الأسئلة'),('collab','التعاون')]]+[('فيسبوك ولينكدإن','FB-cover-1640x624','غلاف فيسبوك'),('فيسبوك ولينكدإن','LinkedIn-banner-1584x396','بانر لينكدإن'),('كل المنصات','Avatar-800x800','الصورة الشخصية')]
J=re.sub(r'const SOC = \[.*\];\n',lambda m:'const SOC = '+q(soc)+';\n',J,count=1)
P=[('clues','أدلة المحقق',[('cream','كريمي'),('kraft','كرافت'),('red','أحمر'),('ink','غامق'),('gold','دهبي')]),('tartan','كاروهات الكاب',[('cap','بني'),('red','أحمر'),('cream','كريمي'),('ink','غامق')]),('wall','حيطة الفيديوهات',[('cream','كريمي'),('kraft','كرافت')]),('print','بصمة',[('cream','كريمي'),('red','أحمر'),('ink','غامق'),('gold','دهبي')]),('rays','أشعة',[('cream','كريمي'),('red','أحمر'),('gold','دهبي')]),('pause','عيون الماسكوت',[('red','أحمر'),('cream','كريمي'),('kraft','كرافت')]),('z','بُق الماسكوت',[('red','أحمر'),('cream','كريمي'),('ink','غامق')]),('steps','خطوات',[('cream','كريمي'),('ink','غامق')])]
if 'const PATS' not in J:
    J=J.replace('const ACC =','const PATS = '+q([[g,f'{a}-{b}',f'{g} {n}'] for a,g,l in P for b,n in l])+';\nconst ACC =',1)
    J=J.replace("['elements', 'العناصر', 'shape'],","['elements', 'العناصر', 'shape'], ['patterns', 'الباترنز', 'pat'],",1)
    J=J.replace("['point', 'بص هنا', 'جنب سكرين شوت أو كارت دليل.'],","['point', 'بص شمال', 'السكرين شوت أو كارت الدليل على شماله.'], ['pointr', 'بص يمين', 'نفس الحركة للناحية التانية.'],",1)
    J=J.replace('١٣ حركة','١٤ حركة').replace("'١٦ مقاس جاهز'","`${ar(SOC.length)} تصميم جاهز`").replace("'القالب والقواعد'","'٦ قوالب والقواعد'")
    J=J.replace(" ['camera', 'التصوير بالوش', '٣"," ['patterns', 'الباترنز', `${ar(PATS.length)} خلفية`, 'O', '<img src=\"patterns/wall-kraft.svg\" alt=\"\" style=\"position:absolute;inset:0;width:100%;height:100%;object-fit:cover\">'],\n ['camera', 'التصوير بالوش', '٣",1)
    J=J.replace('src="elements/png/bubble-question.png" alt="" style="width:84%"','src="elements/png/obj-question.png" alt="" style="width:52%"')
    J=J.replace("gallery('sotabs',","""gallery('pttabs', 'pats', PATS, p => p[0], ([g, f, n]) => `<div class="card el"><div class="pv full"><img src="patterns/${f}.svg" alt="" loading="lazy"></div><div class="bd"><h3>${n}</h3><div class="dl">${dl(`patterns/${f}-1920x1080.png`, 'عرض')}${dl(`patterns/${f}-1080x1920.png`, 'طول')}${dl(`patterns/${f}.svg`, 'SVG')}</div></div></div>`);
$('thumbs6').innerHTML = SOC.filter(s => s[0] == 'ثامبنيل').map(([, f, n], i) => `<figure><img class="shot" src="social/${f}.webp" alt="" loading="lazy" style="width:100%"><h3 style="margin-top:14px;font-size:21px">${n}</h3><p style="color:var(--mut)">${['لما الفيديو فيه كذا قناة. حاجة واحدة من الموضوع جنب الماسكوت.', 'لما الرقم هو اللي هيخليهم يدوسوا.', 'لما بنفحص حاجة واحدة ونحكم عليها.', 'الأصفر كله لقضايا الفلوس بس، عشان تتعرف من بعيد.', 'لما الناس مختلفة على حاجة.', 'مكان وشّك شمال، والكلام على كارت كريمي.'][i]}</p><div class="dl">${dl(`social/${f}.png`, 'PNG')}</div></figure>`).join('');
gallery('sotabs',""",1)
    a=J.index('const ZIPS = ');b=J.index("['المؤثرات والألوان'",a)
    J=J[:a]+"""const ZIPS = [['العناصر كلها', 'أشياء وعلامات وبراويز وكروت وأختام وأيقونات، ومعاهم اللوجو.', 'Z-Youtubian-Elements.zip', [...ELS.flatMap(e => [`elements/png/${e.id}.png`, ...(e.svg ? [`elements/svg/${e.id}.svg`] : [])]), 'assets/Z-Youtubian-logo.png']], ['الباترنز', 'كل خلفية بالعرض وبالطول، وملف SVG.', 'Z-Youtubian-Patterns.zip', PATS.flatMap(p => [`patterns/${p[1]}-1920x1080.png`, `patterns/${p[1]}-1080x1920.png`, `patterns/${p[1]}.svg`])], ['السوشيال ميديا', 'كل المقاسات، والصورة، والعلامة المائية.', 'Z-Youtubian-Social-Kit.zip', [...SOC.map(s => `social/${s[1]}.png`), 'social/Watermark-150x150.png', 'assets/profile-gold.png', 'assets/profile-cream.png']], """+J[b:]
open('js/site.js','w').write(J)
H=open('index.html').read()
if 'data-page="patterns"' not in H:
    H=H.replace('<symbol id="i-menu"','<symbol id="i-pat" viewBox="0 0 24 24"><rect x="3.5" y="3.5" width="17" height="17" rx="3"/><path d="M3.500 9.200h17M3.500 14.800h17M9.200 3.500v17M14.800 3.500v17"/></symbol><symbol id="i-menu"',1)
    H=H.replace('ستيكرز، أختام، أيقونات، وكاروهات. لون سادة','ستيكرز، علامات، براويز، كروت، أختام، وأيقونات. لون سادة',1)
    H=H.replace('<div class="sec"><div class="tabs" id="eltabs">','<div class="sec"><p>البراويز فاضية من النص بجد: حط الفيديو أو السكرين شوت في الطبقة اللي تحتها.</p><div class="tabs" id="eltabs">',1)
    H=H.replace('<section data-page="thumbs"','''<section data-page="patterns" hidden>
 <div class="head P"><h1>الباترنز</h1><p>خلفيات من عالم المحقق: أدلة، كاروهات الكاب، بصمات، وحيطة الفيديوهات.</p><span class="en">Patterns</span></div>
 <div class="sec"><div class="tabs" id="pttabs"></div><div class="grid" style="--m:220px" id="pats"></div></div>
 <div class="sec"><h2>نختار إزاي؟</h2><ul class="rules"><li>تحت كلام كتير: الكريمي أو الكرافت الهادي.</li><li>أحمر سادة أو بني غامق: الماسكوت لازم يبقى جوه دايرة أو كارت فاتح.</li><li>الدهبي لقضايا الفلوس، ومعاه مفيش دهبي تاني في الفريم.</li><li>حيطة الفيديوهات للانترو والبانر، مش تحت كلام.</li><li>باترن واحد في الفريم.</li></ul></div>
</section>

<section data-page="thumbs"''',1)
    a=H.index('<div class="sec"><div class="two"><div class="thumb">');b=H.index('<div class="sec"><h2>غلاف الريل',a)
    H=H[:a]+'''<div class="sec"><h2>٦ قوالب، واحد لكل نوع فيديو</h2><div class="grid" style="--m:300px" id="thumbs6"></div></div>
 <div class="sec"><h2>القواعد</h2><ul class="rules"><li>من كلمتين لأربعة، على سطرين بالكتير. الكلمة المهمة حمرا وأكبر.</li><li>الكلام يمين، والماسكوت أو وشّك شمال.</li><li>من غير حدود سودا حوالين الحروف. على الأحمر بس بنحط ضل ناشف تحتها.</li><li>الماسكوت بريأكشن مناسب للموضوع، مش الوش العادي.</li><li>الركن اللي تحت يمين فاضي لمدة الفيديو.</li></ul></div>
 '''+H[b:]
    a=H.index('<img class="shot" src="social/Short-cover-1080x1920.webp"');b=H.index('>',a)+1
    H=H[:a]+'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px">'+''.join(f'<img class="shot" src="social/Short-cover{x}-1080x1920.webp" alt="" loading="lazy" style="width:100%">' for x in('','-money','-story'))+'</div>'+H[b:]
open('index.html','w').write(H)
c=open('css/site.css').read()
if '.pv.full' not in c:open('css/site.css','a').write('\n.el .pv.full{padding:0;aspect-ratio:16/10;overflow:hidden}.el .pv.full img{width:100%;height:100%;object-fit:cover}\n')
