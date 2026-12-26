#!/usr/bin/env python3
"""كل الترشيحات هنا. كل سطر = ترشيح، والخانات بينها |. بعد أي تعديل: python3 site/build.py"""
CHECKED='٢٦ ديسمبر ٢٠٢٦'
# ---------- المجالات:  id | الاسم | العنوان | السطر | الأيقونة | وش الماسكوت
FIELDS='''
movies|أفلام|لو بتحب الأفلام|قبل ما تقطع التذكرة، وبعد ما تخرج من الفيلم.|popcorn|love
money|فلوس|لو عايز تفهم الفلوس|من مرتبك اللي بيخلص، لحد الاقتصاد اللي بيغلّي كل حاجة.|coin|think
study|مذاكرة وعادات|لو عايز تتعلم صح|تذاكر أقل، وتفتكر أكتر، وتبدأ أصلًا.|clock|smart
science|علوم وتاريخ|لو فضولي ومش بتشبع|ليه بننام؟ ليه بننجح؟ وإزاي جيش خسر قدام طيور؟|bulb|wow
engineering|هندسة|لو عايز تعرف الحاجة شغالة إزاي|كباري ومواتير وترّوس، من غير ما تحتاج تكون مهندس.|gear|smart
math|رياضة وفيزيا|لو المسألة واقفة معاك|من جدول الضرب لحد محاضرات MIT.|question|doubt
design|تصميم و3D|لو عايز تصمم بإيدك|فوتوشوب، بلندر، باوربوينت، وفيوجن.|camera|love
tech|تكنولوجيا وAI|لو عايز تلحق اللي بيحصل|برمجة وذكاء اصطناعي وموبايلات، بكلام مفهوم.|phone|wow
languages|لغات|لو عايز تتكلم لغة تانية|إنجليزي وألماني، من أول «هاي» لحد المقابلة.|mic|win
work|شغل وكارير|لو بتدوّر على شغل أو بتكبر فيه|المقابلة، والإدارة، والمشروع بتاعك.|chart|think
books|كتب وأفكار|لو نفسك تقرا ومش لاقي وقت|ملخصات وحوارات تفتحلك باب، والكتاب نفسه أحسن.|book|smart
'''
NOTES={'money':'الترشيحات دي للتعليم، مش نصيحة استثمارية. أي قناة ممكن تذكر سهم أو منتج: افهم الفكرة، وراجع بنفسك.'}
# ---------- القنوات:  المجال | الاسم | الهاندل | ar/en | يناسبك لو | ليه | v=فيديو البداية vt=عنوانه reel=الريل stamp= gem
CHANNELS='''
movies|فيلم جامد|FilmGamed|ar|عايز تعرف الفيلم يستاهل قبل ما تقطع التذكرة|بيراجعلك الفيلم من غير حرق، فتقرر وإنت مطمن.|reel=s2V83ZMCV_8
movies|من غير مونتاج|NoMontage|ar|خرجت من الفيلم ولسه عايز تتكلم عنه|قعدة طويلة وصريحة عن الفيلم، زي ما تكون خارج من السينما مع صاحبك.|reel=s2V83ZMCV_8
movies|فيلملوخية|Filmolokhia|ar|عايز تضحك|بيطلّعلك أخطاء الأفلام، وبعدها مش هتشوف الفيلم زي الأول.|reel=s2V83ZMCV_8
movies|Thomas Flight|ThomasFlight|en|عايز تفهم الفيلم اتعمل إزاي|بيشرح صنعة السينما: ليه لقطة بتحسها حقيقية ولقطة لأ.|reel=s2V83ZMCV_8
money|المخبر الاقتصادي|MokhbirEqtisadi|ar|عايز تفهم العالم بيأثر على جيبك إزاي|دكتور في الاقتصاد بيحكيلك الموضوع كأنه قضية.|reel=4OVZqgvWsEc
money|نفس الأثر|NafsAlathar|ar|بتحب الحكايات اللي حصلت بجد|تاريخ الأزمات الاقتصادية، حكاية ورا حكاية.|reel=4OVZqgvWsEc
money|اقتصاد منزلي|ektesadmanzly|ar|عايز كلام عن مصر بالذات|قبل ما يقولك تكسب إزاي، بيقولك الناس بتخسر إزاي.|reel=4OVZqgvWsEc
money|اقتصاد الكوكب|Eqkawkab|ar|بتحب كواليس الشركات والدول|بيشرح الاقتصاد من حكايات شركات وقرارات غيّرت العالم.
money|المصرفي|almasrfie|ar|بتسأل عن الفايدة والشهادات والدولار|أخبار البنوك والدهب والعملة بلغة بسيطة. خد الخبر، وخد بالك إن التوقعات مش حقايق.|stamp=بفلتر
money|Two Cents|TwoCentsPBS|en|مرتبك بيختفي ومش عارف فين|فيديوهات قصيرة بتكشف المصاريف المستخبية. الأرقام أمريكية، والفكرة تنفع في أي بلد.|reel=PYGqE3vFHWs
money|Nischa|nischa|en|عايز نظام تمشي عليه يوم القبض|كانت في بنك استثماري، وبتوريك بتوزّع مرتبها إزاي خطوة بخطوة.|reel=PYGqE3vFHWs
money|Humphrey Yang|humphrey|en|لسه بتبدأ وعايز شرح هادي|مستشار مالي سابق بيبسّط الأساسيات. الحسابات والضرايب أمريكية، فخد الفكرة.
money|Primate Economics|Primateeconomics|en|عايز تفهم يعني إيه فقاعة|بيشرح الاقتصاد بالقرود والموز. آه، بجد.|reel=U0Xp1Mt6qxU
money|The Plain Bagel|ThePlainBagel|en|زهقت من العناوين اللي بتصرّخ|محلل هادي بيقيس نفس السوق بكذا طريقة ويسيبك تحكم.|reel=U0Xp1Mt6qxU
money|How Money Works|HowMoneyWorks|en|بتحب كواليس الشركات والأسواق|بيحكي إزاي الفلوس بتتحرك ورا الأخبار.|reel=U0Xp1Mt6qxU
money|Morgan Housel|Morgan-Housel|en|بتصرف بمشاعرك وتندم|كاتب «سيكولوجية المال»، بيتكلم عن السلوك أكتر من الأرقام.
money|The Fear of Money Project|fearofmoneyproject|en|الفلوس بتوترك أصلًا|واحد بيخاف من الفلوس، فراح يسأل الخبرا. قناة صغيرة جدًا وتستاهل.|gem
money|Ben Felix|BenFelixCSI|en|خلّصت الأساسيات وعايز الأدلة|استثمار بالأبحاث مش بالتوقعات. مستواه أعلى شوية، فسيبه للآخر.|stamp=للمتخصصين
study|أسلوب|osloop|ar|المذاكرة بالنسبالك عقاب|من أوائل القنوات اللي تابعتها، ولسه بطبّق منها. مش بينزّل دلوقتي، والقديم كفاية.|reel=t0xvhbXiSu0
study|Justin Sung|JustinSung|en|بتذاكر ساعات ومش فاكر حاجة|دكتور سابق بقى مدرب تعلّم، وبيشرح ليه طريقتك مش شغالة.|reel=p9i18ke-KC8
study|Ali Abdaal|aliabdaal|en|عايز تنجز من غير ما تتحرق|دكتور ساب الطب، وبيجرّب نظم تنظيم الوقت ويقولك اللي نفع معاه.
study|Thomas Frank|Thomasfrank|en|في الجامعة وعايز نظام|مكتبة فيديوهات عن المذاكرة والتركيز. مش بينزّل كتير دلوقتي، بس القديم لسه ينفع.
study|Gohar Khan|goharsguide|en|عايز نصيحة في دقيقة|خريج MIT بيدّيك حيل مذاكرة وامتحانات في شورتس.
study|Little Bit Better|littlebitbetter7|en|بتبدأ العادة وتقف بعد أسبوع|أفكار كتب العادات والإنتاجية مرسومة في دقايق.
science|الدحيح|Da7ee7|ar|عايز علوم وضحك في نفس الحلقة|القناة اللي خلّت العلوم قعدة. أي موضوع هتلاقيله حلقة.
science|هيزن|Hazenyt|ar|بتحب عالم الحيوان والطبيعة|علوم بالعربي، حكايات عن كائنات بتعمل حاجات متتصدقش.
science|شرفشتاين|Sharafestien|ar|عايز علوم بجد، مش معلومة وخلاص|دكتور في كلية العلوم بيشرح سلاسل كاملة في الفيزيا والفضا بهزار.
science|الاسبتالية|Espitalia|ar|عندك فضول عن جسمك|طب مبسّط بالمصري. للفهم بس، ومش بديل عن الدكتور.
science|Veritasium|veritasium|en|عايز فيديو يغيّر طريقة تفكيرك|صاحبها عمل دكتوراه في سؤال واحد: إزاي فيديو يعلّم علوم بجد؟|reel=cTg4d-faoJ0
science|Kurzgesagt|kurzgesagt|en|بتحب الشرح المرسوم على أصوله|كون وبيولوجيا وأسئلة كبيرة بأنيميشن. وليهم نسخة بالعربي اسمها «بكل بساطة».|reel=3O3kjyK5MmA
science|TED-Ed|TEDEd|en|معاك خمس دقايق|درس مرسوم وقصير في كل حاجة، من الأساطير للمخ.
science|SmarterEveryDay|smartereveryday|en|بتسأل «طب ليه؟» كتير|مهندس بيروح لمكان الحاجة نفسها ويصوّرها بالبطيء.
science|Steve Mould|SteveMould|en|بتحب التجربة اللي تلخبطك|بيبني نموذج شفاف للحاجة عشان تشوف اللي بيحصل جواها.
science|MinutePhysics|MinutePhysics|en|الفيزيا بتخوّفك|فكرة فيزيا واحدة برسمة إيد في دقايق.
science|Mark Rober|MarkRober|en|بتتفرج مع إخواتك الصغيرين|مهندس ناسا سابق بيعمل اختراعات مجنونة، والعلم جاي في السكة.
science|The Action Lab|TheActionLab|en|عايز تشوف التجربة مش تسمع عنها|تجارب غريبة وفراغ ومغناطيس، والشرح بعدها.
science|Domain of Science|DomainofScience|en|تايه بين التخصصات|بيرسملك خريطة لكل علم: الفيزيا، الماث، الفلسفة.
science|CGP Grey|CGPGrey|en|بتحب التفاصيل اللي محدش بيسأل عنها|حدود وأعلام وقوانين غريبة، بشرح ذكي ورسوم بسيطة.
science|OverSimplified|OverSimplified|en|فاكر إن التاريخ ممل|حروب حصلت بجد، بالكارتون والهزار. بداية تحببك، مش مرجع تذاكر منه.|reel=41wWiSiWVRY
science|Extra History|extrahistory|en|عايز التاريخ حكاية على حلقات|سلاسل مرسومة عن أحداث وشخصيات من كل حتة في العالم.
science|fern|fern-tv|en|بتحب الوثائقي اللي يشدّك|وثائقيات بمشاهد 3D عن قضايا وأحداث حقيقية. وده محقق زيي.
engineering|الميكانيكي|ElMekaneky|ar|عايز تفهم عربيتك|هندسة السيارات بمنهج أكاديمي ومبسّط، وفيه كورس كهربا كامل.
engineering|تعالوا نفهم ميكانيكا|Understandmechanics|ar|طالب أو فني ميكانيكا|تروس ونِسب تخفيض وحسابات بالعربي، من الورشة والمراجع.
engineering|Practical Engineering|PracticalEngineeringChannel|en|بتعدّي على كوبري وتسأل واقف إزاي|مهندس مدني بيشرح السدود والمواسير والطرق بنماذج صغيرة.
engineering|The Efficient Engineer|TheEfficientEngineer|en|طالب هندسة والمادة ناشفة|إجهادات وموائع واهتزازات بأنيميشن يخلّي المعادلة تتشاف.
engineering|Branch Education|BranchEducation|en|نفسك تفتح الموبايل وتشوف جواه|بيفكّك الأجهزة 3D لحد أصغر ترانزستور.
engineering|Animagraffs|animagraffs|en|بتحب الرسمة اللي تشرح كل حاجة|طيارات ومواتير ومراكب، قطعة قطعة بالـ3D.
engineering|Real Engineering|RealEngineering|en|بتحب الطيارات والفضا والطاقة|ليه القرار الهندسي ده اتاخد، وإيه التمن.
engineering|Engineering Explained|EngineeringExplained|en|بتحب العربيات|موتور وفرامل وبطاريات بسبورة وأرقام.
engineering|engineerguy|engineerguyvideo|en|بتستغرب من الحاجات العادية|أستاذ هندسة بيحكيلك إزاي اتعملت علبة الكانز.
engineering|Fluid Matters|FluidMatters|en|بتاخد Fluid السنة دي|كورس مقدمة ميكانيكا الموائع كامل من أستاذ جامعة.
engineering|LunchBox Sessions|lunchboxsessions|en|شغال هيدروليك أو كهربا صناعية|محاكاة بتوريك الزيت ماشي فين جوه الدايرة.
engineering|Machine Thinking|machinethinking|en|مبهور بالدقة|حكاية المكن والقياس، وإزاي عملنا أول سطح مستوي.
engineering|Stuff Made Here|StuffMadeHere|en|بتحب تصنّع بإيدك|مهندس بيبني اختراعات مجنونة ويوريك كل غلطة في السكة.
math|3Blue1Brown|3blue1brown|en|حافظ المعادلة ومش شايفها|الماث مرسوم ومتحرك. هتشوف المعادلة بعينك.
math|Khan Academy|khanacademy|en|عندك فجوة من سنين|من الابتدائي للجامعة، وكل درس لوحده.
math|The Organic Chemistry Tutor|TheOrganicChemistryTutor|en|عايز حد يحل قدامك|كيميا وماث وفيزيا، مسألة ورا مسألة خطوة بخطوة.
math|MIT OpenCourseWare|mitocw|en|نفسك تحضر في MIT|محاضرات الجامعة نفسها، متصورة وببلاش.
math|Michel van Biezen|MichelvanBiezen|en|بتدوّر على موضوع بعينه|آلاف الفيديوهات القصيرة في الفيزيا والماث والهندسة.
math|Professor Dave Explains|ProfessorDaveExplains|en|عايز ملخص المادة كلها|كيميا وفيزيا وبيولوجي بشرح سريع ومرتب.
math|blackpenredpen|blackpenredpen|en|بتحب التكامل الصعب|كالكولس بقلمين وسبورة، وبيستمتع بيه فعلًا.
math|Math Antics|mathantics|en|بتذاكر لأخوك الصغير|أساسيات الحساب والجبر بشرح نضيف وخفيف.
math|Eddie Woo|misterwootube|en|كنت محتاج مدرس أحسن|مدرس ثانوي بيصوّر حصته الحقيقية، والفصل كله صاحي.
math|Numberphile|numberphile|en|بتحب الأرقام للمتعة|علماء ماث بيحكوا عن أغرب رقم عندهم على ورق بني.
math|MindYourDecisions|MindYourDecisions|en|بتحب الألغاز|مسألة شكلها سهل، وبعدين يوريك الحل.
design|Nour Design|NourDesign|ar|عايز تصميم وفيديو بالعربي|شروحات تصميم ومونتاج وأدوات AI جديدة، خطوة بخطوة.
design|فات جرافيكس|fat.graphics|ar|عايز تفهم التصميم مش البرنامج بس|شبكات وخطوط وإنديزاين، بالمصري.|gem
design|Freelancing With Khalid|FreelancingWithKhalid|ar|بتصمم على Canva وعايز تشتغل بيها|إعلانات ولوجوهات من الصفر، وإزاي تبيع شغلك.
design|Blender Guru|blenderguru|en|هتفتح بلندر لأول مرة|صاحب الدوناتس الشهيرة، البداية المعتادة لأي حد في الـ3D.
design|SouthernShotty|SouthernShotty|en|بتحب الشخصيات الكيوت|شخصيات وأنيميشن في بلندر بستايل طفولي.
design|Bring Your Own Laptop|BringYourOwnLaptop|en|هتبدأ أدوبي من الصفر|دروس فوتوشوب وإليستريتور وفيجما بشرح مرتب.
design|Dansky|ForeverDansky|en|عايز تريكة سريعة|فيديوهات قصيرة لأدوبي وتصميم الجرافيك.
design|One Skill PPT|oneskill_ppt|en|عندك عرض بكرة|حركات باوربوينت شكلها أفتر إفكتس.
design|Luis Urrutia|lourrutiappt|en|عروضك شكلها قديم|قوالب وأفكار باوربوينت وكانفا وسلايدز.
design|Product Design Online|ProductDesignOnline|en|عندك طابعة 3D أو نفسك تجيبها|تعليم Fusion من الصفر، بمشاريع كاملة.
tech|أكاديمية حسونة|HassounaAcademy|ar|هتبدأ برمجة أو كمبيوتر|قناة تعليمية مجانية في كل حاجة ليها علاقة بالكمبيوتر.
tech|فتحي وأبوسريع|FathyAndAbusrea|ar|عايز الـAI يفيدك في شغلك|شرح أدوات وكراش كورسات بالمصري، للمبرمج واللي مش مبرمج.
tech|Tina Huang|TinaHuang1|en|عايز خريطة تتعلم بيها AI|داتا ساينتست سابقة في ميتا، بتتعلم بأقل مجهود وتوريك السكة.
tech|Code.org|codeorg|en|بتعلّم أطفال برمجة|مؤسسة مش هادفة للربح بتشرح الكمبيوتر والـAI للمدارس.
tech|Mrwhosetheboss|Mrwhosetheboss|en|هتشتري موبايل|مراجعات ومقارنات طويلة، والتجربة قبل الرأي.
languages|دروس أونلاين|DroosOnline4u|ar|عايز إنجليزي بالعربي|من أقدم قنوات تعليم الإنجليزي العربية، ومعاها جرافيك ونصايح.
languages|دروس ألماني أونلاين|Drosalmanyonline|ar|عايز ألماني بالعربي|قواعد ومواقف بشرح مبسّط، وأفلام بترجمة.
languages|BBC Learning English|bbclearningenglish|en|بتفهم بس بتتلخبط في الكلام|حلقات قصيرة كل يوم، زي 6 Minute English.
languages|Easy German|EasyGerman|en|عايز ألماني الشارع|كلام حقيقي مع الناس، بترجمة ألماني وإنجليزي على الشاشة.
languages|Learn German with Anja|LearnGermanwithAnja|en|الألماني تقيل على قلبك|مدرسة ألمانية بطاقة عالية، والقواعد بتلزق.
languages|DW Deutsch lernen|dwlearngerman|en|عايز منهج كامل ببلاش|دويتشه فيله من A1 لحد B2 وأعلى. الشرح بالألماني.
work|كريرك أخضر|KareerakAkhdar|ar|عايز تسمع ناس وصلت|بودكاست مصري عن الكارير، حوارات صريحة مع قادة ورواد أعمال.|gem
work|Harvard Business Review|harvardbusinessreview|en|بقيت مدير فجأة|إدارة وقيادة من المجلة نفسها، في دقايق.
work|Adriana Girdler|AdrianaGirdler|en|ماسك مشروع لأول مرة|إدارة مشاريع بشرح عملي: الخطة، والاجتماع، والخبر الوحش.
work|ProjectManager|ProjectManager|en|محتاج تفهم Gantt وأخواتها|مصطلحات وأدوات إدارة المشاريع. القناة بتاعة شركة برنامج، فعدّي الإعلان.
work|Ben Talks Talent|BenTalksTalent|en|عندك مقابلة شغل|أسئلة المقابلات وتجاوب عليها إزاي.
work|Starter Story|starterstory|en|عندك فكرة مشروع|أصحاب مشاريع بيحكوا بدأوا إزاي. دول اللي نجحوا، فمتقيسش عليهم بس.|stamp=بفلتر
books|دوباميكافين|Dupamicaffeine|ar|عايز الكتاب كله وإنت بتشرب قهوة|كتب كاملة مشروحة بصوت هادي ورسوم.|reel=8jZBiqflV7E
books|أخضر|a5drcom|ar|في المواصلات|ملخصات كتب مرسومة، تخلّص كتاب في السكة.
books|الزتونة|elzatoona_official|ar|عايز الخلاصة بالمصري|زتونة الكتاب في فيديو واحد.
books|جيل يقرأ|Jeelyaqraa|ar|عايز تبدأ عادة القراية|ملخصات وترشيحات كتب، وبينزّل باستمرار.
books|بريف x رغيف|briefXrghif|ar|معندكش وقت تقرا|تلخيص كتب على طريقة ساندوتش: سريع ومشبّع.|gem
books|كوكب الكتب|book-planet|ar|محتار تشتري أنهي كتاب|نقد صريح لأحدث الكتب، ومن غير مجاملة.
books|Escaping Ordinary|escaping.ordinary|en|بتحب الملخص المرسوم|أفكار أشهر كتب التطوير والتركيز، بالرسم.
books|Big Think|bigthink|en|عايز تسمع خبير بجد|علماء وفلاسفة وكتّاب، كل واحد في تخصصه.
books|Sprouts|sprouts|en|مهتم بعلم النفس والتعليم|نظرية واحدة في كرتون قصير وواضح.
books|TED|TED|en|معاك ربع ساعة|فكرة واحدة من صاحبها على المسرح.
books|The Diary Of A CEO|TheDiaryOfACEO|en|عندك مواصلات طويلة|اختار الحلقة من الضيف مش من العنوان. حلقات الصحة بالذات خد بالك منها، الـBBC انتقدتها.|stamp=بفلتر|reel=cguk7jm3O6s
'''
# ---------- لازم تتفرج عليه:  المجال | الفيديو | العنوان | القناة | ar/en | الدقايق | يناسبك لو | ليه | reel= thumb=
VIDEOS='''
money|REvCUomHCR8|الاستثمار|الدحيح|ar|20|لسه بتسمع كلمة استثمار وتخاف|الفرق بين الاستثمار والمضاربة في ٢٠ دقيقة، بطريقة الدحيح.|reel=a1mb-_mLm7E
study|TQXMl4GycD0|Stop Studying. Start Learning|Justin Sung (TEDx)|en|15|بتذاكر ساعات ومش فاكر حاجة|ذاكر ٢٠ ساعة في اليوم، وبعدها اكتشف إن المذاكرة مش هي التعلّم.|reel=p9i18ke-KC8
science|3LopI4YeC4I|Why Being Delusional is a Superpower|Veritasium|en|12|فاكر إن النجاح شطارة بس|بيحسب نصيب الحظ في النجاح، وهيغيّر نظرتك.|reel=cTg4d-faoJ0
science|t0kACis_dJE|6 tips for better sleep|Matt Walker (TED)|en|5|بتنام ٨ ساعات وصاحي مدمَّر|٦ نصايح للنوم من أستاذ علم أعصاب، في ٥ دقايق. لو عندك أرق حقيقي، كلّم دكتور.|reel=wRZNrDGni3Y
study|s7LZwXKcN7A|كتاب العادات الذرية: الشرح الكامل|دوباميكافين|ar|126|كل يوم بتقول «من بكرة هبدأ»|طويل، فاتفرج عليه حتة كل يوم.|reel=8jZBiqflV7E
study|GK4OoBbisvs|إزاي تخلي المذاكرة وقت ممتع؟|أسلوب|ar|9|المذاكرة بالنسبالك عقاب|اكتب وارسم وانت بتذاكر. لسه بطبّقها.|reel=t0xvhbXiSu0|thumb=hqdefault
tech|_zfN9wnPvU0|AI Slop Is Destroying The Internet|Kurzgesagt|en|10|بتصدّق أي حاجة بتشوفها|الـAI بيعمل إيه في الإنترنت اللي بنتعلم منه.|reel=3O3kjyK5MmA
science|BXpu6tbFCsI|Emu War|OverSimplified|en|10|فاكر إن التاريخ ممل|جيش كامل حارب طيور، وخسر.|reel=41wWiSiWVRY
money|tlXIb3XUv0M|عاوز تدخل البورصة؟ اعرف إزاي الناس بتخسر الأول|اقتصاد منزلي|ar|99|سمعت إن حد كسب وعايز تدخل|بيبدأ من الخسارة قبل المكسب، وده الترتيب الصح.|reel=4OVZqgvWsEc
money|pAAv7gWV6SU|How Eating Out Keeps You Poor!|Two Cents|en|7|مرتبك بيختفي ومش عارف فين|الأكل بره بيعمل إيه في مرتبك على سنة كاملة.|reel=PYGqE3vFHWs
money|TanTBwYA0co|The AI Bubble Explained with Bananas|Primate Economics|en|10|بتسمع كلمة «فقاعة» كل يوم|الفقاعة بالقرود والموز، وهتفهمها من أول مرة.|reel=U0Xp1Mt6qxU
money|1Ob-hAYCnJE|Investing 101|Ben Felix|en|20|عايز الأساس من غير وعود|ملخص اللي الأبحاث بتقوله عن الاستثمار الطويل.
money|vOvLFT4v4LQ|مورجان هاوسل، كاتب «سيكولوجية المال»|The Diary Of A CEO|en|118|عندك مواصلات طويلة|حوار عن ليه بنصرف بالطريقة دي.|reel=cguk7jm3O6s
movies|uIKupTibxKQ|Why Dune's VFX Feels So Real|Thomas Flight|en|13|عايز تفهم الفيلم اتعمل إزاي|ليه لقطة بتصدّقها ولقطة لأ.|reel=s2V83ZMCV_8
'''
# ---------- بلايليستات وكورسات:  المجال | البلايليست | فيديو الغلاف | العنوان | القناة | ar/en | عدد الفيديوهات | يناسبك لو | ليه
LISTS='''
money|/course|course|قضية الفلوس: كورس محو الأمية المالية|اليوتيوبي|ar|11|مرتبك بيخلص ومحدش علّمك|الكورس بتاعنا: من «يعني إيه فلوس؟» لحد «أول مليون».
money|PL8dPuuaLjXtPNZwz5_o_5uirJ8gQXnhEO|dqxQ3E1bubI|Crash Course Economics|CrashCourse|en|36|عايز أساس الاقتصاد من الأول|من العرض والطلب لحد ليه مخك بيصرف. قديمة شوية، والأساسيات زي ما هي.|reel=PYGqE3vFHWs
math|PLZHQObOWTQDMsr9K-rj53DwVRMYO3t5Yr|WUvTyaaNkzM|Essence of calculus|3Blue1Brown|en|12|داخل هندسة أو علوم|هتفهم التفاضل والتكامل بالرسم قبل ما تحفظ أي قانون.
math|PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab|fNk_zzaMoSs|Essence of linear algebra|3Blue1Brown|en|16|المصفوفات بالنسبالك أرقام مرصوصة|بعدها هتشوف المصفوفة حركة، مش جدول.
math|PLE7DDD91010BC51F8|7UJ4CFRGd-U|MIT 18.06 Linear Algebra|MIT OpenCourseWare|en|36|عايز المادة كاملة بمحاضراتها|كورس الجامعة من ٢٠٠٥، والمادة متغيرتش.
math|PLyQSN7X0ro203puVhQsmCj9qhlFQ-As8e|wWnfJ0-xXRE|8.01x: Classical Mechanics|Walter Lewin|en|40|عايز تحب الفيزيا|محاضرات ميكانيكا كاملة بتجارب قدام الطلبة.
science|PLzcK7AwShFBnbamRNQ0gutvxWpD0Eis8y|uroXj291Z9I|الفيزياء من الصفر|شرفشتاين|ar|24|عايز فيزيا بالعربي ومن الأول|سلسلة مرتبة من دكتور في كلية العلوم.
tech|PLUl4u3cNGP63WbdFxL8giv4yhgdMGaZNA|nykOeWgQcHM|6.0001 Python من MIT|MIT OpenCourseWare|en|38|هتبدأ برمجة وبتحب الأساس|مقدمة علوم حاسب وبايثون لناس عمرها ما كتبت كود.
tech|PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi|aircAruvnKk|Neural networks|3Blue1Brown|en|10|بتستخدم الـAI ومش عارف جواه إيه|الشبكات العصبية بالرسم، من أول نيورون.
design|PLjEaoINr3zgGUwGwXlj9kBe7TrVWNjkyv|-tbSCMbJA6o|Blender Donut Tutorial (2025)|Blender Guru|en|8|هتفتح بلندر لأول مرة|هتطلع منها بدوناتس 3D، وفاهم البرنامج.
design|PLrZ2zKOtC_-Cq79N5f2OFKJo-lrjXwvod|WKb3mRkgTwg|Learn Fusion 360 in 30 Days|Product Design Online|en|32|عايز تصمم قطعة وتطبعها|درس كل يوم لمدة شهر، للمبتدئ خالص.
languages|PLs7zUO7VPyJ5DV1iBRgSw2uDl832n0bLg|abFz6JgOMCk|Nicos Weg (A1 لحد B1)|DW Deutsch lernen|en|232|هتبدأ ألماني من الصفر|مسلسل كامل بتتعلم منه وإنت بتتابع نيكو.
languages|PLk1fjOl39-53Sy0xxIHKnQoZLHWb8rbl9|N6nCMvY7br0|Slow German|Easy German|en|84|بتفهم المكتوب ومش بتلحق الكلام|ألماني بطيء وواضح للمبتدئ والمتوسط.
languages|PLcetZ6gSk96_IQnT7zKUjp7GtQeeGDI1a|elOvSr5FyxE|Real Easy English|BBC Learning English|en|63|عايز تدرّب ودنك|حوارات إنجليزي سهلة وحقيقية، حلقة في السكة.
'''
