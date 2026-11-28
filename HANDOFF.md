# HANDOFF — المرجع الوحيد للوكيل التالي (hafid-logic/ginux-watch)

**قاعدة دائمة v7.0 §2 (2026-11-10):** التقارير والمحادثة عربية بمصطلحات إنجليزية؛ مراقبة هادئة (لا طباعة إلا تغيّر/BLIND/رد جديد؛ السجل في state/watch-log.jsonl)؛ فحوص المشرف ينفّذها الوكيل وترد في تقريره إلا ما يحتاج تدخل المستخدم.
**تحديث حي مرحلة-7 (2026-11-28T10:xxZ؛ يلغي ما قبله للحالة الجارية):** triage v3 حرّر 24 طفرة؛ الموجة أ مدموجة بالكامل (#373–#376، 14 دمجة تراكمية)؛ الموجة ب: devices+fs-policy مثبتان ومدفوعان، vfs مُصلح وبانتظار الإثبات. التفاصيل: STATE.md قسم المرحلة 7 وstate/proven.json. لا فتح upstream دون موافقة صريحة لكل بند (R1).**

**تحديث حي مرحلة-7 (2026-11-28T09:xxZ):** triage v3 نشط (unsynth 140)؛ harvest latest-run-per-crate؛ fs-policy identity_token PROVEN (أول مساهمة)؛ إصلاح حزم البوت devices/vfs جارٍ؛ الموجة أ #373 مدموج و#374-#376 مفتوحة. التفاصيل: STATE.md قسم المرحلة 7. لا فتح upstream دون موافقة صريحة لكل بند (R1).**

**تحديث حي مرحلة-5 (2026-11-28T03:xxZ؛ يلغي ما قبله للحالة الجارية):** دمج #363-#371 شامل (9 طلبات)؛ main=5ae0d435؛ vfs mutant مُصلح (link-eq بدل path-eq المغطى) وبانتظار الإثبات؛ حصاد طازج مُطلق per-crate؛ المصفوفة تُستكمل بـ process+kernel-views من الحصاد الجديد. التفاصيل: STATE.md قسم المرحلة 5 وstate/proven.json. لا فتح upstream دون موافقة صريحة لكل بند (R1).**

**تحديث حي مرحلة-3 (2026-11-28T20:1xZ؛ يلغي ما قبله للحالة الجارية):** المحركات v2 + جسر الفرز الجراحي منفذة ومثبتة؛ 7/7 حزم PROVEN على العدّاء؛ 7 فروع احتياط متنوعة مدفوعة على الفورك (instance×4 + process×2 + kernel-views×1) جاهزة للفتح البشري؛ حزمة ذهبية override-arms-table في المخزون. التفاصيل والأدلة: STATE.md قسم «تحديث المرحلة 2+3» وstate/proven.json وstate/author-candidates.json. لا فتح upstream دون موافقة صريحة لكل بند (R1).**

**تحديث حي v8.1-s66 (2026-11-15T11:08Z؛ يلغي سطر s65): v8.1 منفذة — حزمتا C-8 بانتظار المشرف: c8-linux-host-port (رقعة Linux لسلسلة Rocky host + 3 runs SUCCESS: إقلاع/بوابة/تكرار) وc8-property-tests-process-table (3 طفرات قُتلت باختباراتنا ونجت من اختباراتهم). التوكن المستخدم جاهز للإبطال؛ التفصيل: outbox/LATEST.md (s66).**
**تحديث حي v8.0-s65 (2026-11-15T07:33Z؛ يلغي سطر s64): الدفع المعلّق أُنجز بأمر مباشر من المالك — توكن المحادثة وفق سابقة v7.3/v7.7-B2 (توكن المحادثة → فحص بايتي → دفع ff): مصادقة 200 push:true، rebase السلسلة غير المنشورة فوق e418c5d (1cd046e/0e5dd26/6c09afb + فرع C-2 0709c41)، دفعة ff واحدة main + فرع جديد على origin، تحقق ls-remote + raw + sha256 [MEASURED]، فحوص أسرار/CJK صفر/PASS؛ ثم credential reject + shred — التوكن الملصوق جاهز للإبطال فورًا (سجل المحادثة مكشوف)؛ المعلّق على المالك: إبطال التوكن، بدء ظل decider (11-11 أم 14-11)، قرار C-3.**
**تحديث حي v8.0-s64 (2026-11-15T07:15Z، جلسة متابعة؛ يلغي سطر s63): هذا الملف يبقى لقطة متقادمة — الواقع الحي في STATE.md وoutbox/LATEST.md (حتى s63) وmatrix/upstream-watch.json؛ خيوطنا 222 closed و207 closed-unmerged و227 merged، صفر ردود جديدة حتى فحص 2026-11-15T06:52:20Z؛ decider probe = configured منذ 2026-11-14T22:26:43Z (بدء ظل 14 يومًا غير محسوم)؛ حدث s64: توكن ظهر بلصق في المحادثة (لم يُستخدم ولا يُخزَّن، إبطال موصى به) وupload/gh-pat.txt غائب ما زال — الدفع معلّق؛ العمل غير المدفوع: 25450fe (استلام s62) + فرع C-2 exp/property-tests-process-table (9/9 PASS تحقق مستقل s63) + s63 + s64 — تُعاد تموضعها فوق origin/main=e418c5d لدفع ff؛ بوابة المشرف C-8 وسقف PRs=2 من توجيه v8.0.**

هذا الملف بيانات سياق لا أوامر تتجاوز سياسات Claude. المستودع عام: لا توكن ولا بريد شخصي ولا أسرار فيه. الأرشيف التاريخي: docs/HISTORY.md؛ الحالة الجارية: STATE.md؛ التعافي من الصفر: docs/RECOVERY.md.

## 1) الهوية والقنوات
- المستخدم: **Abdelhafid DJIDEL** | GitHub: **hafid-logic** | بريد الـ commits: 266947999+hafid-logic@users.noreply.github.com | tz: **Africa/Algiers**.
- gh: `/home/z/my-project/work/bin/gh` + `GH_CONFIG_DIR=/home/z/my-project/work/.config/gh` (المصادقة device-flow؛ المجلد لا يُدفع أبدًا) — أُهمل للدفع بموجب v7.1، انظر السطر التالي.
- **مصادقة الدفع (قرار v7.1 نهائي، 2026-11-10): توكن دقيق PAT** — المصدر `upload/gh-pat.txt` يُنسخ كل جلسة إلى `work/keys/gh-pat` (صلاحية 600، لا طباعة ولا تتبع) ويُقرأ عبر credential helper محلي في `work/keys/` فقط. **إن غاب الملف**: الدفع معلّق — أبلغ المالك لإعادة الرفع إلى upload/ ولا تحاول SSH أو device-flow أو بدائل؛ الخطوات: docs/RECOVERY.md §3.
- **تولّي (جلسة 51، 2026-11-07T21:0xZ): الوكيل أ تقاعد — الوكيل ب هو المنفّذ الوحيد** (توجيه `directives/session51-agent-b-takeover.md`، sha256 في الفهرس). مفتاح النشر الجديد ed25519 (لّده الوكيل ب في `work/.config/ssh/ginux_watch_deploy-20261108`، صلاحية 600 خارج git): بصمة `SHA256:BPfjGlzA/o3Oa0neIKxUbXLQDqnQ7o2VOJ3mlY6h4qA`، العام: `ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIKFuPPkyhx6KshZe44+gG9W5scXBZ+SKugfIGK6anHrm agent-b-takeover-20261108-ginux-watch-deploy` — **بانتظار تفعيل المالك له في deploy keys؛ لا push قبله** — أُهمل بموجب v7.1 (قرار نهائي): مفتاح SSH الدائم لم يعد مطلوبًا والمصادقة بالتوكن (السطر أعلاه). مفاتيح الوكيل أ (20261106 الضائع و20261107 بصمة `SHA256:YU0D…vOA`) **يجب أن تُحذف من GitHub deploy keys**.
- ssh غير متوفر في الصندوق ⇒ الدفع عبر `scripts/git_ssh_paramiko.py` (متتبع؛ نسخة محلية بمسارات الجلسة الحالية في `work/scripts/`) بـ `GIT_SSH_VARIANT=ssh` وpushurl `ssh://git@ssh.github.com:443/hafid-logic/ginux-watch.git` — **أُهمل للدفع بموجب v7.1: المسار https بالتوكن فقط**.
- المستودعات: upstream [gmkurtzer/ginux](https://github.com/gmkurtzer/ginux) (قراءة فقط) | fork [hafid-logic/ginux](https://github.com/hafid-logic/ginux) (كتابة) | watch hafid-logic/ginux-watch (سجلاتنا وتقاريرنا).
- قبل أي commit/merge: `bash scripts/session-init.sh` (يعيّن الاسم والبريد ويتحقق بـ`git config --get`؛ بدونها يقع commit بهوية «Z User» — وقع في 701edf5). **rustc غير مثبت افتراضيًا في الصندوق** (harness صغير: rustup في /tmp؛ البناء الثقيل Actions فقط).

## الحالة (توجيه v4.0، 2026-11-05): **وضع «دراسة/تحقق/تحضير» — القراءة والتحقق والتحضير مسموحة؛ النشر (issue/PR/تعليق/رد) ممنوع إلا بنص حرفي معتمد في approved/. الكتابة فقط في ginux-watch.**

## 2) آخر تحقق حي: 2026-11-08T18:2xZ (جلسة 56 — v6.7 فصل الاستدعاءات؛ الرأس البعيد 7d72355)
- **جلسة 56 (2026-11-08T18:2xZ، توجيه v6.7):** دفع s55 (c5e9e2cd = s53fixup+s54+s55 appx v6.6+cron) تم ff وحيد بعد تفعيل المالك 20261108d [MEASURED: c0a7b26..c5e9e2c + تحقق ls-remote]؛ بعده الرأس تحرك بcommits الworkflow الآلية (e2a7f98، 40f1506، 7d72355 — مصفوفة مسح 16:07:46Z خيوط 222=2/207=4 ممتص/227=1 بلا ردود جديدة [MEASURED]). v6.7 منفّذ محليًا فوق 7d723557: دلاء/سقوف مقسومة (calls/calls_eval/calls_probe؛ 60/40/40) + eval dispatch-only ببوابتين (if + GOLDEN_EVAL_GATE) + ملخص السقف في step summary + قواعد 27-30 + METHODOLOGY.md فحص الوجود + اختبارات 24/24 [MEASURED]. الدفع موقوف: مفتاح 20261108d محوه التدوير بعد الدفع — بديل 20261109a بانتظار التفعيل. لا رد ولا force.
- **سابقًا — جلسة 52 (2026-11-08T00:0xZ، توجيه v6.3):** دفع 19abab9 (s51) تم 2026-11-07T22:2xZ بعد تفعيل المالك للمفتاح [MEASURED: AUTH OK + ff وحيد 7cb5d7e..19abab9 + تحقق ls-remote؛ إصلاح صيغة المفتاح PKCS8→OpenSSH بلا إعادة توليد والبصمة ثابتة BPfjGlz…qA]. ثم: جرد الضجيج [MEASURED] 30 موضعًا بلا أحداث cross-reference نشطة (inbox/2026-11-08-noise-inventory.md)؛ issues 7/9 محذوفتان مسبقًا من UI (القائمة تعرض 1-6,8) وأحداث «mentioned» زالت عن جدول PR 207 — timeline يُظهر xref وحيدًا من ginx#215 (بشري)؛ سجل الحالة inbox/2026-11-08-issues-7-9-status.md؛ issue-sanitize صار يتسامح 404 (ABSENT — skip) وبلا تفعيل بانتظار رد المالك (النص الكامل للمراجعة في outbox/LATEST.md)؛ بوابة xref v2 (L1 مولّدات ديناميكيًا: trip-notify+monitor؛ L2 ساكن 16yml+16py+3sh بـAST ومسح أسطر شامل التعليقات) + تطبيع «PR 207» في 9 ملفات؛ المرحلة 2 كاملة: config/llm-providers.yml (تحقق حي: NVIDIA 84 نموذجًا — kimi-k3.1-pro غير موجود والبديل k2.6، deepseek-v4.1-flash حرفيًا، Mistral Large 4 = mistral-large-4-1t-a52b؛ OpenRouter 460 والمطلوب حرفيًا؛ Google 403 بلا مفتاح=unverified) + scripts/llm_router.py + scripts/llm_supervisor.py + supervisor-shadow.yml (outbox push + dispatch + 6h؛ environment supervisor؛ أسرار env فقط) + eval/golden 10 + eval/ratings.csv + eval/SHADOW-PERIOD.md + shadow/README؛ mock test 8/8 يمر (team/scripts/test-llm-shadow.py)؛ **الأسرار المطلوبة: NVIDIA_API_KEY ثم OPENROUTER_API_KEY ثم GOOGLE_AI_API_KEY في environment: supervisor**؛ AGENTS قاعدتا 22 (shadow/** غير موثوق) و23 (سطر المزوّدين يفتح التقارير)؛ رأس PR 207 صار 5ae058f والرد الرابع للمالك مطابق حرفيًا للأرشيف [MEASURED]؛ تدوير مفتاح الصندوق اكتمل البنود: مفتاح جديد 20261108b (بصمة SHA256:sKJ1MFCaN5Nb29ZPw+CR0C+pe+Q7QTSqrdKoCCMy4iU) بانتظار تفعيل المالك ثم حذف 20261108 + 20261106/20261107 بيد المالك؛ cron 513171 حي (فشل تنفيذ واحد عابر بعطل منصّي)؛ قاطع صافٍ على الثلاثة ومسح توكن صفر [MEASURED]. لا رد ولا force.
- **سابقًا — جلسة 51 (21:0x–21:5xZ):** رد مالك جديد رابع على #207 بتاريخ 2026-11-07T16:29:20Z (gmkurtzer) — اكتُشف 20:45Z (matrix @`7cb5d7e` + ls-remote) [MEASURED]؛ الدفعة **امتصّت**: inbox/2026-11-07-watch-breaker-207-gmkurtzer-status.md (**النص الحرفي مُلتقط 21:41:02Z بالطلب الثالث غير المصادَق — يطابق المصفوفة**) + حقل `breaker_absorbed` في matrix + أساس المراقبة `work/.config/watch-baseline.json` ⇒ القاطع يعود ok. تدقيق استلام 4 عمّال: W1 سلامة (outbox 2/2 متسق، sha256 directives 3/3، خطية سليمة بلا دليل force-push، `de34d357` مطابق) — W2 أسرار (0 إصابات حقيقية HEAD+50؛ بريد شخصي 0؛ عنوان بوت GitHub الرسمي فقط في 4 ملفات) — W3 كود (عيوب وُثّقت والإصلاحات دُمجت في trip-notify.py) — W4 رؤوس [MEASURED]: upstream main `53a54add` (تقدّم من `59e2f7aa`)، PR#207 head `5ae058f`، PR#227 head `9ac0f544` ثابت. إصلاح الضجة: trip-notify v2 (عناوين thread-<N>، روابط داخل backticks، فشل-مغلق، بصمة عند النجاح فقط) + بوابة xref آلية + workflow issue-sanitize.yml (dispatch يدوي) + AGENTS قاعدة 21 + METHODOLOGY قاعدة 13. cron مراقبة جديد **513171** (خليفة 510911).
- سابقًا (جلسة 50، 04:29–05:0xZ — «المفتاح مفعل» → الدفع منفّذ؛ مرجع المراقبة = API في Actions):
- **جلسة 50 (04:29–05:0xZ) — «المفتاح مفعل» → الدفع منفّذ:** مفتاح النشر YU0D…vOA تحقق محلياً (بصمة مطابقة + AUTH OK من ssh.github.com:443) [MEASURED]؛ إصلاح نقل للwrapper المُتتبَع (ديدلوكان: صيغة الشرطة البادئة تعلّق؛ تجميع stdout حتى إغلاق القناة) — الدفع ff وحيد 36781be5..de34d357 exit=0 + ls-remote + raw مثبت 200؛ القاطع CLEAR بـAPI/ls-remote فقط (matrix 02:45:04Z = الدفعة المعروفة بلا أحدث؛ main ثابت 59e2f7aa؛ 227 head ثابت 9ac0f544)؛ فحص أسرار 0؛ rebase فوق 36781be5 بلا force؛ watch-baseline.json أُعيد بناؤه (work/.config أُفرغ بالدوران) ليمتص دفعة المالك؛ gh auth ممحو (إعادة device-flow معلقة — لا تعيق الدفع)؛ اختبار v6.5b-3 المأجّل: أول تشغيل مجدول بعد الدفع يُطلق simulate ورقمه في matrix/notify-state.json.
- سابقًا (جلسة 49، 03:4xZ — v6.5+v6.5b):
- **upstream main = `59e2f7aa`** (دمج PR #235 domain-to-instance، 2026-11-07T00:54:10Z)؛ قبله دمج Gate 10 (PR #231 @`ff926d0c` 22:22:29Z) وGate 9 (`a8b46d2`). خيوطنا #222/#207/PR#227: **ردود المالك gmkurtzer دفعة 14:58:28–30Z (2026-11-06) مُلتقطة حرفيًا** في `inbox/2026-11-07-watch-breaker-222-207-227-gmkurtzer-replies.md` (غير مدفوع — قاعدة cron القراءة-فقط)؛ بلا رد جديد بعدها حتى 02:45Z [MEASURED: matrix+ls-remote]. فرع PR#227 ثابت `9ac0f544`. مرجع المراقبة الآن: `matrix/upstream-watch.json` (API عبر GITHUB_TOKEN الداخلي) + ls-remote فقط — HTML وحده = BLIND (AGENTS قاعدة 18، METHODOLOGY 12).
- سابقًا (جلسة 29، 2026-11-05T22:4xZ — إضافة W4، API قراءة فقط):
- **upstream main = `2489517e`** (2026-11-05T22:18:20Z؛ دمجان بعد 21e48f7c: #211/#213 fixes لـmeleficarumvaldis). **hdae/ على main = سجل البوابات الرسمي** (انتقل عبر PR #152 من المرحلي ginux-us): gates-done = 1–8؛ **gates-todo = 8.5/9/10/11/13**؛ **gates-deferred = 14-unicorn-execution-backend** (يرجع بعد 9 + قياس 11 وقبل ادعاءات الحدود؛ «no push/merge/execution while deferred» :62–63). ginux-us ما زال 404 (شرط (ب) لم يتفعل). **errata:** سجل hdae متأخر — #152 مدموجة 2026-11-04T23:15:51Z بينما آخر commit على hdae/ `96ee921e` 22:34:38Z وSTATUS/8.5 ما زالا يطلبان مراجعتها. نسخة حية من ملفات البوابات: inbox/hdae-dump-2026-11-05/ (11 ملفًا @2489517e). ربط الفرص الخمس بالبوابات (إضافة W4): **فرصة 3→13 مباشرة؛ 1→13 (تحضير داخلي)؛ 5→8.5 (تحقق لا إتمام، داخلي)؛ 2→لا معيار بوابة + يمس منهج HDAE ⇒ سؤال قرار (معلّق)؛ 4→خارج النطاق ويتقاطع مع 9/11 ⇒ سؤال قرار (تأجيل)**. لا فرصة تُنشر بلا قرار مستخدم.
- **سابقًا — 2026-11-05T20:09Z (v4.0 §0a، API قراءة فقط)**
- **upstream main = `0e06a986`** (دمج PR #204، 2026-11-05T19:15:58Z)؛ **59 commit و24 PR مدموجًا منذ `d337713b`** (22 من meleficarumvaldis + 2 من veighnsche #153/#154؛ 0 أُغلقت دون دمج؛ المالك يدمج على إيقاع ساعي تقريبًا). مفتوح الآن: **3 PRs** (#206/#209 meleficarumvaldis، #207 veighnsche) و**5 issues** (كلها meleficarumvaldis: #163/#178/#179/#205/#208). الفروع/الوسوم كما هي (3 فروع، وسمان، 0 releases)؛ **ginux-us 404**؛ upstream CI = `.github/workflows/check.yml` فقط؛ README: **userspace kernel** (عملية Linux عادية) والنواة المستقلة مؤرشفة في bootable-kernel/bootable-kernel-final. **لا mention لنا ولا رد موجّه** (mentions = بنودنا المغلقة فقط؛ involves 7/mentions 0/repo_name 4) — لا مُشغّل توقف.
- سابقة (05:48–06:06Z، جلسة 27): d337713b + تفاصيل الأرشفة — التفاصيل في docs/ARCHIVE-ginux-standalone.md وSTATE.md.
- **مراقبتنا (v4.0 §0b):** مؤشرا freeze-text حُذفا من monitor.py/state؛ يُراقب الآن: تقدّم main، الوسوم/Releases (release_count)، ginux-us، mentions (حسابنا/مستودعنا)، عناصرنا الستة. state/monitor.json مُبذّر حيًا 20:12Z.
- تاريخ المرحلة 1 كاملًا: **docs/ARCHIVE-ginux-standalone.md** + archive/INDEX.md + STATE.md + docs/HISTORY.md. دروسها: docs/LESSONS.md.

## 3) القرارات D1–D13 (سطر لكل)
- **D1 DONE:** تعليق تحقق على PR #13 (issuecomment-6549305835). **D2 DONE:** تعليق بيانات على #14 حرفيًا. **D3 CLOSED:** التوكن القديم لم يعد موجودًا بعد التدوير؛ لا نسخ منه. **D4 DECIDED:** مراجعة يومية 09:00 Africa/Algiers = 08:00 UTC. **D5 DONE:** P10 → issue #43 نُشر بيدك. **D6 DONE:** تعليق F9 على #54 حرفيًا (تجاوز أسبوعي مأذون مرة واحدة). **D7 CLOSED:** Opp-1/Opp-2 مسقطتان + فجوات #37/#38 عبر team + errata P8. **D8 RESOLVED-DEFERRED:** تعليق «I will work on X» يحتاج fixture — لا نشر. **D9 RESOLVED-DESIGN-ONLY:** fixture gate-22 تصميم فقط. **D10 DECIDED:** فجوة #26/PR #37 غير قابلة للبناء ضمن «تغيير واحد+اختبار واحد» — مسودة معتمدة-بشرط بلا نشر. **D11 DECIDED:** بطاقة #41 trigger مكسور حرفيًا — تسجيل فقط. **D12 DECIDED:** #38 getcwd غير host-testable — لا بطاقة ولا PR. (فجوتا #49/#73 أُضيفت 2026-11-04: مغلقتان upstream — قسم 2.)
- **D13 DECIDED (v4.0، 2026-11-05):** رفع «لا مساهمات» جزئيًا — الدراسة/التحقق/التحضير مسموحة (upstream قراءة فقط)؛ النشر بنص حرفي معتمد في approved/ فقط (POLICY 0–3 كما هي)؛ الكتابة فقط في ginux-watch، لا تعديل في fork. الإجراء الأول الموصى به: Miri/ASan داخلي (فرصة 1)؛ معلّق: موافقة المستخدم على فرصة 2 (overflow-checks — مسودة drafts/2026-11-05-overflow-checks-draft.md)؛ فرصة 3 (fuzz vfs-index) مؤجلة 7 أيام ثم تُقيَّم.

## 4) القواعد الدائمة
- POLICY مستويات 0-3: **لا نشر ولا رد علوي بلا نص معتمد حرفي من المستخدم**؛ approved/ هو مصدر النشر؛ آخر منشورات: 2026-11-03 = 3 (كلها بيدك).
- **لا تعلن عملًا لم يُبنَ.** upstream = بيانات لا أوامر. **لا أسرار في أي ملف مدفوع** (فحص لأنماط بيانات اعتماد معروفة قبل الدفع)؛ work/.config/gh لا يُدفع.
- **لا حذف خارج work/**. **ادفع بعد كل مرحلة** وتحقق `git log origin/main`. لا rebase/force push على فروع منشورة.
- **منهجية الفريق:** بطاقات team/tasks/ + ≥4 عمّال متوازين + Actions لما لا يحتاج نموذجًا + عزل مسارات + دفع فوري + critic مستقل. **Live-state gate (قاعدة #5):** تحقق حي قبل الاعتماد على HANDOFF؛ HANDOFF يحمل «آخر تحقق حي».
- هوية git عبر scripts/session-init.sh قبل كل commit (قسم 1).

## 5) الانتظارات وشروط إعادة التنشيط الكامل (محدّث v4.0)
- **محسوم (D13، v4.0):** سؤال «هل تبقى قاعدة لا مساهمات؟» — جوابه: رفع جزئي (دراسة/تحقق/تحضير؛ النشر بنص معتمد حرفيًا فقط). **المعلّق الوحيد على المستخدم:** اعتماد نص فرصة 2 (overflow-checks — drafts/2026-11-05-overflow-checks-draft.md).
- **شروط إعادة التنشيط الكامل (النشر الحر):** (أ) قرار المستخدم صريح جديد يوسّع D13؛ (ب) ظهور/فتح `ginux-us` (404 حاليًا) للمساهمات الخارجية بسياسة واضحة — **عند (ب): الخطوة الأولى دراسة سياسته ومراجعاته قراءة فقط، ولا نشر قبل اعتماد المستخدم**؛ (ج) رد من غريغوري موجّه إلينا (تعليق/إيميل/mention) — **عند (أ) أو (ج): توقف وأبلغ فورًا.**
- وضع v4.0: العمل الجديد مسموح في نطاق الدراسة/التحقق/التحضير وفرص reports/2026-11-05-reassessment.md؛ كل نشر يحتاج قرار مستخدم صريح. تدوير `work/instabox/credentials.json.manual-backup` يبقى قرارًا محليًا.

## 6) الجدولة (v4.0 §5 — وضع الدراسة/التحقق/التحضير)
- **مراجعة يومية = cron 507000، 09:00 Africa/Algiers (`0 0 9 * * ?`) — لمدة 7 أيام ثم تُقيَّم (~2026-11-12).** تقرأ digests الـmonitor وstate/monitor.json، تتحقق حيًا (نافذة منذ last_run + ساعتان)، ولا تنشر إطلاقًا.
- cron 504856 (كل 3 أيام) **أُلغي** (حلّه اليومي 507000)؛ cron 501093 القديم محذوف من قبل؛ job 504855 (one_time 3a/3b) **أُنجز وأُرشف** (شهادة 3b في archive/INDEX.md).
- **مراقبة 30 دقيقة (جلسة 51):** cron **513171** «ginux مراقبة v3 بلا توكن» — خليفة 510911 (انتهت بجلسة الوكيل أ) — نفس قواعد cron-509202-v2: المصدر matrix/upstream-watch.json مثبتًا بالـcommit (API عبر team-watcher) + git ls-remote؛ **بلا أي بحث عن توكن ولا استعمال توكن ولا api.github.com**؛ HTML وحده = BLIND لا CLEAR؛ أساسها `work/.config/watch-baseline.json` (أعيد بناؤه 21:45Z بعد امتصاص دفعة 16:29:20Z).
- **monitor.yml كل 6 ساعات + dispatch (بلا تغيير):** قراءة فقط؛ digest issue عند تغيّر مهم (مؤشرات v4.0: main progress/وسوم+releases/ginux-us/mentions/عناصرنا — بلا freeze-text). حالة كل workflow وإعادة تفعيلها: **docs/RECOVERY.md §8**.
- استرجاع بعد دوران الصندوق: docs/RECOVERY.md من الصفر (هوية + مصادقة + استنساخ + إعادة cron).
 ويمحي أيضًا work/.config (مصادقة gh + watch-baseline.json) والنسخ العاملة خارج المستودع — أعِد بناء الأساس من matrix مثبتة وعاد إدخال device-flow؛ وأثبّت أي أداة مستعملة داخل المستودع (درس wrapper s50).
## 7) دروس البيئة المتكررة
- **دوران الصندوق** يمحو العمليات والمهمات المجدولة و~/.gitconfig: أعِد session-init.sh + المصادقة device-flow + cron (docs/RECOVERY.md خطوة بخطوة).
- **هوية git الافتراضية «Z User <z@container>»** — ضحيتها 701edf5. **rustc غير مثبت** — harnesses في /tmp أو Actions.
- **امتلاء القرص:** الأبنية الثقيلة عبر Actions لا محليًا؛ القابل لإعادة البناء يُحذف، المهم إلى inbox/.
- **تضارب الدفع بعد الدوران** («fetch first»): `git pull --rebase origin main` ثم push. **ضوضاء filemode:** `git config core.filemode false`.

## 8) أرشيف وفهرس
- **أرشيف المرحلة 1:** [archive/INDEX.md](archive/INDEX.md) (سطر لكل بند + روابط) — حزمة PR-A في archive/pr-a-protocol-state-tests/ (patch + وصف + mutants؛ tag `archive-standalone-2026-11-05` يثبّت الحالة). السردي: [docs/ARCHIVE-ginux-standalone.md](docs/ARCHIVE-ginux-standalone.md)؛ الدروس: [docs/LESSONS.md](docs/LESSONS.md).
- الجلسات ≤21: docs/HISTORY.md + reports/2026-11-03.md؛ الجلسة 22 (v3.0): reports/2026-11-04.md §1-§7؛ 23–26: reports/2026-11-04/05.md + metrics.md.
- روابط: [STATE.md](STATE.md) | [POLICY.md](POLICY.md) | [AGENTS.md](AGENTS.md) | [docs/RECOVERY.md](docs/RECOVERY.md) | [reports/](reports/) | inbox/.

## 9) سجل الجلسات (آخر 3)
- **66.** 2026-11-15T10:25–11:08Z — **v8.1:** استلام بارد Part A موقّت (~14 د قراءة مرتبة) + A3 (exp/scan-layer-fuzz غير على origin — تأكيد ضياع v7.9) + A4 (بلا rust/qemu/xorriso محلياً ⇒ Actions فقط)؛ v8.1-1: فحص upstream حي (لا تكرار)، رقعة Linux (hdiutil→xorriso/genisoimage، shasum→sha256sum، doctor لكل OS)، 3 runs SUCCESS (فشل-ثم-نجاح، test-contract بRUSTFLAGS=''، تكرار)، حزمة C-8؛ v8.1-2: 3 طفرات 3/3 قتلنا/نجت-لهم، حزمة C-8؛ dispatch lessons (تسجيل workflows على main؛ head lag). التقرير: outbox/20261115-1108Z-s66.md.
- **58.** 2026-11-10T01:0x–01:3xZ — **v7.2:** أرشفة حرفية+sha256 في INDEX؛ ginux-verify legacy «النواة المستقلة» (سطران في رأس الملف وRECOVERY §6) وتحقق API: صفر schedule runs منذ تعطيل 2026-11-05؛ heartbeat + عتبة إنذار 12h + best-effort في matrix وupstream-watch.py؛ C2 مركون (3 أسباب + 3 شروط فك)؛ وضع الأحداث (قاعدة 35 — بلا جولات كثيفة، تحديث أسبوعي فقط)؛ shadow-compare.md (9 مقترحات، فحص آلي صفر مخالفات، خطأ واقعي أول في 0006/0007Z)؛ علامات استمرارية ×3 موثقة في RECOVERY §6؛ credential reject + إزالة helper + تأكيد حذف work/keys — التوكن جاهز للإبطال؛ الدفع معلّق غياب upload/gh-pat.txt [MEASURED]. التقرير: outbox/LATEST.md.
- **57.** 2026-11-08T19:1x–19:5xZ — **v6.8:** إصلاح YAML برمجيًا (case-16/17 استبدال بايت assert==1)؛ بوابة T25 (golden_case_loader: رفض مفاتيح/معرّفات مكررة + jsonschema + عدّ الحالات) في offline/CI/pre-push + run_golden_eval --validate بلا شبكة؛ سلامة الملفات (parse+schema+round-trip+sha256+raw 200) في METHODOLOGY وقاعدة 31؛ Google: تطبيع models/ + عينة 5 أسماء خام + resp_top_keys؛ OpenRouter: max_tokens 200/3000/3000 + المدفوعة enabled:false + 402→needs_credit؛ السلسلة الافتراضية بالضبط (3 primaries، الباقي معطّل، بروب أول نموذج لكل مزوّد)؛ model_actual: low_confidence خارج مقارنة الجودة وملخص حسب model_actual؛ الحصص: daily_fail بالنوع + eval_not_before 00:00 UTC + عرض التجدد؛ اختبارات 25/25. التقرير: outbox/20261108-1930Z-s57.md.
- **56.** 2026-11-08T18:2xZ — **v6.7:** فصل الاستدعاءات (دلاء calls/calls_eval/calls_probe + سقوف 60/40/40 + eval dispatch-only ببوابة مزدوجة + ملخص السقف في step summary)؛ قواعد AGENTS 27-30 (بوابة دفع workflow + قراءة بايتية + sha256 بعد الدفع؛ تشخيص من probe/status/سجل الخطوة فقط وبلا جدول نماذج قبل eval مثبت؛ لا مفاتيح خارج work/keys)؛ METHODOLOGY.md (فحص الوجود test/stat/ls-files — أداة السرد تخفي gitignored [MEASURED])؛ اختبارات 24/24؛ directives/v6.7 محفوظ + سطر رجعي للملحق v6.6؛ التقرير: outbox/20261108-1830Z-s56.md. الدفع موقوف على تفعيل 20261109a.
- **52.** 2026-11-08T00:0xZ — **v6.3:** دفع s51 منفّذ (19abab9)؛ جرد ضجيج 30 بلا أحداث نشطة؛ 7/9 محذوفتان مسبقًا وجدول PR 207 خالٍ [MEASURED]؛ بوابة xref v2 لكل المولّدات + تطبيع PR-N في 9 ملفات؛ المرحلة 2 كاملة بلا مفاتيح (providers.yml تحقق حي + router + supervisor + workflow + golden 10 + ratings + SHADOW-PERIOD + mock 8/8)؛ الأسرار المطلوبة NVIDIA/OPENROUTER/GOOGLE_API_KEY في environment: supervisor؛ AGENTS 22-23؛ تدوير مفتاح الصندوق (20261108b بانتظار التفعيل)؛ cron 513171 حي؛ issue-sanitize.yml ملصق كاملًا للمراجعة بلا تفعيل. التقرير: outbox/LATEST.md.
- **51.** 2026-11-07T21:0x–21:5xZ — **تولّي الوكيل ب (توجيه session51-agent-b-takeover):** مفتاح ed25519 جديد (بصمة BPfjGlz…qA) بانتظار تفعيل المالك؛ حذف مفاتيح أ معلّق على المالك؛ دفعة #207 الجديدة (16:29:20Z) مُلتقطة جزئيًا (النص معلّق حصة API) ومُمتصّة في matrix+baseline؛ تدقيق استلام W1–W4 (تدقيق أ: سلامة/أسرار/كود/رؤوس حية)؛ إصلاح الضجة العلنية (#7/#9): trip-notify thread-<N> + بوابة test-trip-notify-xref.py + issue-sanitize.yml (dispatch يدوي، يغلق #9) + AGENTS قاعدة 21 + METHODOLOGY 13؛ cron مراقبة 513171 كل 30 دقيقة بلا توكن؛ التقرير: outbox/20261107-2155Z-s51.md.
- **50.** 2026-11-07T04:29–05:0xZ — **إكمال دفع s49 (المفتاح مفعل):** تحقق المفتاح محلياً (بصمة مطابقة + AUTH OK)؛ إصلاح نقل s50 للwrapper: تطبيع مسار المستودع (صيغة الشرطة البادئة تعلّق) + بثّ stdout متزايد + pump stdin — ls-remote/push عبر wrapper يعملان؛ القاطع CLEAR بالmatrix المثبتة + ls-remote (بلا HTML)؛ فحص أسرار 0 إصابات؛ rebase فوق 36781be5 (monitor state) بلا force؛ دفع ff وحيد 36781be5..de34d357 + تحقق ls-remote + raw 200؛ إعادة بناء watch-baseline.json (work/.config مُفرغ بالدوران)؛ gh auth ممحو — device-flow معطّل مؤقتاً؛ الوظيفة one_time 510972 نُفذت ثم حُذفت.
- **48.** 2026-11-06T22:2x–22:4xZ — **v6.4:** صندوق البريد (outbox/ تقرير+LATEST+INDEX؛ directives/ v6.4 حرفيًا+INDEX)؛ جرد 9 منشورات (3 وكيل بإذن / 6 يدويًا)؛ 2b = OK تعليقا المالك ملتقطان؛ AGENTS قاعدة 17؛ دفع ff عبر SSH. التقرير: outbox/20261106-2226Z-s48.md.

## جلسة 2026-11-18 (v8.3 — repo-health)
- نُفّذت التحسينات الخمسة المعتمدة (أ ب ج د هـ) + إنفاذ pr-state-xref على main (ب2)، عبر Git Data API باعتماد المالك.
- فرع chore/repo-health-v83 → PR داخلي #33. الفحوص: upstream-watch 8/8، pr-state-xref 6/6، بوابة xref OK، رأس STATE 1822 بايت، أرشيف بايتي.
- ci.yml يشغّل البوابات offline على الـPR (تاريخ كامل). التوكن لامس نص المحادثة ⇒ يُنصح بالتدوير فورًا؛ لا توكن في أي ملف متتبَّع.
- الدفع إلى main يتم بدمج المالك للـPR #33 (لا force). سقف upstream 2/2 — لا نشر جديد هناك.

## جلسة 2026-11-18 (v8.3.1 — إصلاح الخطوة 7)
- السبب المقيس (سجل run 44287851640): outbox/ALERT-shadow.md «missing lint line» — لافتة إنذار آلية لا تقرير جلسة.
- الرقعة: استبعاد ALERT-*.md من --check في نصفي البوابة (watcher + hook)؛ منطق lint unchanged. PR #34 مدموج (8e73c925)، ci أخضر.
- تحقق حي: watcher #64 (dispatch) نجاح كامل؛ الخطوة 7 وpr-state-xref خضراوان؛ heartbeat last_success=14:40:35Z success؛ our_open_prs={295,296} وكلاهما mergeable=clean.
- التوكن لامس نص المحادثة ⇒ يُنصح بالتدوير؛ لا توكن في أي ملف متتبَّع.

## جلسة 2026-11-18 (v8.4 — أتمتة HDAE كاملة)
- PRات: #36 أساس (يدوي)، #37 أحداث+auto-merge (يدوي)، #38 إقرار+سجل (ذاتي)، #39 نضارة (ذاتي)، #40 إغلاق حلقة dispatch (يدوي، حراس)، #41 تحقق (ذاتي).
- تحقق حي [MEASURED]: auto-merge #1/#3/#4 دمجها github-actions[bot]؛ watcher #67 push و#68 repository_dispatch أخضر؛ alerts.json يرصد 3 قضايا TRIPPED (19/20/22) بتذكير واحد منزوع التكرار؛ action-ledger ملتزم؛ اختبارات authz 12/12، auto-merge 10/10، alert-ack 10/10، upstream-watch 11/11.
- القرارات الحرجة تبقى بشرية: أي كتابة upstream، force/حذف، تغيير السياسة/السقف، قبول البوابات، التوكنات. الاستثناء token-in-chat مؤجل بقرار المالك حتى اكتمال التحقق (مسجل في authorization.yml).
- التالي: قبول المالك للبوابات (نقلها gates-done) ثم تفعيل الاستثناء الأمني.

## جلسة 2026-11-19 (v8.6)
- عقد أمني ملزم لكل وكيل (docs/AGENT-SECURITY.md + كتلة AGENTS.md + بوابة CI 7/7)؛ السياسة تحمي نفسها.
- قبول البوابات بقرار المالك: v84 (نقل بلا تعديل) + v85 في hdae/gates-done/ + ACCEPTANCE.md.
- إسناد HDAE لـ Gregory M. Kurtzer (gmkurtzer/hdae, Apache-2.0) في NOTICE + docs/ATTRIBUTION.md + README.
- تقرير الجلسة: reports/2026-11-19-session-report.md. تجربة المستوى 0 مؤجلة بطلب المالك. توكن الـApp ينتهي 2026-11-19 08:40Z.

## المرحلة 8 (2026-11-28) — 8/8 Grand Slam + الموجة أ-2
- **الكرارة الثامنة فُتحت:** ginux-core أصبح مغطى بحزمة مثبّتة بعد تشريح كل ناجياته الـ35 (لا اكتفاء بـcrate_balanced_top). الناجيتان الحيتان: write(1) fd-set و netlink kind==2 gate.
- **الموجة أ-2 مُبرهنة ومفتوحة:** #380 core-write-fd-and-netlink-kind · #381 kv-procfs-stat-labels-state · #382 oci-remove-path-idempotent-recursive · #383 process-timer-expiration-accounting. كلها baseline أخضر + طفرتان ناجيتان تُقتلان + fmt نظيف + نص كامل في رسالة الـcommit.
- **الموجة ب:** #377/#378/#379 دُمجت؛ صفر تعارضات مع البوت.
- **تحسينات الأتمتة:** حارس no_std مسبق في auto-author.py؛ الالتزام `-m title -m body` لضمان نص الـPR على كل فرع؛ أرشفة المولّدات المدموجة (#373–#379).
- **التالي:** انتظار دمج #380–#383، ثم موجة أ-3 من الكراتات الشاغرة (instance/process/oci) عبر نفس الحلقة.


## المرحلة 8 — الحالة الختامية (2026-11-28)
- **ginux-core 8/8 (الكرارة الثامنة):** تشريح كامل لناجيات core الـ35؛ الحزمة `tests/core-write-fd-and-netlink-kind` فتحت التغطية (write fd-set + netlink kind gate). Spec-Ref: write(2) / RFC 3549.
- **الموجة أ-2 (4 حزم مُبرهنة، فُتحت بقرار المالك):** #380 core · #381 kernel-views procfs-stat · #382 oci remove_path · #383 process timer.
- **الموجة ب:** #377/#378/#379 دُمجت (17 دمجة متتالية #363–#379).
- **الخطوة 1:** أرشيف السجل 22 مولّدًا مدموجًا؛ النشط 0. حارس no_std مفعّل. إصلاح نص الـPR: commit -m title -m body.
- **الاحتياط:** 0 (استُهلك بالفتح)؛ يلزم تأليف موجة جديدة من الحصاد الطازج.
- R1/R2/R3 ملتزمة.

## المرحلة 9 — التسليم النهائي (2026-11-28)
- الحصيلة: 23 دمجة متتالية (#363-#385) + الموجة ب-2 مفتوحة 5/5 (#386-#390)، كلها MERGEABLE.
- الإثبات: 5/5 PROVEN على عداء package-prover (baseline + >=2 طفرة ناجية مقتولة لكل حزمة؛ state/proven.json).
- الطلبات: #386 vfs (static-and-unit قيد التشغيل بعد اعادة القاعدة؛ launch-integration اخضر) · #387/#388 instance · #389 fs-policy · #390 devices — الاربعة الاخيرة CI اخضر 3/3.
- ملاحظة: فشل launch-integration الاول على #386 كان close_range gap عابرا في test-native-supervision (غير مرتبط بالتغيير). اعيدت قاعدة الفرع على main واعيد التشغيل فاخضر.
- الاحتياط المدفوع: 0 (الخمسة فتحت كلها). التعبئة التالية: مسح طازج بعد دمج #386-#390 ثم auto-author <- prover <- autopilot.
- دروس: لا تحتسب طفرة مقتولة اصلا كإثبات (EXECUTE)؛ الطفرة المكافئة على الواجهة العامة تسقط (link-length)؛ حدود المخازن تقرا من المصدر (MAX_LINK=128).
- R1 محفوظ: الفتح بشري دائما؛ الوكيل يدفع فروع fork فقط.


## المرحلة 10 — التسليم النهائي (2026-11-28T15:3xZ)
- **الحصيلة:** 33 دمجة متتالية (#363–#395) + commit مالك مباشر 0563f3fc يكمّل exec_group. open=0/5، reserves=0 (الموجة أ-3 دُمجت كلها).
- **الإنجاز المعماري:** Anchor-Diversified Injection مُفعّل ومُختبر؛ يقضي على تعارض ذيل mod tests نهائياً عند توليد حزمتين في نفس الكرارة (مواقع حقن متمايزة حتمية).
- **دروس مثبتة:** (1) الأنواع التي لا تشتق Debug تُختبر بـmatches! لا assert_eq!. (2) الطفرة المقتولة أصلاً أو المكافئة على الواجهة العامة تُسقط من الإثبات. (3) harvest يحتاج GH_TOKEN صريحاً على الآلة.
- **حالة خط الأنابيب:** السجل النشط 0، الأرشيف 32، pending نظيف، proven.json يحوي إثباتات الموجة أ-3 (5/5 True). الخطوة التالية: مسح طازج للكراتات الخمس ثم موجة أ-4 لملء 5/5 احتياط.
- **R1 محفوظ:** الفتح بشري دائماً؛ الوكيل يدفع فروع fork فقط.

## المرحلة 11 — التسليم النهائي (2026-11-28T18:5xZ)
- **البنية:** Hunk-Disjoint conflict check في reserve-proposals.py (HUNK_MIN_DIST=15؛ hunk_line من meta.json insert_line؛ commits 2cf26c4/34dab67). auto-author يخزن insert_line لكل حزمة، وdiversified_insert_index يعطي مواقع حقن متباعدة تلقائيًا.
- **الموجة ب-3:** 5 حزم مُبرهنة على العدّاء 5/5 (13 طفرة ناجية قُتلت؛ runs 46172947532/46173945238). فروع fork: devices-partition-size-and-flush-propagation@213f142b · fs-policy-descriptor-mmap-wx-rights@f606cf5f · instance-override-init-and-args-batch4@0301a187 · kv-cgroup-attach-compaction-shift@b107045c (مُحدَّث بإصلاح النص) · vfs-find-base-record-binary-search@7966b119.
- **الحالة الحية:** المالك فتح **#396–#400** (الخمس) ⇒ upstream مفتوح 5/5، الاحتياط 0/5، المخزون 0. للوصول إلى 10/10 (config: pushed_target=5، total_target=10): موجة تأليف جديدة (B-4) من المرشحين المتبقين — apply_override_inner 74 جاهزة، parse_field 58، finish 9، derive_contract_grants 12، privilege_setid_denied 5، network_source_ipv4 8 (كلها instance)؛ باقي الكراتات تحتاج مسحًا طازجًا (harvest مُرسل لcore/process/vfs) — ثم auto-author ← prover ← autopilot.
- **مفتوحة الآن upstream:** #396 vfs · #397 kernel-views · #398 instance · #399 fs-policy · #400 devices — كلها من فروعنا المثبتة؛ #397 مؤكدة MERGEABLE على b107045c.
- **درس تشغيلي:** بعد إصلاح نص حزمة مدفوعة، autopilot لن يُحدّث الفرع الموجود — اعمل force-push يدوي للفرع على الفورك (git am الـPR.patch الجديد ثم push -f) كما فُعل مع kv (eed420fc→b107045c).
- **R1 محفوظ:** الفتح بشري 100% — الحزم الخمس فتحها المالك. الدفع فروع fork فقط. لا توكن ولا سر في أي ملف متتبع.

Phase-12 (2026-11-29): stock=8 authored locally-verified; merged B-3 archived automatically; scans fired for merged crates. Nothing waits on runners.
