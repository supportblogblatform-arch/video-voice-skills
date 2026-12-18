# صناعة الفيديو والصوت | Video & Voice Skills

دليل عربي عملي فيه **108 مهارات** لإنتاج الفيديو: من التخطيط وكتابة النص إلى التعليق الصوتي بالذكاء الاصطناعي والمونتاج والترجمة والتصدير. لكل مهارة مدخلات وخطوات ومخرج ومعيار لمعرفة أنها اكتملت.

## ابدأ من هنا

- **عندي فكرة فقط:** [موجز إنتاج](01-planning.md#001-production-brief) ← [كتابة التعليق](02-writing.md#011-narration-script) ← [اختيار نوع الصوت](03-voice.md#019-voice-brief).
- **عندي صوت وصورة:** [تنظيف الصوت](05-audio-post.md#037-audio-trim) ← [المونتاج الأول](07-editing.md#055-rough-cut) ← [تهيئة الترجمة](08-captions.md#065-caption-segmentation).
- **الفيديو جاهز تقريباً:** [مراجعة التزامن](11-quality.md#091-av-sync-qc) ← [فحص الحقوق](11-quality.md#098-rights-qc) ← [مراجعة الإصدار](10-delivery.md#089-release-checklist).

## فهرس المهارات

| المجال | الأرقام |
| --- | --- |
| [التخطيط](01-planning.md) | 001–009 |
| [كتابة النص](02-writing.md) | 010–018 |
| [الأصوات بالذكاء الاصطناعي](03-voice.md) | 019–027 |
| [التسجيل والالتقاط](04-recording.md) | 028–036 |
| [معالجة الصوت](05-audio-post.md) | 037–045 |
| [الصورة ومصادر اللقطات](06-visuals.md) | 046–054 |
| [المونتاج](07-editing.md) | 055–063 |
| [الترجمة وإتاحة الوصول](08-captions.md) | 064–072 |
| [أتمتة العمل](09-automation.md) | 073–081 |
| [التصدير والنشر](10-delivery.md) | 082–090 |
| [الفحص وضمان الجودة](11-quality.md) | 091–099 |
| [الأرشفة والتحسين والعمل الجماعي](12-operations.md) | 100–108 |

[فهرس JSON للبحث البرمجي](skills.json) · [تحميل 108 بطاقات مستقلة بصيغة SKILL.md](skill-cards.zip)

## جرّب الفيديو محلياً

يتطلب المثال Python 3 وFFmpeg فيه `libx264`. استخدم ملف WAV أو MP3 يحمل تعليقاً سجلته بنفسك أو ولدته بصوت مرخّص. المثال لا يولد الصوت، ولا يتصل بمنصة، ولا يحتاج حساباً. ينشئ خلفية اختبار بسيطة ويضيف ملف التعليق، دون نشر الفيديو.

```bash
python3 render-demo.py narration.wav preview.mp4
ffprobe -v error -show_streams -show_format -of json preview.mp4
```

يمكن تخصيص الخلفية من ملف فيديو تملك إذناً باستعماله (لا يُستعمل صوته الأصلي):

```bash
python3 render-demo.py narration.wav preview-custom.mp4 --background footage.mp4
```

بعد التصدير شغّل المعاينة، من أول كلمة إلى آخرها، وافحص هل يتطلب مشروعك ترجمة وإفصاحاً وائتماناً للمصادر. راجع فصول [الصوت](03-voice.md) و[الترجمة](08-captions.md) و[النشر](10-delivery.md) قبل نشر عملك.

## الإذن والخصوصية

استخدم فقط الصوت والصور والموسيقى التي يسمح ترخيصها باستعمالها في الوجهة المطلوبة. لا تستنسخ صوت شخص أو تستعمل هويته دون موافقة موثقة ومحددة. إذا تطلّبت الوجهة الإفصاح عن المحتوى الاصطناعي فطبّق المتطلبات الحالية. لا تُرفع ملفات مصدر حساسة إلى خدمة متصلة أو إلى مستودع عام.

The guides are in Arabic. The downloadable archive has one Markdown skill card per folder, and `skills.json` links to every skill in the repo. The local FFmpeg demo mixes your existing narration with a test background or your own footage.
