// Z-Youtubian brand site: pages, live mascot stages, downloads
{
const $ = i => document.getElementById(i), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const still = matchMedia('(prefers-reduced-motion:reduce)').matches;
const ar = n => EN ? String(n) : String(n).replace(/\d/g, d => '٠١٢٣٤٥٦٧٨٩'[d]).replace('.', '٫');

// ---------- data ----------
const PAGES = tr([['home', 'الرئيسية', 'home'], '', ['strategy', 'القضية', 'lens'], ['voice', 'الصوت', 'chat'], 'الماسكوت', ['mascot', 'الماسكوت', 'face'], ['reactions', 'الريأكشنز', 'spark'], 'الشكل', ['colors', 'الألوان', 'pal'], ['type', 'الخطوط', 'type'], ['elements', 'العناصر', 'shape'], ['patterns', 'الباترنز', 'pat'], 'الفيديو', ['overlays', 'تذكيرات الفيديو', 'bell'], ['motion', 'الحركة', 'move'], ['camera', 'التصوير بالوش', 'cam'], ['thumbs', 'الثامبنيل', 'img'], 'النشر', ['channel', 'القناة', 'lay'], ['social', 'السوشيال ميديا', 'share'], ['downloads', 'التحميلات', 'dl']]);
const REACTS = tr([['wow', 'واو', 'بعد أغرب معلومة في الريل.'], ['think', 'بفكّر', 'قبل السؤال، أو مع «طب أعمل إيه؟».'], ['smart', 'اختيار ذكي', 'مع الخطوة الصح.'], ['search', 'بيدوّر', 'أول القضية، وإحنا داخلين على الأدلة.'], ['stamp', 'تم الفحص', 'مع الحكم في الآخر.'], ['laugh', 'بيضحك', 'بعد نكتة أو موقف غريب.'], ['love', 'حبّيتها', 'مع القناة أو الفيديو المفضل.'], ['win', 'اتحلّت', 'لما القضية تتقفل، أو مع رقم كبير وصلناله.'], ['doubt', 'مش مصدّق', 'مع معلومة محتاجة دليل.'], ['sad', 'يا خسارة', 'قناة وقفت، أو حد خسر فلوسه.'], ['bored', 'ممل', 'لما نتكلم عن فيديو طويل من غير لازمة.'], ['point', 'بص شمال', 'السكرين شوت أو كارت الدليل على شماله.'], ['pointr', 'بص يمين', 'نفس الحركة للناحية التانية.'], ['talk', 'بيتكلم', 'لوب للفويس أوفر. يتكرر من غير ما يبان.']]);
const CTAS = tr([['sub', 'اشترك', 'يوتيوب. بعد أول ترشيح يعجب الناس، أو في آخر السلسلة.'], ['like', 'لايك', 'بعد أقوى معلومة على طول.'], ['share', 'شير', 'لما الفايدة تبقى لحد معيّن: طالب، أو حد بيدوّر على شغل.'], ['follow', 'متابعة', 'إنستجرام وتيك توك، بنفس الهاندل.'], ['comment', 'كومنت', 'في الختام، عشان نطلع منه الفيديو الجاي.'], ['save', 'حفظ', 'مع الخطوات والقوايم اللي هيرجعولها.']]);
const LINES = ['يوتيوبي مش يوتيوبر', 'بدوّرلك على أحسن حاجة في يوتيوب', 'إنت اتفرج.. والتدوير عليّا', 'خليك معايا دقيقة وأنا أقولك إزاي', 'قضية النهارده', 'طب أعمل إيه؟', 'ابعته لصاحبك اللي محتاجه', 'عايز ترشيحات في إيه؟'];
const COLORS = tr([['أحمر Z', 'وش الماسكوت، الزراير، البراويز', '#E30E0E', '#fff'], ['كريمي', 'الخلفية الأساسية', '#FFF6EC'], ['دهبي الدليل', 'حاجة واحدة بس في الفريم', '#F5B731'], ['بني الحبر', 'الكلام وكل الحدود', '#2E0E07', '#FFF6EC'], ['بني الكاب', 'الكاروهات والتاجات', '#B67D52'], ['كاكاو', 'خطوط الكاروهات', '#5A3829', '#FFF6EC'], ['كرافت', 'ورق ملف القضية', '#E7C9A6'], ['كاروهات فاتح', 'الكروت الهادية', '#F1DCC4'], ['أحمر غامق', 'الجنب اللي في الضل', '#A30A0F', '#fff'], ['أحمر للكلام', 'كلمة حمرا على كريمي', '#C20A0F', '#fff']]);
const E = (g, l) => l.map(([id, n, png]) => ({ g, id, n, svg: !png }));
const ELS = tr([...E("أشياء", [["lens", "العدسة"], ["obj-folder", "ملف القضية"], ["obj-envelope", "جواب"], ["obj-question", "سؤال"], ["obj-coin", "جنيه"], ["obj-clock", "ساعة"], ["obj-bulb", "فكرة"], ["obj-camera", "كاميرا"], ["obj-mic", "مايك"], ["obj-clapper", "كلاكيت"], ["obj-popcorn", "فشار"], ["obj-book", "كتاب"], ["obj-chart", "رسم بياني"], ["obj-warning", "تحذير"], ["obj-phone", "موبايل"], ["obj-headphones", "سماعات"], ["obj-cap", "كاب المحقق"], ["obj-bow", "بابيون"], ["obj-heart", "قلب"], ["obj-star", "نجمة"], ["obj-pin", "دبوس"], ["obj-lock", "قفل"], ["obj-flag", "علم"], ["tile-red", "كارت فيديو أحمر"], ["tile-cream", "كارت فيديو كريمي"], ["tile-dark", "كارت فيديو غامق"], ["tile-plaid", "كارت فيديو كاروهات"]]), ...E("علامات", [["mark-circle", "دايرة"], ["mark-underline", "خط تحت الكلمة"], ["mark-arrow-curve", "سهم ملفوف"], ["mark-arrow-left", "سهم دهبي"], ["mark-check", "صح"], ["mark-cross", "غلط"], ["mark-burst", "فرقعة"], ["mark-highlight", "هايلايتر"], ["mark-string", "خيط الأدلة"]]), ...E("براويز", [["frame-screenshot", "سكرين شوت بلزق", 1], ["frame-video", "فيديو بالعرض", 1], ["frame-short", "فيديو بالطول", 1], ["frame-phone", "موبايل", 1], ["frame-camera-circle", "وشّك في دايرة", 1], ["frame-polaroid", "صورة فورية", 1]]), ...E("كروت", [["label-name", "اسمك", 1], ["label-name-blank", "اسم فاضي", 1], ["label-source", "المصدر", 1], ["label-case", "ملف القضية", 1], ["label-stat", "كارت رقم", 1], ["label-quote", "كارت اقتباس", 1], ["label-versus", "ضد", 1], ["label-warning", "تنبيه الفلوس", 1], ["bubble-question", "فقاعة سؤال", 1], ["bubble-found", "فقاعة رد", 1], ["bubble-blank", "فقاعة فاضية", 1], ["bubble-blank-red", "فقاعة حمرا فاضية", 1], ["sticker-subscribe", "اشترك", 1]]), ...E("أختام", [["stamp-must", "لازم تتفرج", 1], ["stamp-checked", "تم الفحص", 1], ["stamp-gem", "جوهرة مخفية", 1], ["stamp-free", "لو فاضي", 1], ["stamp-experts", "للمتخصصين", 1], ["stamp-skip", "وفّر وقتك", 1], ["stamp-shock", "مش معقول!", 1], ["stamp-closed", "القضية اتقفلت", 1]]), ...E("تاجات", [["tag-first", "المركز الأول", 1], ["tag-science", "علوم", 1], ["tag-history", "تاريخ", 1], ["tag-movies", "أفلام", 1], ["tag-tech", "تكنولوجيا", 1], ["tag-money", "فلوس", 1], ["tag-learn", "تعليم", 1], ["tag-fun", "ضحك", 1], ["tag-blank", "تاج فاضي", 1]]), ...E("أرقام", [["num-ar-1", "١", 1], ["num-ar-2", "٢", 1], ["num-ar-3", "٣", 1], ["num-ar-4", "٤", 1], ["num-ar-5", "٥", 1], ["num-en-1", "1", 1], ["num-en-2", "2", 1], ["num-en-3", "3", 1], ["num-en-4", "4", 1], ["num-en-5", "5", 1]]), ...E("أيقونات", [["icon-lens", "بحث"], ["button-lens", "بحث، زرار"], ["icon-folder", "ملف قضية"], ["button-folder", "ملف قضية، زرار"], ["icon-stamp", "ختم"], ["button-stamp", "ختم، زرار"], ["icon-steps", "خطوات"], ["button-steps", "خطوات، زرار"], ["icon-bell", "جرس"], ["button-bell", "جرس، زرار"], ["icon-thumb", "لايك"], ["button-thumb", "لايك، زرار"], ["icon-plane", "شير"], ["button-plane", "شير، زرار"], ["icon-tile", "فيديو"], ["button-tile", "فيديو، زرار"], ["icon-tag", "تاج"], ["button-tag", "تاج، زرار"], ["icon-list", "قايمة"], ["button-list", "قايمة، زرار"], ["icon-chat", "كومنت"], ["button-chat", "كومنت، زرار"], ["icon-save", "حفظ"], ["button-save", "حفظ، زرار"], ["icon-cam", "كاميرا"], ["button-cam", "كاميرا، زرار"], ["icon-clock", "وقت"], ["button-clock", "وقت، زرار"]])]);
const SOC = tr([["يوتيوب", "Main-2560x1440", "البانر الثابت"], ["يوتيوب", "End-screen-1920x1080", "شاشة النهاية"], ["يوتيوب", "Community-post-1080x1080", "تصويت الكوميونتي"], ["يوتيوب", "Course-cover-1920x1080", "غلاف الكورس"], ["ثامبنيل", "Thumbnail-list-1280x720", "قايمة ترشيحات"], ["ثامبنيل", "Thumbnail-number-1280x720", "رقم غريب"], ["ثامبنيل", "Thumbnail-verdict-1280x720", "حكم"], ["ثامبنيل", "Thumbnail-money-1280x720", "فلوس"], ["ثامبنيل", "Thumbnail-versus-1280x720", "رأي ضد رأي"], ["ثامبنيل", "Thumbnail-oncamera-1280x720", "بوشّك"], ["ريلز وشورتس", "Short-cover-1080x1920", "غلاف: ترشيحات"], ["ريلز وشورتس", "Short-cover-money-1080x1920", "غلاف: فلوس"], ["ريلز وشورتس", "Short-cover-story-1080x1920", "غلاف: حكايات"], ["إنستجرام", "Carousel-cover-1080x1350", "كاروسيل ١: الغلاف"], ["إنستجرام", "Carousel-one-1080x1350", "كاروسيل ٢: قناة واحدة"], ["إنستجرام", "Carousel-steps-1080x1350", "كاروسيل ٣: القايمة"], ["إنستجرام", "Carousel-cta-1080x1350", "كاروسيل ٤: الختام"], ["إنستجرام", "Quote-post-1080x1350", "بوست جملة"], ["ستوري", "Story-newvideo-1080x1920", "فيديو جديد"], ["ستوري", "Story-question-1080x1920", "سؤال"], ["هايلايت", "HL-start-1080x1920", "ابدأ هنا"], ["هايلايت", "HL-cases-1080x1920", "القضايا"], ["هايلايت", "HL-course-1080x1920", "الكورس"], ["هايلايت", "HL-questions-1080x1920", "الأسئلة"], ["هايلايت", "HL-collab-1080x1920", "التعاون"], ["فيسبوك", "FB-cover-1640x624", "غلاف فيسبوك"], ["لينكدإن", "LinkedIn-banner-1584x396", "بانر لينكدإن"], ["كل المنصات", "Avatar-800x800", "الصورة الشخصية"]]);
const PATS = tr([["أدلة المحقق", "clues-cream", "أدلة المحقق كريمي"], ["أدلة المحقق", "clues-kraft", "أدلة المحقق كرافت"], ["أدلة المحقق", "clues-red", "أدلة المحقق أحمر"], ["أدلة المحقق", "clues-ink", "أدلة المحقق غامق"], ["أدلة المحقق", "clues-gold", "أدلة المحقق دهبي"], ["كاروهات الكاب", "tartan-cap", "كاروهات الكاب بني"], ["كاروهات الكاب", "tartan-red", "كاروهات الكاب أحمر"], ["كاروهات الكاب", "tartan-cream", "كاروهات الكاب كريمي"], ["كاروهات الكاب", "tartan-ink", "كاروهات الكاب غامق"], ["حيطة الفيديوهات", "wall-cream", "حيطة الفيديوهات كريمي"], ["حيطة الفيديوهات", "wall-kraft", "حيطة الفيديوهات كرافت"], ["بصمة", "print-cream", "بصمة كريمي"], ["بصمة", "print-red", "بصمة أحمر"], ["بصمة", "print-ink", "بصمة غامق"], ["بصمة", "print-gold", "بصمة دهبي"], ["أشعة", "rays-cream", "أشعة كريمي"], ["أشعة", "rays-red", "أشعة أحمر"], ["أشعة", "rays-gold", "أشعة دهبي"], ["عيون الماسكوت", "pause-red", "عيون الماسكوت أحمر"], ["عيون الماسكوت", "pause-cream", "عيون الماسكوت كريمي"], ["عيون الماسكوت", "pause-kraft", "عيون الماسكوت كرافت"], ["بُق الماسكوت", "z-red", "بُق الماسكوت أحمر"], ["بُق الماسكوت", "z-cream", "بُق الماسكوت كريمي"], ["بُق الماسكوت", "z-ink", "بُق الماسكوت غامق"], ["خطوات", "steps-cream", "خطوات كريمي"], ["خطوات", "steps-ink", "خطوات غامق"]]);
const ACC = tr([['youtube', 'يوتيوب', '@z-youtubian', 'https://www.youtube.com/@z-youtubian'], ['instagram', 'إنستجرام', '@z_youtubian', 'https://www.instagram.com/z_youtubian'], ['tiktok', 'تيك توك', '@z_youtubian', 'https://www.tiktok.com/@z_youtubian'], ['facebook', 'فيسبوك', 'zyoutubian', 'https://www.facebook.com/zyoutubian'], ['linktree', 'كل اللينكات', 'linktr.ee/z_youtubian', 'https://linktr.ee/z_youtubian'], ['form', 'رشّحلي قناة', 'الفورم', 'https://forms.gle/tjXNGU5RRNHiiT1t6']]);
// platform: role, what works, reminder, image groups
const PLAT = tr({ youtube: ['البيت: ثقة ووقت مشاهدة', 'عنوان وثامبنيل يشدّوا، وأول دقيقة تمسك', 'اشترك', ['يوتيوب', 'ثامبنيل', 'ريلز وشورتس']], instagram: ['حفظ وشير بين الصحاب', 'ريلز، وكاروسيل «٥ قنوات لازم تتابعها»', 'احفظها، أو ابعتها', ['إنستجرام', 'ستوري', 'هايلايت']], tiktok: ['ناس جديدة، طلبة وشباب', 'هوك في أول ثانيتين، والرد على الكومنتات بفيديو', 'متابعة', ['ريلز وشورتس']], facebook: ['العيلة والأكبر سنًا', 'ريلز وأسئلة بتفتح كلام', 'كومنت', ['فيسبوك']], linkedin: ['شغل وتعاون', 'بانر البروفايل جاهز، بالإنجليزي', 'كومنت', ['لينكدإن']] });
const SFX = tr([['pop', 'بوب', 'أي حاجة بتدخل'], ['tick', 'تيك', 'خطوة أو نقطة'], ['swish', 'سويش', 'كارت بيتأرجح'], ['ding', 'دينج', 'لقينا الدليل'], ['thud', 'خبطة', 'الختم'], ['bubble', 'فقاعة', 'مفاجأة خفيفة']]);
const L9 = p => `<svg class="i"><use href="#i-${p}"/></svg>`;
const P9 = p => p == 'form' ? '<svg class="i"><use href="#i-form"/></svg>' : `<svg class="pi"><use href="#p-${p}"/></svg>`;
const app = (p, s = '') => `<span class="app a-${p} ${s}">${P9(p)}</span>`;
const MOV = !window.claude?.use; // the copy inside Claude can't host .mov files
const dl = (f, t) => f.endsWith('.mov') && !MOV ? '' : `<button data-dl="${f}">${t}</button>`;
if (!MOV) $('movnote').textContent = T('هنا WebM بس. نسخة MOV لكاب كت وبريمير هتبقى على الموقع لما يترفع على الدومين.');

// ---------- static lists ----------
$('nav').innerHTML = PAGES.map(p => typeof p == 'string' ? (p ? `<b>${p}</b>` : '') : `<a href="#${p[0]}">${L9(p[2])}${p[1]}</a>`).join('');
$('tiles').innerHTML = tr([
 ['reactions', 'الريأكشنز', '١٤ حركة', 'F', '<div class="live" data-r="love" style="width:112%"></div>'],
 ['overlays', 'تذكيرات الفيديو', 'اشترك، لايك، شير', 'T', '<div class="live w" data-c="sub" style="width:94%"></div>'],
 ['channel', 'القناة', 'البانر المتحرك', 'O', '<img src="social/Main-2560x1440.webp" alt="" style="width:86%;border:4px solid #2E0E07;border-radius:12px;transform:rotate(-3deg)">'],
 ['social', 'السوشيال ميديا', ar(SOC.length) + T(' تصميم جاهز'), 'R', '<img src="social/Carousel-cover-1080x1350.webp" alt="" style="height:84%;border:4px solid #2E0E07;border-radius:14px;transform:rotate(4deg)">'],
 ['mascot', 'الماسكوت', 'قواعد اللوجو', 'C', '<img src="assets/mascot.webp" alt="" style="width:64%">'],
 ['colors', 'الألوان', '١٠ ألوان', 'K', '<div style="display:grid;gap:9px;width:46%">' + ['#E30E0E', '#B67D52', '#F5B731', '#FFF6EC'].map(c => `<i style="height:22px;border-radius:99px;background:${c}"></i>`).join('') + '</div>'],
 ['elements', 'العناصر', ar(ELS.length) + T(' عنصر'), 'P', '<span class="stk">لازم تتفرج</span>'],
 ['patterns', 'الباترنز', ar(PATS.length) + T(' خلفية'), 'O', '<img src="patterns/wall-kraft.svg" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">'],
 ['camera', 'التصوير بالوش', '٣ أشكال للكادر', 'T', '<svg viewBox="0 0 480 270" preserveAspectRatio="xMidYMid slice" style="width:100%;height:100%"><use href="#person2"/></svg>'],
 ['thumbs', 'الثامبنيل', '٦ قوالب والقواعد', 'F', '<img src="social/Thumbnail-1280x720.webp" alt="" style="width:86%;border:4px solid #2E0E07;border-radius:12px">'],
 ['strategy', 'القضية', 'القناة موجودة ليه', 'C', '<img src="a/lens.svg" alt="" style="width:52%">'],
 ['voice', 'الصوت', 'بنتكلم إزاي', 'G', '<img src="elements/png/obj-question.png" alt="" style="width:52%">']
]).map(([h, t, s, c, a]) => `<a href="#${h}"><div class="pic ${c}">${a}</div><b>${t}</b><span>${s}</span></a>`).join('');
$('lines').innerHTML = LINES.map((l, i) => `<button class="card line" data-copy="ln${i}"><h3 id="ln${i}" lang="ar" dir="rtl">${l}</h3>${EN ? `<p>${T(l)}</p>` : ''}</button>`).join('');
const lg = (st, cap, ok, im = '') => `<figure><div class="lg" style="${st}"><img src="assets/mascot.webp" alt="" style="${im}" loading="lazy"></div><figcaption class="lgc"><b class="${ok ? 'y' : ''}">${ok ? '✓' : '×'}</b>${cap}</figcaption></figure>`;
$('bgok').innerHTML = lg('background:#FFF6EC', T('كريمي'), 1) + lg('background:#fff', T('أبيض'), 1) + lg('background:#F1DCC4', T('كاروهات فاتح'), 1) + lg('background-color:#B67D52;background-image:var(--pl);background-size:40px 40px', T('كاروهات'), 1) + lg('background:radial-gradient(circle,#F5B731 0 58%,#2E0E07 58.5% 61%,#FFF6EC 61.5%)', T('دايرة دهبي'), 1);
$('bgno').innerHTML = lg('background:#E30E0E', T('أحمر سادة، وشه بيختفي'), 0) + lg('background:#2E0E07', T('غامق من غير دايرة'), 0) + lg('background:#FFF6EC', T('متمطّط'), 0, 'transform:scaleX(1.35)') + lg('background:#FFF6EC', T('لون تاني'), 0, 'filter:hue-rotate(200deg)') + lg('background:#FFF6EC', T('مايل زيادة'), 0, 'transform:rotate(-26deg)');
$('sws').innerHTML = COLORS.map(([n, u, h, c = '#2E0E07']) => `<button class="sw" data-hex="${h}" style="background:${h};color:${c}"><div><b>${n}</b><span>${u}</span></div><code>${h}</code></button>`).join('');
const FAN = ACC.map(([p, n, h, u]) => `<a href="${u}" target="_blank" rel="noopener" aria-label="${n}" title="${n}">${app(p, 'sm')}</a>`).join('');
$('fsoc').innerHTML = FAN;
$('links').innerHTML = ACC.slice(4).map(([p, n, h, u]) => `<a class="card lnk" href="${u}" target="_blank" rel="noopener">${app(p)}<span><b>${n}</b><small class="ltr">${h}</small></span></a>`).join('');
const NAMES = { ...Object.fromEntries(ACC.map(a => [a[0], a[1]])), linkedin: T('لينكدإن') };
$('plat').innerHTML = Object.keys(PLAT).map(p => `<button role="tab" data-p="${p}">${app(p)}<b>${NAMES[p]}</b></button>`).join('');
function platform(p) {
 $$('#plat button').forEach(b => b.setAttribute('aria-selected', b.dataset.p == p)); const [role, works, cta, gs] = PLAT[p], acc = ACC.find(a => a[0] == p);
 $('ppanel').innerHTML = `<div class="pcard">${app(p, 'xl')}<div><h3>${NAMES[p]}</h3>${acc ? `<span class="hand ltr">${acc[2]}</span>` : ''}</div>${acc ? `<a class="btn r" href="${acc[3]}" target="_blank" rel="noopener">${T('افتح الصفحة')}</a>` : ''}<dl><div><dt>${T('دورها')}</dt><dd>${role}</dd></div><div><dt>${T('اللي بيمشي عليها')}</dt><dd>${works}</dd></div><div><dt>${T('التذكير')}</dt><dd>${cta}</dd></div></dl></div>`
  + gs.map(g => `<h3 class="gh">${g == T('يوتيوب') ? T('صور القناة') : g == NAMES[p] ? T('الصور') : g}</h3><div class="wallr">${SOC.filter(s => s[0] == g).map(([, f, n]) => { const [w, h] = f.match(/\d+x\d+/)[0].split('x'); return `<figure style="--r:${w / h}"><img src="social/${f}.webp" alt="" loading="lazy" width="${w}" height="${h}"><figcaption><b>${n}</b><small class="ltr">${w}×${h}</small></figcaption><div class="dl">${dl(`social/${f}.png`, 'PNG')}</div></figure>`; }).join('')}</div>`).join('');
 if (window.reveal) reveal($('ppanel'));
}
$('plat').onclick = e => { const b = e.target.closest('button'); b && platform(b.dataset.p); }; platform('youtube');
$('sfx').innerHTML = SFX.map(([f, n, u]) => `<div class="card"><h3>${n}</h3><p>${u}</p><div class="dl" style="margin-top:12px"><button data-snd="${f}">${T('اسمع')}</button>${dl(`sfx/${f}.wav`, 'WAV')}</div></div>`).join('');
const card9 = (n, d, s) => `<figure><svg viewBox="0 0 270 480" class="shot" style="width:100%;display:block;background:#D8BE9F">${s}</svg><h3 style="margin-top:16px;font-size:23px">${n}</h3><p style="color:var(--mut)">${d}</p></figure>`;
const ev = (x, y, r = -3) => `<g transform="translate(${x} ${y}) rotate(${r})"><rect width="92" height="70" rx="9" fill="#FFF6EC" stroke="#2E0E07" stroke-width="5"/><rect x="11" y="12" width="70" height="28" rx="4" fill="#E30E0E"/><rect x="11" y="49" width="46" height="8" rx="4" fill="#B67D52"/></g>`;
$('shots').innerHTML = card9(T('مكتب المحقق'), T('الكادر الأساسي. قاعد، الكاميرا في مستوى عينك، ولوحة الأدلة وراك. للحكايات والفيديو الطويل.'), `<use href="#person"/><path d="M214 210V130M196 130H232L224 96H204Z" fill="#F5B731" stroke="#2E0E07" stroke-width="5" stroke-linejoin="round"/><rect y="404" width="270" height="76" fill="#5A3829" stroke="#2E0E07" stroke-width="5"/>${ev(14, 320)}`)
 + card9(T('لقيت حاجة'), T('واقف وقريب، والموبايل في إيدك. للهوك، وحيل يوتيوب، والردود السريعة.'), `<rect width="270" height="480" fill="#C9AE8E"/><use href="#bust" transform="translate(128 190) scale(1.42)"/><g transform="translate(190 306) rotate(10)"><rect width="58" height="104" rx="11" fill="#2E0E07"/><rect x="6" y="9" width="46" height="84" rx="5" fill="#FFF6EC"/><rect x="11" y="18" width="36" height="22" rx="3" fill="#E30E0E"/></g>`)
 + card9(T('فوق المكتب'), T('الكاميرا من فوق، وإيدك بتحط الصور والكروت. للترشيحات والقوايم.'), `<rect width="270" height="480" fill="#B67D52"/><path d="M0 120H270M0 360H270M68 0V480M202 0V480" stroke="#5A3829" stroke-width="10" opacity=".5"/>${ev(26, 70, -6)}${ev(148, 96, 5)}${ev(34, 206, 4)}<path d="M150 480C150 400 156 350 168 300Q176 280 186 298L190 330L200 286Q210 270 218 290L216 334L230 304Q242 296 244 314C240 370 236 410 240 480Z" fill="#D9A47C" stroke="#2E0E07" stroke-width="5" stroke-linejoin="round"/>`);
$('mtab').innerHTML = `<tr><th>${T('الحركة')}</th><th>${T('المدة')}</th><th>${T('التحميل')}</th></tr>` + [['react', REACTS, REACT], ['cta', CTAS, CTA]].flatMap(([p, l, d]) => l.map(([k, n]) => `<tr><td>${p == 'cta' ? T('تذكير: ') : ''}${n}</td><td>${ar(d[k])} ${T('ثانية')}</td><td><div class="dl">${dl(`media/zy-${p}-${k}.mov`, 'MOV')}${dl(`media/zy-${p}-${k}.webm`, 'WebM')}</div></td></tr>`)).join('');

// filterable galleries
function gallery(tabs, box, items, key, draw) {
 const ALL = T('الكل'), gs = [ALL, ...new Set(items.map(key))];
 const show = g => { $$('button', $(tabs)).forEach(b => b.setAttribute('aria-pressed', b.textContent == g)); $(box).innerHTML = items.filter(i => g == ALL || key(i) == g).map(draw).join(''); if (window.reveal) reveal($(box)); };
 $(tabs).innerHTML = gs.map(g => `<button>${g}</button>`).join(''); $(tabs).onclick = e => e.target.matches('button') && show(e.target.textContent); show(ALL);
}
gallery('eltabs', 'els', ELS, e => e.g, e => `<div class="card el"><div class="pv"><img src="elements/png/${e.id}.png" alt="" loading="lazy"></div><div class="bd"><h3>${e.n}</h3><div class="dl">${e.svg ? dl(`elements/svg/${e.id}.svg`, 'SVG') : ''}${dl(`elements/png/${e.id}.png`, 'PNG')}</div></div></div>`);
gallery('pttabs', 'pats', PATS, p => p[0], ([g, f, n]) => `<div class="card el"><div class="pv full"><img src="patterns/${f}.webp" alt="" loading="lazy"></div><div class="bd"><h3>${n}</h3><div class="dl">${dl(`patterns/${f}-1920x1080.png`, T('عرض'))}${dl(`patterns/${f}-1080x1920.png`, T('طول'))}${dl(`patterns/${f}.svg`, 'SVG')}</div></div></div>`);
$('thumbs6').innerHTML = SOC.filter(s => s[0] == T('ثامبنيل')).map(([, f, n], i) => `<figure><img class="shot" src="social/${f}.webp" alt="" loading="lazy" style="width:100%"><h3 style="margin-top:14px;font-size:21px">${n}</h3><p style="color:var(--mut)">${tr(['لما الفيديو فيه كذا قناة. حاجة واحدة من الموضوع جنب الماسكوت.', 'لما الرقم هو اللي هيخليهم يدوسوا.', 'لما بنفحص حاجة واحدة ونحكم عليها.', 'الأصفر كله لقضايا الفلوس بس، عشان تتعرف من بعيد.', 'لما الناس مختلفة على حاجة.', 'مكان وشّك شمال، والكلام على كارت كريمي.'])[i]}</p><div class="dl">${dl(`social/${f}.png`, 'PNG')}</div></figure>`).join('');

// ---------- live stages: fixed 1080 canvas, scaled to its box, drawn only while visible ----------
const live = [], seen = new Set();
const fit = new ResizeObserver(es => es.forEach(({ target: t }) => t.firstChild && (t.firstChild.style.transform = `scale(${t.clientWidth / 1080})`)));
const see = new IntersectionObserver(es => es.forEach(e => e.isIntersecting ? seen.add(e.target) : seen.delete(e.target)), { rootMargin: '80px' });
let rcur = 'wow', ccur = 'sub', rt0 = 0, ct0 = 0;
const AUTO = ['search', 'wow', 'laugh', 'smart', 'love', 'win'];
$$('.live').forEach(el => {
 const st = document.createElement('div'); st.className = 'st'; el.append(st); let draw = () => { mount(); draw(now()); };
 const inner = document.createElement('div'); inner.style.cssText = 'position:absolute;inset:0'; st.append(inner);
 const mount = () => { // on first sight: a hidden page has no size to measure
 if ('c' in el.dataset) { const C = ctaMount(inner, 'rig/'), one = el.dataset.c; draw = n => { const k = one || ccur, t = one ? n : n - ct0; C(k, still ? CTA[k] * .62 : t % (CTA[k] + .7)); }; }
 else if (el.dataset.r == 'asm') { inner.innerHTML = '<div style="left:130px;top:190px;width:820px;height:820px"></div>'; const m = inner.firstChild; rigMount(m, 'rig/'); draw = n => { const t = still ? 9 : n % 8; t < 2.8 ? rigAsm(m, t) : rigIdle(m, t - 2.8); }; }
 else { const R = reactMount(inner, 'rig/', 'a/'), k = el.dataset.r;
  draw = n => { if (k == 'pick') { const d = REACT[rcur]; return R(rcur, still ? d * .55 : rcur == 'talk' ? (n - rt0) % d : Math.min((n - rt0) % (d + .5), d - .001)); }
   if (k == 'auto') { const s = 3.4, i = Math.floor(n / s), q = AUTO[i % AUTO.length]; return R(q, still ? 0 : Math.min(n % s, REACT[q] - .001)); }
   R(k, still ? REACT[k] * .55 : Math.min(n % (REACT[k] + .8), REACT[k] - .001)); }; }
 };
 live.push([el, n => draw(n)]); fit.observe(el); see.observe(el);
});
let last = 0; const now = () => performance.now() / 1000;
const paint = () => live.forEach(([el, d]) => seen.has(el) && d(now()));
(function loop(ms) { if (ms - last > 24 || !last) { last = ms || 1; paint(); } still ? setTimeout(() => loop(performance.now()), 300) : requestAnimationFrame(loop); })(performance.now());

const picker = (box, list, pre, set) => {
 const go = k => { const [, n, w] = list.find(r => r[0] == k); set(k); $$('button', $(box)).forEach(b => b.setAttribute('aria-pressed', b.dataset.k == k)); const p = box[0]; $(p + 'name').textContent = n; $(p + 'when').textContent = w; $(p + 'dl').innerHTML = dl(`media/zy-${pre}-${k}.mov`, T('MOV شفاف')) + dl(`media/zy-${pre}-${k}.webm`, T('WebM شفاف')); };
 $(box).innerHTML = list.map(([k, n]) => `<button data-k="${k}">${n}</button>`).join(''); $(box).onclick = e => e.target.dataset.k && go(e.target.dataset.k); go(list[0][0]);
};
picker('rpick', REACTS, 'react', k => { rcur = k; rt0 = now(); }); picker('cpick', CTAS, 'cta', k => { ccur = k; ct0 = now(); });
$$('[data-bg]').forEach(b => b.onclick = () => { $$('[data-bg]').forEach(x => x.setAttribute('aria-pressed', x == b)); const p = b.dataset.bg == 'P'; $('rbox').className = 'stagebox' + (p ? ' P' : ''); $('rbox').style.background = p ? '' : b.dataset.bg; });

// ---------- pages ----------
const ids = $$('[data-page]').map(s => s.dataset.page);
const menu = o => { $('side').classList.toggle('on', o); $('scrim').hidden = !o; $('menu').setAttribute('aria-expanded', o); };
const FLOW = PAGES.filter(p => typeof p != 'string');
function show() {
 let id = location.hash.slice(1); const tour = !id || /^tour(-\d+)?$/.test(id); if (!tour && !ids.includes(id)) id = 'home'; if (tour) id = 'tour';
 document.body.classList.toggle('touring', tour); document.querySelector('main').hidden = tour;
 if (window.tourShow) tourShow(tour);
 $$('[data-page]').forEach(s => s.hidden = s.dataset.page != id); $$('#nav a').forEach(a => a.hash == '#' + id ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
 const n = FLOW.findIndex(p => p[0] == id), p = FLOW[n]; document.title = id == 'tour' || id == 'home' ? T('هوية اليوتيوبي') : `${p[1]} · ${T('هوية اليوتيوبي')}`;
 document.title = document.title.replace('\u2060', ''); menu(false); if (tour) return; scrollTo(0, 0); rt0 = ct0 = now(); if (id == 'channel') $('ban').play().catch(() => {});
 const nx = FLOW[n + 1]; $('pager').innerHTML = nx ? `<a href="#${nx[0]}"><small>${T('اللي بعده')}</small><b>${nx[1]}</b><svg class="i"><use href="#i-next"/></svg></a>` : `<a href="#tour"><small>${T('خلصت الدليل')}</small><b>${T('عيد الجولة')}</b><svg class="i"><use href="#i-next"/></svg></a>`;
 const s = document.querySelector(`[data-page="${id}"]`); if (!still) s.animate([{ opacity: 0, transform: 'translateY(22px)' }, { opacity: 1, transform: 'none' }], { duration: 320, easing: 'cubic-bezier(.2,.8,.3,1)' }); reveal(s);
}
// things pop in as they come into view; nothing stays hidden if the observer never fires
const inView = new IntersectionObserver(es => { let i = 0; es.forEach(e => { if (!e.isIntersecting) return; inView.unobserve(e.target); e.target.classList.remove('wait'); e.target.animate([{ opacity: 0, transform: 'translateY(26px) scale(.95)' }, { opacity: 1, transform: 'none' }], { duration: 420, delay: Math.min(i++, 9) * 45, easing: 'cubic-bezier(.34,1.4,.64,1)', fill: 'backwards' }); }); }, { rootMargin: '0px 0px -4% 0px' });
window.reveal = root => { if (still) return; $$('.card,.tiles a,.sw,.spec,.rules li,.lg,figure:not(:has(.lg)),.scroll,.sec>h2,.stagebox,.mock,.ban,.plat button', root).forEach(x => { x.classList.add('wait'); inView.observe(x); }); };
addEventListener('beforeprint', () => $$('.wait').forEach(x => x.classList.remove('wait')));
$$('[data-lang]').forEach(b => { b.textContent = EN ? 'ع' : 'EN'; b.setAttribute('aria-label', EN ? 'العربية' : 'English'); b.onclick = () => { try { localStorage.zyLang = EN ? 'ar' : 'en'; } catch {} const u = new URL(location.href); u.searchParams.set('lang', EN ? 'ar' : 'en'); location.replace(u); }; });
window.ZY = { REACTS, CTAS, COLORS, PATS, SOC, ELS, ACC, app, ar, still, setCta: k => { ccur = k; ct0 = now(); }, snd: n => { const a = snd[n] ??= new Audio(`sfx/${n}.wav`); a.currentTime = 0; a.play().catch(() => {}); } };
addEventListener('hashchange', show); show();
$('menu').onclick = () => menu(true); $('scrim').onclick = () => menu(false); addEventListener('keydown', e => e.key == 'Escape' && menu(false));
$('zbtn').onclick = e => { const z = $('zone'); z.hidden = !z.hidden; e.target.setAttribute('aria-pressed', !z.hidden); e.target.textContent = T(z.hidden ? 'وريني المساحة الآمنة' : 'اخفي المساحة الآمنة'); };

// ---------- copy, sound, downloads ----------
let tt; const toast = m => { $('toast').textContent = T(m); $('toast').classList.add('on'); clearTimeout(tt); tt = setTimeout(() => $('toast').classList.remove('on'), 2000); };
const copy = async t => { try { await navigator.clipboard.writeText(t); toast('اتنسخ'); } catch { toast('النسخ مش متاح هنا'); } };
const host = window.claude?.use ? window.claude.use('downloads').catch(() => null) : null; // inside Claude, saving goes through its own dialog
async function save(blob, name) {
 if (host) { const d = await host; if (!d) return toast('التحميل مش متاح في العرض ده'); try { await d.save({ filename: name, data: blob }); } catch (e) { if (e?.code != 'declined') toast('الملف ماتحمّلش. جرّب تاني'); } return; }
 const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name; document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 2e4);
}
const get = async f => { const r = await fetch(f); if (!r.ok) throw 0; return r.blob(); };
const nice = f => { const n = f.split('/').pop(); return /^(zy|Z-Y)/.test(n) ? n : 'Z-Youtubian-' + n; };
// plain stored ZIP, built in the browser
const CRC = new Uint32Array(256).map((_, n) => { for (let k = 0; k < 8; k++) n = n & 1 ? 0xEDB88320 ^ (n >>> 1) : n >>> 1; return n; });
const crc = u => { let c = ~0; for (const b of u) c = CRC[(c ^ b) & 255] ^ (c >>> 8); return ~c >>> 0; };
function zip(files) {
 const parts = [], cen = [], enc = new TextEncoder(); let off = 0; const D = ((2026 - 1980) << 9) | (12 << 5) | 25;
 for (const [name, data] of files) {
  const n = enc.encode(name), c = crc(data), s = data.length, h = new DataView(new ArrayBuffer(30)), e = new DataView(new ArrayBuffer(46));
  h.setUint32(0, 0x04034b50, true); h.setUint16(4, 20, true); h.setUint16(6, 0x800, true); h.setUint16(12, D, true); h.setUint32(14, c, true); h.setUint32(18, s, true); h.setUint32(22, s, true); h.setUint16(26, n.length, true);
  e.setUint32(0, 0x02014b50, true); e.setUint16(4, 20, true); e.setUint16(6, 20, true); e.setUint16(8, 0x800, true); e.setUint16(14, D, true); e.setUint32(16, c, true); e.setUint32(20, s, true); e.setUint32(24, s, true); e.setUint16(28, n.length, true); e.setUint32(42, off, true);
  parts.push(h, n, data); cen.push(e, n); off += 30 + n.length + s;
 }
 const cs = cen.reduce((a, b) => a + b.byteLength, 0), z = new DataView(new ArrayBuffer(22)); z.setUint32(0, 0x06054b50, true); z.setUint16(8, files.length, true); z.setUint16(10, files.length, true); z.setUint32(12, cs, true); z.setUint32(16, off, true);
 return new Blob([...parts, ...cen, z], { type: 'application/zip' });
}
const ZIPS = tr([['العناصر كلها', 'أشياء وعلامات وبراويز وكروت وأختام وأيقونات، ومعاهم اللوجو.', 'Z-Youtubian-Elements.zip', [...ELS.flatMap(e => [`elements/png/${e.id}.png`, ...(e.svg ? [`elements/svg/${e.id}.svg`] : [])]), 'assets/Z-Youtubian-logo.png']], ['الباترنز', 'كل خلفية بالعرض وبالطول، وملف SVG.', 'Z-Youtubian-Patterns.zip', PATS.flatMap(p => [`patterns/${p[1]}-1920x1080.png`, `patterns/${p[1]}-1080x1920.png`, `patterns/${p[1]}.svg`])], ['السوشيال ميديا', 'كل المقاسات، والصورة، والعلامة المائية.', 'Z-Youtubian-Social-Kit.zip', [...SOC.map(s => `social/${s[1]}.png`), 'social/Watermark-150x150.png', 'assets/profile-gold.png', 'assets/profile-cream.png']], ['المؤثرات والألوان', '٦ أصوات، وملفات الألوان للمصممين والمبرمجين.', 'Z-Youtubian-Sounds-Tokens.zip', [...SFX.map(s => `sfx/${s[0]}.wav`), 'kit/tokens.css', 'kit/tokens.json']]]);
$('zips').innerHTML = ZIPS.map(([n, d, , f], i) => `<div class="card"><h3>${n}</h3><p>${d} ${ar(f.length)} ${T('ملف.')}</p><button class="btn r" data-zip="${i}" style="margin-top:16px">${T('حمّل ZIP')}</button></div>`).join('');
const snd = {};
document.addEventListener('click', async e => {
 const b = e.target.closest('[data-hex],[data-copy],[data-snd],[data-dl],[data-zip]'); if (!b) return; const d = b.dataset;
 if (d.hex) return copy(d.hex); if (d.copy) return copy($(d.copy).textContent.trim());
 if (d.snd) { const a = snd[d.snd] ??= new Audio(`sfx/${d.snd}.wav`); a.currentTime = 0; return a.play().catch(() => toast('الصوت مش شغال هنا')); }
 const label = b.textContent; b.disabled = true;
 try {
  if (d.dl) await save(await get(d.dl), nice(d.dl));
  else { const [, , name, files] = ZIPS[d.zip]; let n = 0; const out = await Promise.all(files.map(async f => { const u = new Uint8Array(await (await get(f)).arrayBuffer()); b.textContent = `${ar(++n)} ${T('من')} ${ar(files.length)}`; return [f, u]; })); await save(zip(out), name); }
 } catch { toast('الملف ماتحمّلش. جرّب تاني'); }
 b.textContent = label; b.disabled = false;
});
}
