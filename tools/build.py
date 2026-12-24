"""Builds every page of the site in English and Arabic.   Run:  python tools/build.py
Edit text in this file, tools/exercises.py, tools/base.json and tools/partials/, or the app in assets/app.js.
Never edit the generated .html files by hand: the next build replaces them."""
import datetime, hashlib, html, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from exercises import G
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://alioh.github.io/fifteen-at-home/'
PUBLISHED = '2026-12-23'      # first published
REVIEWED = '2026-12-23'       # change this when a person has re-read the content
TODAY = datetime.date.today().isoformat()
read = lambda p: (ROOT / p).read_text(encoding='utf8')
def write(p, s):
    f = ROOT / p; f.parent.mkdir(parents=True, exist_ok=True); f.write_bytes(s.encode('utf8'))
base = json.loads(read('tools/base.json')); EX, VID, AR = base['EX'], base['VID'], base['AR']
AR.update({'Set up my plan': 'جهّز خطتي', 'Exercises': 'التمارين', 'Questions': 'أسئلة'})
for k, g in G.items():
    EX[k].update(slug=g['slug'], v=g['v'], d=g['d'][0]); AR[g['d'][0]] = g['d'][1]
e = lambda x: html.escape(x, quote=False)
q = lambda x: html.escape(x, quote=True)
ver = {}
def asset(p, s): write(p, s); ver[p] = hashlib.md5(s.encode()).hexdigest()[:8]
J = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))
asset('assets/data.js', '// Built by tools/build.py\nwindow.F15=' + J({'EX': EX, 'VID': VID}) + ';\n')
asset('assets/ar.js', '// Built by tools/build.py\nwindow.F15AR=' + J(AR) + ';\n')
for p in ('assets/app.js', 'assets/figure.js', 'assets/site.css'): ver[p] = hashlib.md5(read(p).encode()).hexdigest()[:8]
LOGO = read('logo.svg'); LOGO = '<svg aria-hidden="true" viewBox="0 0 64 64">' + re.sub(r'<metadata.*?</metadata>', '', LOGO[LOGO.index('>') + 1:], flags=re.S)

def tr(s, l):
    "Translate the English text and labels of an app partial."
    if l == 'en': return s
    def text(m):
        raw = m[1]; key = re.sub(r'\s+', ' ', html.unescape(raw).strip())
        return '>' + raw.replace(raw.strip(), e(AR[key])) + '<' if key in AR else m[0]
    s = re.sub(r'>([^<>]+)<', text, s)
    return re.sub(r'aria-label="([^"]+)"', lambda m: f'aria-label="{q(AR.get(m[1], m[1]))}"', s)
part = lambda n, l: tr(read(f'tools/partials/{n}.html'), l)

# ---------- sources ----------
SRC = {
 'refalo': ('Refalo 2024, Journal of Sports Sciences', 'https://doi.org/10.1080/02640414.2024.2321021', 'stopping 1–2 reps short of failure, trained lifters', 'التوقف قبل التعب التام بتكرار أو تكرارين، لدى متدربين'),
 'archila': ('Archila 2021', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8136567', '11-minute bodyweight cardio sessions, 19 people', 'جلسات كارديو بوزن الجسم مدتها 11 دقيقة، 19 شخصاً'),
 'wei': ('Wei 2023', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10439966/', 'bodyweight squats compared with barbell squats, 13 women', 'السكوات بوزن الجسم مقارنة بالسكوات بالبار، 13 امرأة'),
 'kikuchi': ('Kikuchi 2017', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5812864', 'push-ups compared with light bench press, 18 men', 'الضغط مقارنة بالبنش الخفيف، 18 رجلاً'),
 'steele': ('Steele 2022', 'https://doi.org/10.1080/02701367.2022.2070592', 'one short, hard session a week, 14,690 gym clients', 'جلسة واحدة قصيرة وجادة أسبوعياً، 14,690 متدرباً'),
 'morton': ('Morton 2018', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5867436/', 'protein and muscle gain, 49 studies', 'البروتين وبناء العضلات، 49 دراسة'),
 'wewege': ('Wewege 2022', 'https://pubmed.ncbi.nlm.nih.gov/34536199/', 'strength training and body fat in healthy adults', 'تمارين القوة ونسبة الدهون لدى بالغين أصحاء'),
 'lopez': ('Lopez 2022', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9285060', 'strength training with less food, people with overweight', 'تمارين القوة مع تقليل الأكل، أشخاص وزنهم زائد'),
 'spot': ('Spot-reduction review 2022', 'https://doi.org/10.5114/HM.2022.110373', 'training one area and local fat, 13 studies', 'تمرين منطقة واحدة والدهون الموضعية، 13 دراسة'),
 'jayedi': ('Jayedi 2024, JAMA Network Open', 'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11672165/', 'aerobic exercise, weight and waist, 116 trials', 'التمارين الهوائية والوزن والخصر، 116 تجربة'),
 'lean': ('Resistance exercise during weight loss, 2025 review', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12406911/', 'keeping muscle while losing weight', 'الحفاظ على العضلات أثناء نقص الوزن'),
 'murphy': ('Murphy 2022', 'https://pubmed.ncbi.nlm.nih.gov/34623696/', 'strength training while eating less, and muscle gain', 'تمارين القوة مع تقليل الأكل وأثرها على بناء العضلات'),
 'cdc': ('CDC: Steps for losing weight', 'https://www.cdc.gov/healthy-weight-growth/losing-weight', 'steady weight loss', 'نقص الوزن التدريجي'),
 'who': ('WHO 2020 physical activity guidelines', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7719906/', 'how much activity adults need', 'مقدار النشاط الذي يحتاجه البالغون'),
}
def cite(k, l, txt=None):
    return f'<a href="{SRC[k][1]}">{e(txt or SRC[k][0].split(",")[0])}</a>'
def sources(ks, l):
    return f'<h2>{"Sources" if l=="en" else "المصادر"}</h2><ul class="src">' + ''.join(f'<li><a href="{SRC[k][1]}">{e(SRC[k][0])}</a>: {e(SRC[k][2 if l=="en" else 3])}</li>' for k in ks) + '</ul>'

# ---------- questions ----------
FAQ = [
 ("Can 15 minutes of exercise a day make a difference?", "هل تفيد 15 دقيقة من التمرين يومياً؟",
  "Yes, for strength and fitness. In small studies, hard bodyweight sessions two or three times a week improved strength or aerobic fitness within 6 to 8 weeks. For weight loss, food and walking matter more.",
  "نعم، للقوة واللياقة. في دراسات صغيرة، حسّنت تمارين وزن الجسم الجادة مرتين أو ثلاثاً في الأسبوع القوة أو اللياقة الهوائية خلال 6 إلى 8 أسابيع. أما لإنقاص الوزن فالأكل والمشي أهم.", ['archila', 'wei', 'kikuchi']),
 ("How do I lose belly fat at home?", "كيف أتخلص من دهون البطن في البيت؟",
  "You can't choose where fat comes off, so belly exercises alone won't do it. Eat a little less, walk at least 150 minutes a week, and do strength training to protect your muscle. Your waist shrinks as your whole body loses fat.",
  "لا يمكنك اختيار المكان الذي تنقص منه الدهون، لذلك لا تكفي تمارين البطن وحدها. كُل أقل قليلاً، وامشِ 150 دقيقة على الأقل أسبوعياً، ومارس تمارين القوة لحماية عضلاتك. ينقص خصرك عندما تنقص دهون جسمك كله.", ['spot', 'jayedi', 'lean']),
 ("Can I lose weight and build muscle at the same time?", "هل يمكن إنقاص الوزن وبناء العضلات في الوقت نفسه؟",
  "Yes, but more slowly than doing one at a time. It is most realistic if you are new to training or have weight to lose. Train strength four days a week, have protein at each meal and eat only a little less, because in a review of trials cutting about 500 calories a day stopped muscle gain. Choose \"Lose weight and build muscle\" when you set up your plan.",
  "نعم، لكن أبطأ من التركيز على هدف واحد. وهو أقرب للتحقق إذا كنت مبتدئاً أو لديك وزن زائد. مارس تمارين القوة أربعة أيام أسبوعياً، وتناول البروتين في كل وجبة، وكُل أقل قليلاً فقط، ففي مراجعة لعدة تجارب أوقف تقليل نحو 500 سعرة يومياً زيادة العضلات. اختر \"إنقاص الوزن وبناء العضلات معاً\" عند تجهيز خطتك.", ['murphy', 'morton']),
 ("How fast should I lose weight?", "ما السرعة المناسبة لإنقاص الوزن؟",
  "About 0.5 to 1 kg a week. People who lose weight steadily are more likely to keep it off, and losing it faster can cost you muscle.",
  "نحو نصف كيلو إلى كيلو في الأسبوع. من ينقص وزنه بالتدريج يحافظ على النتيجة غالباً، والسرعة الزائدة قد تُفقدك عضلات.", ['cdc']),
 ("Do I need equipment?", "هل أحتاج إلى أدوات؟",
  "No. Choose \"No equipment\" and every workout uses your body weight, with a sturdy chair for some versions. If you have dumbbells, the plan uses them and trains your upper back better.",
  "لا. اختر \"بدون أدوات\" لتكون كل التمارين بوزن جسمك، مع كرسي ثابت لبعض النسخ. وإذا كان لديك دمبل فالخطة تستخدمه وتمرّن أعلى ظهرك بشكل أفضل.", []),
 ("What does the weekly plan look like?", "كيف تكون الخطة الأسبوعية؟",
  "To lose weight: three strength days, three cardio days and one easy day. To build muscle: four strength days, one cardio day and two easy days. To do both: four strength days, two cardio days and one easy day. Strength takes 14 minutes, cardio 11 and easy days 5.",
  "لإنقاص الوزن: ثلاثة أيام قوة وثلاثة أيام كارديو ويوم خفيف. لبناء العضلات: أربعة أيام قوة ويوم كارديو ويومان خفيفان. وللهدفين معاً: أربعة أيام قوة ويوما كارديو ويوم خفيف. مدة القوة 14 دقيقة والكارديو 11 دقيقة واليوم الخفيف 5 دقائق.", []),
 ("How heavy should my dumbbells be?", "كم يجب أن يكون وزن الدمبل؟",
  "Pick a weight you can lift 8 to 15 times with good form, stopping when you could still do one to three more. When a set feels easy, go up by 1 or 2 kg.",
  "اختر وزناً ترفعه 8 إلى 15 مرة بأداء صحيح، وتوقف وأنت قادر على تكرار إلى ثلاثة تكرارات إضافية. وعندما تصبح الجولة سهلة زد الوزن 1 إلى 2 كغ.", ['refalo']),
 ("What if I miss a day?", "ماذا لو فاتني يوم؟",
  "Carry on with the next session. You don't need to double up. The calendar shows how many sessions you did in the last four weeks, which matters more than any single day.",
  "أكمل بالجلسة التالية ولا تحتاج إلى مضاعفة التمرين. يعرض التقويم عدد جلساتك في آخر أربعة أسابيع، وهذا أهم من أي يوم واحد.", []),
 ("Is it free, and where is my data saved?", "هل الموقع مجاني، وأين تُحفظ بياناتي؟",
  "It is free and needs no sign-up. Your weight, waist and workout history are saved only in your browser. The site uses Google Analytics to count visits and which features are used, without your weight or waist numbers.",
  "الموقع مجاني ولا يحتاج إلى تسجيل. وزنك وخصرك وسجل تمارينك تُحفظ في متصفحك فقط. ويستخدم الموقع Google Analytics لإحصاء الزيارات والميزات المستخدمة، دون أرقام وزنك أو خصرك.", []),
]

# ---------- pages ----------
DATE = lambda d, l: (lambda x: f'{x.day} {x.strftime("%B")} {x.year}' if l == 'en' else f'{x.day} {["يناير","فبراير","مارس","أبريل","مايو","يونيو","يوليو","أغسطس","سبتمبر","أكتوبر","نوفمبر","ديسمبر"][x.month-1]} {x.year}')(datetime.date.fromisoformat(d))
BRAND = {'en': 'Fifteen at home', 'ar': '15 دقيقة في البيت'}
SAFETY = {'en': 'Check with a doctor before starting if you are pregnant or have a heart, joint or other health condition. Stop if you feel pain or dizziness, and get medical help for chest pain, fainting or unusual breathlessness.',
 'ar': 'استشر طبيبك قبل البدء في حالة الحمل أو إذا كان لديك مرض في القلب أو المفاصل أو أي حالة صحية أخرى. توقف إذا شعرت بألم أو دوخة، واطلب المساعدة الطبية عند ألم الصدر أو الإغماء أو ضيق التنفس غير المعتاد.'}
url = lambda path, l: SITE + ('ar/' if l == 'ar' else '') + path
PAGES = []        # (path, language, title, description, one-line name)
GA = '''<script async src="https://www.googletagmanager.com/gtag/js?id=G-12M24FE5SC"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-12M24FE5SC');</script>'''
VERIFY = '<meta name="google-site-verification" content="gbu-u2MGIQ5LHElnj4eJzDLq25MNBeVJpCPSyAx6qXQ">'
stamps = json.loads(read('tools/lastmod.json')) if (ROOT / 'tools/lastmod.json').exists() else {}
NAMES = {'': ('Home', 'الرئيسية'), 'lose-weight/': ('Lose weight', 'إنقاص الوزن'), 'build-muscle/': ('Build muscle', 'بناء العضلات'), 'exercises/': ('All exercises', 'كل التمارين'), 'faq/': ('Common questions', 'أسئلة شائعة'), 'about/': ('About', 'عن الموقع')}
PERSON = {'@type': 'Organization', '@id': SITE + 'about/#author', 'name': 'alioh.com', 'url': 'https://alioh.com'}

def page(path, l, title, desc, h1, lead, body, graph=(), crumbs=(), data='', app=True, dialogs='', top=None, name=None):
    "One complete page. top replaces the standard header (home only)."
    up = '../' * (path.count('/') + (l == 'ar'))
    root = up + ('ar/' if l == 'ar' else '')
    here = url(path, l); other = 'ar' if l == 'en' else 'en'
    _ = lambda a, b: a if l == 'en' else b
    href = lambda p: (root + p) or './'
    olink = up + ('ar/' if other == 'ar' else '') + path or './'
    langlink = f'<a class="btn lang" lang="{other}" hreflang="{other}" href="{olink}">{_("العربية", "English")}</a>'
    trail = [('', NAMES[''][l == 'ar']), *crumbs]
    crumb = '' if not path else f'<nav class="crumb" aria-label="{_("Breadcrumb", "مسار الصفحة")}"><ol>' + ''.join(f'<li><a href="{href(p)}">{e(n)}</a></li>' if p != path else f'<li aria-current="page">{e(n)}</li>' for p, n in trail) + '</ol></nav>'
    by = f'<p class="by">{_("Built by", "إعداد")} <a href="https://alioh.com">alioh.com</a> · <a href="{href("about/")}">{_("About", "عن الموقع")}</a> · {_("Last reviewed:", "آخر مراجعة:")} <time datetime="{REVIEWED}">{DATE(REVIEWED, l)}</time></p>'
    head = top(langlink, by) if top else f'''<header class="band sky head"><div class="in"><div class="bar1"><a class="home" href="{href('')}">{LOGO}<span>{BRAND[l]}</span></a>{langlink}</div>
{crumb}<h1>{e(h1)}</h1><p class="lead">{lead}</p>{by}</div></header>'''
    foot = f'''<section class="band"><div class="in"><div class="safe"><p><b>{_("Safety first.", "السلامة أولاً.")}</b> {SAFETY[l]}</p></div></div></section>
<footer class="band sky"><div class="in"><h2>{_("More on this site", "المزيد في الموقع")}</h2><ul class="links">''' + ''.join(f'<li><a href="{href(p)}">{e(n[l == "ar"])}</a></li>' for p, n in NAMES.items() if p != path) + f'''</ul>
<p>{_('Built by <a href="https://alioh.com">alioh.com</a>. General fitness information, not medical advice.', 'إعداد <a href="https://alioh.com">alioh.com</a>. معلومات رياضية عامة وليست نصيحة طبية.')}</p></div></footer>'''
    cur = {'': 'today', 'exercises/': 'ex', 'faq/': 'faq'}.get(path if not path.startswith('exercises/') else 'exercises/')
    nav = f'<nav id="nav" aria-label="{_("Sections", "الأقسام")}">' + ''.join(f'<a data-n="{k}" href="{h}"{" aria-current=page" if k == cur else ""}>{n}</a>' for k, h, n in (('today', href('') if path else '#today', _('Today', 'اليوم')), ('progress', (href('') if path else '') + '#progress', _('Progress', 'التقدّم')), ('ex', href('exercises/'), _('Exercises', 'التمارين')), ('faq', href('faq/'), _('Questions', 'أسئلة')))) + '</nav>'
    def finish(mod):
        ld = [{'@type': 'WebSite', '@id': SITE + '#website', 'url': SITE, 'name': 'Fifteen at home', 'alternateName': '15 دقيقة في البيت', 'inLanguage': ['en', 'ar'], 'publisher': {'@id': PERSON['@id']}},
              {'@type': 'WebPage', '@id': here + '#page', 'url': here, 'name': title, 'description': desc, 'inLanguage': l, 'isPartOf': {'@id': SITE + '#website'}, 'author': {'@id': PERSON['@id']}, 'datePublished': PUBLISHED, 'dateModified': mod, 'lastReviewed': REVIEWED, 'primaryImageOfPage': {'@type': 'ImageObject', 'url': SITE + 'og.png', 'width': '1200', 'height': '630'}, **({'breadcrumb': {'@id': here + '#breadcrumb'}} if path else {})},
              PERSON, *graph]
        if path: ld.append({'@type': 'BreadcrumbList', '@id': here + '#breadcrumb', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': url(p, l)} for i, (p, n) in enumerate(trail)]})
        scripts = [*(['assets/data.js', 'assets/ar.js'][:2 if l == 'ar' else 1]), 'assets/figure.js', 'assets/app.js']
        redirect = '' if path else f"<script>if(/[?&]lang={other}/.test(location.search))location.replace('{olink}')</script>\n"
        return f'''<!DOCTYPE html>
<html lang="{l}"{' dir="rtl"' if l == 'ar' else ''}><head><meta charset="utf-8">
{redirect}{GA}
{VERIFY}
<title>{e(title)}</title>
<meta name="description" content="{q(desc)}">
<meta name="author" content="alioh.com">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<link rel="canonical" href="{here}">
<link rel="alternate" hreflang="en" href="{url(path, 'en')}">
<link rel="alternate" hreflang="ar" href="{url(path, 'ar')}">
<link rel="alternate" hreflang="x-default" href="{url(path, 'en')}">
<meta property="og:type" content="{'website' if not path else 'article'}">
<meta property="og:site_name" content="{BRAND[l]}">
<meta property="og:locale" content="{_('en_US', 'ar_SA')}"><meta property="og:locale:alternate" content="{_('ar_SA', 'en_US')}">
<meta property="og:title" content="{q(title)}">
<meta property="og:description" content="{q(desc)}">
<meta property="og:url" content="{here}">
<meta property="og:image" content="{SITE}og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{_('Drawing of a person doing a squat with a dumbbell', 'رسم لشخص يؤدي السكوات بالدمبل')}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{q(title)}"><meta name="twitter:description" content="{q(desc)}"><meta name="twitter:image" content="{SITE}og.png">
<script type="application/ld+json">{json.dumps({'@context': 'https://schema.org', '@graph': ld}, ensure_ascii=False).replace('</', '<' + chr(92) + '/')}</script>
<link rel="icon" type="image/svg+xml" href="{up}logo.svg">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&family=IBM+Plex+Sans+Arabic:wght@400;600;700&display=swap">
<link rel="stylesheet" href="{up}assets/site.css?v={ver['assets/site.css']}">
</head><body{data}>
{head}
{body}
{foot}
{nav}
{dialogs}''' + (''.join(f'<script src="{up}{s}?v={ver[s]}"></script>\n' for s in scripts) if app else '') + '</body></html>\n'
    # the date only moves when the page itself changed (asset version numbers don't count)
    h = hashlib.md5(re.sub(r'\?v=\w+', '', finish('')).encode()).hexdigest(); key = ('ar/' if l == 'ar' else '') + path
    if stamps.get(key, {}).get('hash') != h: stamps[key] = {'hash': h, 'date': TODAY}
    write(key + 'index.html', finish(stamps[key]['date']))
    PAGES.append((path, l, title, desc, name or NAMES[path][l == 'ar']))

APPDIALOGS = lambda l: part('dialogs', l)
GRID = lambda l: f'''<section class="band soft"><div class="in"><h2 id="listH">{'Exercises' if l=='en' else 'التمارين'}</h2>
<p class="mut">{'Red marks the muscles doing the work. Tap a figure for steps and a video.' if l=='en' else AR['Red marks the muscles doing the work. Tap a figure for steps and a video.']}</p>
<div id="grid"></div></div></section>'''
FIG = lambda l: f'<canvas id="heroC" role="img" aria-label="{"Animated figure performing the exercises of the day" if l=="en" else "رسم متحرك يؤدي تمارين اليوم"}"></canvas>'
exname = lambda k, l: G[k]['n'][l == 'ar']
cap = lambda s: s[0].upper() + s[1:]
SETS = {'A': (['push', 'squat', 'lunge', 'plank'], ['gob', 'press', 'row', 'plank']), 'B': (['pike', 'split', 'bridge', 'pull'], ['rdl', 'ohp', 'dlun', 'row']), 'C': (['burpee', 'knees', 'sjump', 'jump'],) * 2, 'E': (['cat', 'bug', 'hipf', 'fold'],) * 2}
WEEK = {'lose': 'ACBCAEC', 'gain': 'AEBCAEB'}
SNAME = {'A': ('Strength A, 14 minutes', 'القوة أ، 14 دقيقة'), 'B': ('Strength B, 14 minutes', 'القوة ب، 14 دقيقة'), 'C': ('Cardio, 11 minutes', 'كارديو، 11 دقيقة'), 'E': ('Easy day, 5 minutes', 'اليوم الخفيف، 5 دقائق')}
DAYS = (('Sunday', 'الأحد'), ('Monday', 'الاثنين'), ('Tuesday', 'الثلاثاء'), ('Wednesday', 'الأربعاء'), ('Thursday', 'الخميس'), ('Friday', 'الجمعة'), ('Saturday', 'السبت'))
week = lambda g, l: '<ul class="week">' + ''.join(f'<li><b>{d[l=="ar"]}</b><span>{SNAME[s][l=="ar"]}</span></li>' for d, s in zip(DAYS, WEEK[g])) + '</ul>'

def moves(l, up):
    out = ''
    for s, head in (('A', ('Strength A', 'القوة أ')), ('B', ('Strength B', 'القوة ب'))):
        for i, kit in ((0, ('no equipment', 'بدون أدوات')), (1, ('dumbbells', 'بالدمبل'))):
            out += f'<li><b>{head[l=="ar"]} ({kit[l=="ar"]}):</b> ' + ('، ' if l == 'ar' else ', ').join(f'<a href="{up}exercises/{G[k]["slug"]}/">{e(exname(k, l))}</a>' for k in SETS[s][i]) + '</li>'
    return '<ul>' + out + f'<li><b>{"Cardio" if l=="en" else "الكارديو"}:</b> ' + ('، ' if l == 'ar' else ', ').join(f'<a href="{up}exercises/{G[k]["slug"]}/">{e(exname(k, l))}</a>' for k in SETS['C'][0]) + '</li></ul>'

def build(l):
    _ = lambda a, b: a if l == 'en' else b
    ar = l == 'ar'
    # ----- home -----
    def top(lang, by): return f'''<main id="v-today">
<header class="band sky" id="hero"><div class="in">
<div class="txt"><div class="bar1"><div class="brand">{LOGO}<h1>{BRAND[l]}</h1></div>{lang}</div><p class="tag">{_('Simple home workouts for losing weight or building muscle, with dumbbells or no equipment.', AR['Simple home workouts for losing weight or building muscle, with dumbbells or no equipment.'])}</p>
<div id="days" role="group" aria-label="{_('Day of the week', 'يوم الأسبوع')}"></div>
<h3 id="dayName">{_('A 15-minute session for every day', 'جلسة 15 دقيقة لكل يوم')}</h3><p id="dayWhy">{_('Strength, cardio and easy days, with a timer and an animated guide for each move.', 'أيام قوة وكارديو وأيام خفيفة، مع مؤقت ورسم متحرك لكل تمرين.')}</p>
<div class="row"><button class="go" id="start">{_('Set up my plan', 'جهّز خطتي')}</button><button id="plan" hidden>{_('Change my plan', 'غيّر خطتي')}</button></div></div>
{FIG(l)}
</div></header>'''
    T = _('Fifteen at home: free 15-minute home workout plan', '15 دقيقة في البيت: خطة تمارين منزلية مجانية')
    D = _('Free 15-minute home workouts to lose weight or build muscle, with dumbbells or no equipment. Animated exercise guides, a timer and progress tracking. No sign-up.', 'تمارين منزلية مجانية مدتها 15 دقيقة لإنقاص الوزن أو بناء العضلات، بالدمبل أو بدون أدوات. رسوم متحركة لكل تمرين ومؤقت ومتابعة للتقدّم، بدون تسجيل.')
    byline = f'<p class="by">{_("Built by", "إعداد")} <a href="https://alioh.com">alioh.com</a> · <a href="about/">{_("About", "عن الموقع")}</a> · {_("Last reviewed:", "آخر مراجعة:")} <time datetime="{REVIEWED}">{DATE(REVIEWED, l)}</time></p>'
    home = part('tasks', l) + GRID(l) + f'''<section class="band" id="how"><div class="in"><div class="txt2"><h2>{_('How the plan works', 'كيف تعمل الخطة')}</h2>
<p>{_('You choose a goal and what you have at home, and the page builds your week. Strength days take 14 minutes: a warm-up, three rounds of four exercises, then a cool-down. Cardio days take 11 minutes and copy a session that raised aerobic fitness by about 7% in six weeks', 'تختار هدفك وما لديك في البيت، فتبني الصفحة أسبوعك. أيام القوة 14 دقيقة: إحماء ثم ثلاث جولات من أربعة تمارين ثم تهدئة. وأيام الكارديو 11 دقيقة، مأخوذة من جلسة رفعت اللياقة الهوائية نحو 7% في ستة أسابيع')} ({cite('archila', l)}). {_('Easy days are 5 minutes of gentle movement.', 'والأيام الخفيفة 5 دقائق من الحركة اللطيفة.')}</p>
<h2>{_('Three rules that make 15 minutes count', 'ثلاث قواعد لتستفيد من 15 دقيقة')}</h2>
<ol><li><b>{_('Stop with 1–3 good reps left.', 'توقف قبل التعب التام بـ 1 إلى 3 تكرارات.')}</b> {_('Stopping one or two reps short built about as much muscle as going all the way, in trained lifters', 'لدى متدربين، التوقف قبل النهاية بتكرار أو تكرارين بنى عضلات بقدر الوصول إلى التعب التام تقريباً')} ({cite('refalo', l)}).</li>
<li><b>{_('Move up when it gets easy.', 'زد الصعوبة عندما يسهل التمرين.')}</b> {_('Rate each exercise after a strength session. The page then tells you to go heavier or pick a harder version.', 'قيّم كل تمرين بعد جلسة القوة، ثم تخبرك الصفحة متى تزيد الوزن أو تختار نسخة أصعب.')}</li>
<li><b>{_('Let food and walking do their part.', 'اهتم بالأكل والمشي.')}</b> {_('Food drives most weight loss, and muscle needs protein. Adults are advised to get 150 to 300 minutes of moderate activity a week on top of strength work', 'الأكل هو العامل الأكبر في إنقاص الوزن، والعضلات تحتاج إلى البروتين. وينصح البالغون بـ 150 إلى 300 دقيقة من النشاط المتوسط أسبوعياً إضافة إلى تمارين القوة')} ({cite('who', l, _('WHO', 'منظمة الصحة العالمية'))}).</li></ol>
<p>{_('The parts of this plan come from published studies, but many were small, and this exact weekly schedule has not been tested as a whole.', 'أجزاء هذه الخطة مأخوذة من دراسات منشورة، لكن كثيراً منها صغير، وهذا الجدول الأسبوعي نفسه لم يُختبر كاملاً.')}</p></div>
<h2 style="margin-top:36px">{_('Guides', 'الأدلة')}</h2><ul class="links">
<li><a href="lose-weight/">{_('Lose weight and belly fat', 'إنقاص الوزن ودهون البطن')}<span>{_('The 15-minute plan, and what really shrinks your waist', 'خطة 15 دقيقة، وما الذي ينقص خصرك فعلاً')}</span></a></li>
<li><a href="build-muscle/">{_('Build muscle at home', 'بناء العضلات في البيت')}<span>{_('Dumbbell and bodyweight plans, protein and progress', 'خطط بالدمبل وبوزن الجسم، والبروتين والتقدّم')}</span></a></li>
<li><a href="exercises/">{_('All 24 exercises', 'كل التمارين الـ 24')}<span>{_('Animated guides, mistakes to avoid, easier and harder versions', 'أدلة متحركة وأخطاء شائعة ونسخ أسهل وأصعب')}</span></a></li>
<li><a href="faq/">{_('Common questions', 'أسئلة شائعة')}<span>{_('Results, equipment, missed days and your data', 'النتائج والأدوات والأيام الفائتة وبياناتك')}</span></a></li></ul>
<div class="txt2">{sources(['archila', 'refalo', 'who'], l)}{byline}</div></div></section>
</main>
<main id="v-progress" hidden>{part('progress', l)}</main>'''
    app = {'@type': 'WebApplication', '@id': url('', l) + '#app', 'name': BRAND[l], 'url': url('', l), 'description': D, 'applicationCategory': 'HealthApplication', 'operatingSystem': 'Any', 'browserRequirements': 'Requires JavaScript', 'inLanguage': l, 'isAccessibleForFree': True, 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'SAR'}, 'author': {'@id': PERSON['@id']}}
    page('', l, T, D, '', '', home, [app], data=' data-where="home"', dialogs=part('setup', l) + APPDIALOGS(l), top=top)

    # ----- plan pages -----
    def plan(path, goal, gear, T, D, h1, lead, text, srcs):
        tool = f'''<section class="band" id="tool"><div class="in"><h2>{_('Your 15-minute plan', 'خطتك لمدة 15 دقيقة')}</h2>
<div class="demo"><div><div class="row" id="gearV" role="group" aria-label="{_('Equipment', 'الأدوات')}"><button data-v="0" aria-pressed="{'true' if not gear else 'false'}">{_('No equipment', 'بدون أدوات')}</button><button data-v="1" aria-pressed="{'true' if gear else 'false'}">{_('Dumbbells', 'دمبل')}</button></div>
<div id="days" role="group" aria-label="{_('Day of the week', 'يوم الأسبوع')}"></div><h3 id="dayName">{_('Choose a day', 'اختر يوماً')}</h3><p id="dayWhy">{_('Each day has its own short session.', 'لكل يوم جلسة قصيرة خاصة به.')}</p>
<div class="row"><button class="go" id="start">{_('Start', 'ابدأ')}</button><button id="use">{_('Use this plan every day', 'اعتمد هذه الخطة يومياً')}</button></div>
<p id="used" role="status" hidden>{_('Saved in this browser.', 'تم الحفظ في هذا المتصفح.')} <a href="{'../'}">{_('Open today’s page', 'افتح صفحة اليوم')}</a></p></div>
{FIG(l)}</div></div></section>'''
        s = {'@type': 'ExercisePlan', '@id': url(path, l) + '#plan', 'name': h1, 'description': D, 'inLanguage': l, 'exerciseType': _('Strength training and cardio', 'تمارين قوة وكارديو'), 'activityDuration': 'PT15M', 'activityFrequency': _('7 short sessions a week', '7 جلسات قصيرة في الأسبوع'), 'intensity': _('Stop with 1 to 3 good reps left', 'التوقف قبل التعب التام بـ 1 إلى 3 تكرارات'), 'author': {'@id': PERSON['@id']}, 'isAccessibleForFree': True, 'datePublished': PUBLISHED}
        page(path, l, T, D, h1, lead, '<main>' + tool + GRID(l) + f'<section class="band"><div class="in"><div class="txt2">{text}{sources(srcs, l)}</div></div></section></main>', [s], [(path, NAMES[path][ar])], f' data-where="{path.strip("/").replace("-", "_")}_page" data-goal="{goal}" data-gear="{gear}"', dialogs=APPDIALOGS(l))
    c = lambda k, x=None: '(' + cite(k, l, x) + ')'
    plan('lose-weight/', 'lose', 0, _('15-Minute Home Workout to Lose Weight (No Equipment) | Fifteen at home', 'تمارين منزلية 15 دقيقة لإنقاص الوزن بدون أدوات | 15 دقيقة في البيت'),
      _('A free 15-minute home workout plan to lose weight and belly fat, with no equipment or with dumbbells. Weekly schedule, timer, food tips and the evidence behind it.', 'خطة تمارين منزلية مجانية مدتها 15 دقيقة لإنقاص الوزن ودهون البطن، بدون أدوات أو بالدمبل. جدول أسبوعي ومؤقت ونصائح للأكل والأدلة العلمية.'),
      _('15-minute home workout to lose weight', 'تمارين منزلية 15 دقيقة لإنقاص الوزن'),
      _('Three strength days, three cardio days and one easy day. You can do all of it at home without equipment.', 'ثلاثة أيام قوة وثلاثة أيام كارديو ويوم خفيف. تستطيع أداءها كلها في البيت بدون أدوات.'),
      f'''<h2>{_('Can 15 minutes a day help you lose weight?', 'هل تكفي 15 دقيقة يومياً لإنقاص الوزن؟')}</h2>
<p>{_('It helps, but not on its own. Strength training alone lowered body fat by about 1.5 percentage points on average in healthy adults', 'تساعد، لكنها لا تكفي وحدها. تمارين القوة وحدها خفّضت نسبة الدهون نحو 1.5 نقطة مئوية في المتوسط لدى بالغين أصحاء')} {c('wewege')}. {_('Combined with eating less, it was about 3.8 points in people with overweight', 'ومع تقليل الأكل نحو 3.8 نقطة لدى أشخاص وزنهم زائد')} {c('lopez')}. {_('Think of the workouts as protecting your muscle and fitness while food and walking bring your weight down.', 'اعتبر التمارين حماية لعضلاتك ولياقتك، بينما ينقص وزنك بالأكل المناسب والمشي.')}</p>
<h2>{_('Can you lose belly fat only?', 'هل يمكن إنقاص دهون البطن وحدها؟')}</h2>
<p>{_('No. Across 13 studies, training one part of the body did not reduce the fat over it', 'لا. في 13 دراسة، لم يؤدِّ تمرين منطقة واحدة إلى نقص الدهون فوقها')} {c('spot')}. {_('Planks make your stomach stronger, but your waist shrinks when your whole body loses fat.', 'البلانك يقوّي بطنك، لكن خصرك ينقص عندما تنقص دهون جسمك كله.')}</p>
<h2>{_('What to do besides the workout', 'ماذا تفعل إلى جانب التمرين')}</h2><ul>
<li><b>{_('Walk 150 minutes a week or more.', 'امشِ 150 دقيقة أسبوعياً أو أكثر.')}</b> {_('That is about where clear waist changes start in adults with overweight', 'عند هذا الحد تقريباً يبدأ الفرق الواضح في الخصر لدى البالغين ذوي الوزن الزائد')} {c('jayedi')}.</li>
<li><b>{_('Eat a little less.', 'كُل أقل قليلاً.')}</b> {_('Fill half your plate with vegetables, have protein at each meal, drink water instead of juice, and skip seconds.', 'املأ نصف طبقك بالخضار، وتناول البروتين في كل وجبة، واشرب الماء بدل العصير، واكتفِ بطبق واحد.')}</li>
<li><b>{_('Aim for 0.5–1 kg a week.', 'استهدف نصف كيلو إلى كيلو في الأسبوع.')}</b> {_('People who lose weight steadily are more likely to keep it off', 'من ينقص وزنه بالتدريج يحافظ على النتيجة غالباً')} {c('cdc')}.</li>
<li><b>{_('Keep the strength days.', 'لا تترك أيام القوة.')}</b> {_('While dieting, they help more of the lost weight come from fat instead of muscle', 'أثناء تقليل الأكل، تساعد على أن يكون معظم ما تفقده من الدهون لا العضلات')} {c('lean')}.</li></ul>
<h2>{_('The weekly schedule', 'الجدول الأسبوعي')}</h2>{week('lose', l)}
<h2>{_('Exercises in this plan', 'تمارين هذه الخطة')}</h2>{moves(l, '../')}
<p>{_('If you take medicine for diabetes or blood pressure, talk to your doctor before losing weight, because doses may need to change. This plan is not suitable if you have had an eating disorder.', 'إذا كنت تتناول أدوية السكري أو الضغط فتحدث مع طبيبك قبل إنقاص وزنك، فقد تحتاج الجرعات إلى تعديل. وهذه الخطة لا تناسب من سبق أن عانى من اضطراب في الأكل.')}</p>''',
      ['wewege', 'lopez', 'spot', 'jayedi', 'cdc', 'lean'])
    plan('build-muscle/', 'gain', 1, _('15-Minute Dumbbell Workout at Home to Build Muscle | Fifteen at home', 'تمارين بالدمبل في البيت 15 دقيقة لبناء العضلات | 15 دقيقة في البيت'),
      _('A free 15-minute workout plan to build muscle at home with dumbbells or body weight. Four strength days a week, a timer, protein advice and clear progress steps.', 'خطة تمارين مجانية مدتها 15 دقيقة لبناء العضلات في البيت بالدمبل أو بوزن الجسم. أربعة أيام قوة أسبوعياً ومؤقت ونصائح للبروتين وخطوات واضحة للتقدّم.'),
      _('15-minute workout to build muscle at home', 'تمارين 15 دقيقة لبناء العضلات في البيت'),
      _('Four strength days, one cardio day and two easy days, with dumbbells or your own body weight.', 'أربعة أيام قوة ويوم كارديو ويومان خفيفان، بالدمبل أو بوزن جسمك.'),
      f'''<h2>{_('Can you build muscle in 15 minutes?', 'هل يمكن بناء العضلات في 15 دقيقة؟')}</h2>
<p>{_('Yes, especially if you are new to training and the sets are hard. In a small study, eight weeks of push-ups built about as much chest muscle as light bench pressing', 'نعم، خصوصاً إذا كنت مبتدئاً وكانت الجولات جادة. في دراسة صغيرة، ثمانية أسابيع من تمرين الضغط بنت عضلات الصدر بقدر البنش الخفيف تقريباً')} {c('kikuchi')}. {_('Six weeks of progressively harder bodyweight squats matched barbell squats for strength and muscle in another', 'وفي دراسة أخرى، ستة أسابيع من السكوات المتدرج بوزن الجسم ساوت السكوات بالبار في القوة والعضلات')} {c('wei')}. {_('Longer training would build more, so treat this as a strong start, not a limit.', 'التدريب الأطول يبني أكثر، لذلك اعتبر هذه الخطة بداية قوية لا حداً أقصى.')}</p>
<h2>{_('How to keep growing', 'كيف تستمر في التقدّم')}</h2><ul>
<li><b>{_('Work close to your limit.', 'اقترب من حدّك.')}</b> {_('Stop when you could do only one to three more good reps', 'توقف عندما لا يبقى لك سوى تكرار إلى ثلاثة تكرارات صحيحة')} {c('refalo')}.</li>
<li><b>{_('Add weight in small steps.', 'زد الوزن بخطوات صغيرة.')}</b> {_('Pick a dumbbell you can lift 8 to 15 times. When that feels easy, go up by 1 or 2 kg, or choose a harder version.', 'اختر دمبل ترفعه 8 إلى 15 مرة. وعندما يسهل ذلك زد 1 إلى 2 كغ، أو اختر نسخة أصعب.')}</li>
<li><b>{_('Eat enough protein.', 'تناول بروتيناً كافياً.')}</b> {_('Gains stop improving beyond about 1.6 g per kg of body weight a day', 'لا تزيد الفائدة بعد نحو 1.6 غرام لكل كيلو من وزنك يومياً')} {c('morton')}. {_('Ask your doctor first if you have kidney disease.', 'واستشر طبيبك أولاً إذا كان لديك مرض في الكلى.')}</li>
<li><b>{_('Expect fast gains early.', 'توقع تقدماً سريعاً في البداية.')}</b> {_('Gym clients doing one short, hard session a week got 30–50% stronger in their first year, then slowed down', 'متدربون أدّوا جلسة واحدة قصيرة وجادة أسبوعياً زادت قوتهم 30 إلى 50% في السنة الأولى، ثم تباطأ التقدم')} {c('steele')}.</li></ul>
<h2>{_('Dumbbells or body weight?', 'دمبل أم وزن الجسم؟')}</h2>
<p>{_('Both work. Dumbbells make it easier to add difficulty in small steps, and rows train your upper back, which is hard to reach without equipment. If you have none, start with body weight and move to harder versions.', 'كلاهما فعّال. الدمبل يسهّل زيادة الصعوبة بخطوات صغيرة، وتمرين السحب يدرّب أعلى الظهر الذي يصعب تمرينه بدون أدوات. وإذا لم يكن لديك دمبل فابدأ بوزن جسمك وانتقل إلى النسخ الأصعب.')}</p>
<h2>{_('The weekly schedule', 'الجدول الأسبوعي')}</h2>{week('gain', l)}
<h2>{_('Exercises in this plan', 'تمارين هذه الخطة')}</h2>{moves(l, '../')}''',
      ['kikuchi', 'wei', 'refalo', 'morton', 'steele'])

    # ----- exercise index -----
    groups = ((('Strength with no equipment', 'القوة بدون أدوات'), ('Bodyweight moves from Strength A and B. A sturdy chair helps with some versions.', 'تمارين بوزن الجسم من القوة أ والقوة ب. يفيدك كرسي ثابت في بعض النسخ.'), ['push', 'squat', 'lunge', 'plank', 'pike', 'split', 'bridge', 'pull']),
      (('Strength with dumbbells', 'القوة بالدمبل'), ('Pick a weight you can lift 8 to 15 times.', 'اختر وزناً ترفعه 8 إلى 15 مرة.'), ['gob', 'press', 'row', 'rdl', 'ohp', 'dlun']),
      (('Cardio and warm-up', 'الكارديو والإحماء'), ('One-minute efforts with easy marching between. Most have a quiet version with no jumping.', 'مجهودات مدتها دقيقة بينها مشي خفيف. ولمعظمها نسخة هادئة بدون قفز.'), ['jacks', 'burpee', 'knees', 'sjump', 'jump', 'march']),
      (('Mobility and stretching', 'المرونة والإطالة'), ('Gentle moves for the easy day and the cool-down.', 'حركات لطيفة لليوم الخفيف وللتهدئة.'), ['cat', 'bug', 'hipf', 'fold']))
    assert sorted(sum((g[2] for g in groups), [])) == sorted(G)
    mus = lambda k: _(EX[k]['mt'], AR[EX[k]['mt']])
    body = '<main><section class="band"><div class="in">' + ''.join(f'<h2>{g[0][ar]}</h2><p>{g[1][ar]}</p><div class="cards">' + ''.join(f'<a href="{G[k]["slug"]}/"><canvas data-fig="{k}" role="img" aria-label="{q(G[k]["d"][ar])}"></canvas><b>{e(cap(exname(k, l)))}</b><span>{e(mus(k))}</span></a>' for k in g[2]) + '</div>' for g in groups) + f'''<div class="txt2"><h2>{_('How to use these guides', 'كيف تستخدم هذه الأدلة')}</h2><p>{_('Each guide shows the movement as an animation, with the working muscles in red, then explains it step by step. You will also find common mistakes, an easier and a harder version, and a video of a real person. Learn a move slowly before you add speed or weight, and stop each set while you could still do one to three good reps', 'كل دليل يعرض الحركة برسم متحرك مع تلوين العضلات العاملة بالأحمر، ثم يشرحها خطوة بخطوة. وتجد فيه أيضاً الأخطاء الشائعة ونسخة أسهل وأخرى أصعب وفيديو لشخص يؤدي التمرين. تعلّم الحركة ببطء قبل زيادة السرعة أو الوزن، وأنهِ كل جولة وأنت قادر على تكرار إلى ثلاثة تكرارات صحيحة')} {c('refalo')}.</p>{sources(['refalo'], l)}</div></div></section></main>'''
    T = _('Home Exercises: 24 Animated Guides, With and Without Dumbbells | Fifteen at home', 'تمارين منزلية: 24 دليلاً متحركاً بالدمبل وبدون أدوات | 15 دقيقة في البيت')
    D = _('Animated step-by-step guides to 24 home exercises, from push-ups and squats to dumbbell rows. Muscles worked, common mistakes, and easier and harder versions.', 'أدلة متحركة خطوة بخطوة لـ 24 تمريناً منزلياً، من الضغط والسكوات إلى سحب الدمبل. العضلات العاملة والأخطاء الشائعة ونسخ أسهل وأصعب.')
    items = {'@type': 'ItemList', '@id': url('exercises/', l) + '#list', 'name': _('Home exercises', 'تمارين منزلية'), 'numberOfItems': len(G), 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': cap(exname(k, l)), 'url': url(f'exercises/{G[k]["slug"]}/', l)} for i, k in enumerate(sum((g[2] for g in groups), []))]}
    page('exercises/', l, T, D, _('Home exercises, step by step', 'تمارين منزلية خطوة بخطوة'), _('24 exercises you can do at home. Tap one for its animated guide.', '24 تمريناً تستطيع أداءها في البيت. اضغط على أي تمرين لعرض دليله المتحرك.'), body, [items], [('exercises/', NAMES['exercises/'][ar])], ' data-where="exercises_page"')

    # ----- one page per exercise -----
    for k, g in G.items():
        x = EX[k]; n = g['n'][ar]; path = f'exercises/{g["slug"]}/'
        how = _('How to march in place correctly' if k == 'march' else f'How to do {g["a"]}{g["n"][0]} correctly', f'طريقة أداء {g["n"][1]} بشكل صحيح')
        small = {'a', 'the', 'to', 'in', 'without', 'do'}
        tt = ' '.join(w if w in small and i else '-'.join(p[0].upper() + p[1:] if p != 'up' or True else p for p in w.split('-')) for i, w in enumerate(how.split())).replace(' do ', ' Do ')
        T = _(f'{tt} (Step by Step) | Fifteen at home', f'{how} خطوة بخطوة | 15 دقيقة في البيت')
        steps = [_(s, AR[s]) for s in x['s']]
        D = _(f'{how}: animated guide, 3 steps, common mistakes, and easier and harder versions. Works: {x["mt"].lower()}.', f'{how}: دليل متحرك و3 خطوات وأخطاء شائعة ونسخ أسهل وأصعب. العضلات العاملة: {mus(k)}.')
        if len(steps) != 3: D = D.replace('3 steps, ', 'steps, ').replace('و3 خطوات ', 'وخطوات ')
        vs = x['lv'] + ([x['q']] if x.get('q') else [])
        vb = f'<h3>{_("Versions", "النسخ")}</h3><div class="row" id="xl">' + ''.join(f'<button aria-pressed="{"true" if i == g["v"] else "false"}">{e(_(v[0], AR[v[0]]))}</button>' for i, v in enumerate(vs)) + '</div>' if len(vs) > 1 else ''
        inA = [s for s in 'ABE' if any(k in z for z in SETS[s])]
        if k in ('jacks', 'march', 'fold') or k in SETS['C'][0]:
            use = {'jacks': _('The plan opens every strength and cardio day with one minute of this.', 'تبدأ به الخطة لمدة دقيقة في كل أيام القوة والكارديو.'), 'march': _('On cardio day you march for one minute after each hard minute. Easy days open with it too.', 'في يوم الكارديو تمشي دقيقة بعد كل دقيقة صعبة، وبه تبدأ الأيام الخفيفة أيضاً.'), 'fold': _('It closes every strength day for one minute, and it is part of the easy day.', 'تنتهي به كل أيام القوة لمدة دقيقة، وهو جزء من اليوم الخفيف.')}.get(k, _('It is a one-minute effort on cardio day, followed by a minute of easy marching. Choose a challenging pace you can keep for the whole minute', 'هو مجهود مدته دقيقة في يوم الكارديو، يتبعه مشي خفيف لمدة دقيقة. اختر سرعة صعبة تستطيع الاستمرار عليها دقيقة كاملة') + ' ' + c('archila') + '.')
            srcs = ['archila']
        elif 'E' in inA: use = _('It is part of the easy day, for one minute at a calm pace.', 'هو جزء من اليوم الخفيف، لمدة دقيقة بإيقاع هادئ.'); srcs = ['who']
        else:
            names = _(' and ', ' و').join(SNAME[s][ar].split(_(',', '،'))[0] for s in inA)
            use = _(f'It is in {names}, for three rounds of 40 seconds with 20 seconds of rest. ', f'هو ضمن {names}، في ثلاث جولات مدة كل منها 40 ثانية مع راحة 20 ثانية. ') + (_('Hold only as long as your body stays straight.', 'اثبت ما دام جسمك مستقيماً فقط.') if k == 'plank' else _('Stop each round while you could still do one to three good reps', 'أنهِ كل جولة وأنت قادر على تكرار إلى ثلاثة تكرارات صحيحة') + ' ' + c('refalo') + '.')
            srcs = ['refalo']
        if k == 'push': srcs.append('kikuchi')
        if k == 'squat': srcs.append('wei')
        if k in ('cat', 'bug', 'hipf', 'fold', 'march'): use += ' ' + _('Move only as far as feels comfortable. A gentle stretch or light effort is fine, sharp pain is not. Skip the move if it bothers an old injury.', 'تحرّك فقط بقدر ما يريحك. الشد الخفيف أو الجهد البسيط طبيعي، أما الألم الحاد فلا. اترك التمرين إذا أزعج إصابة قديمة.')
        extra = {'push': _('In a small study, eight weeks of push-ups built about as much chest muscle as light bench pressing ', 'في دراسة صغيرة، ثمانية أسابيع من الضغط بنت عضلات الصدر بقدر البنش الخفيف تقريباً ') + c('kikuchi') + '.', 'squat': _('In another small study, six weeks of harder and harder bodyweight squats matched barbell squats for strength and muscle ', 'في دراسة صغيرة أخرى، ستة أسابيع من السكوات المتدرج بوزن الجسم ساوت السكوات بالبار في القوة والعضلات ') + c('wei') + '.'}.get(k, '')
        grp = next(z for z in groups if k in z[2]); near = [z for z in grp[2] if z != k][:4]
        body = f'''<main><section class="band"><div class="in"><div class="demo"><figure><canvas id="xC" role="img" aria-label="{q(g['d'][ar])}"></canvas><figcaption>{e(g['d'][ar])}</figcaption></figure>
<div><h2>{_('Muscles worked', 'العضلات العاملة')}</h2><p>{e(mus(k))}</p>{vb}<div class="row" style="margin-top:16px"><button id="xs" aria-pressed="false">{_('Slow motion', 'حركة بطيئة')}</button><a class="btn vid" id="xv" target="_blank" rel="noopener" href="https://www.youtube.com/watch?v={VID[x['lv'][g['v']][1]]}">{_('▶ Watch the video', '▶ شاهد الفيديو')}</a></div><p class="mut"><small>{_('Videos open on YouTube and need internet.', AR['Videos open on YouTube and need internet.'])}</small></p></div></div>
<div class="txt2" style="margin-top:36px"><h2>{_('Step by step', 'خطوة بخطوة')}</h2><ol>{''.join('<li>' + e(s) + '</li>' for s in steps)}</ol>
<h2>{_('Common mistakes', 'أخطاء شائعة')}</h2><ul><li>{e(_(x['w'], AR[x['w']]))}</li>{''.join('<li>' + e(z[ar]) + '</li>' for z in g['m'])}</ul>
<h2>{_('Easier and harder versions', 'نسخ أسهل وأصعب')}</h2><ul><li><b>{_('Easier:', 'أسهل:')}</b> {e(g['e'][ar])}</li><li><b>{_('Harder:', 'أصعب:')}</b> {e(g['h'][ar])}</li></ul>
<h2>{_('How to use it in your plan', 'كيف تستخدمه في خطتك')}</h2><p>{use} {extra}</p><p><a class="btn" href="../../">{_('Open today’s workout', 'افتح تمرين اليوم')}</a></p>
<h2>{_('Related exercises', 'تمارين مشابهة')}</h2><ul>{''.join(f'<li><a href="../{G[z]["slug"]}/">{e(cap(exname(z, l)))}</a></li>' for z in near)}</ul>{sources(srcs, l)}</div></div></section></main>'''
        ld = {'@type': 'HowTo', '@id': url(path, l) + '#howto', 'name': how, 'description': g['i'][ar], 'inLanguage': l, 'image': SITE + 'og.png', 'step': [{'@type': 'HowToStep', 'position': i + 1, 'text': s} for i, s in enumerate(steps)], 'author': {'@id': PERSON['@id']}, **({'tool': [{'@type': 'HowToTool', 'name': _('Dumbbells', 'دمبل')}]} if x.get('wt') else {})}
        page(path, l, T, D, how, e(g['i'][ar]), body, [ld], [('exercises/', NAMES['exercises/'][ar]), (path, cap(n))], f' data-where="exercise_page" data-ex="{k}"', name=cap(n))

    # ----- questions -----
    body = '<main><section class="band"><div class="in"><div class="txt2">' + ''.join(f'<h2>{e(f[ar])}</h2><p>{e(f[2 + ar])}</p>' + (f'<p class="src">{_("Source:", "المصدر:") if len(f[4]) == 1 else _("Sources:", "المصادر:")} ' + _(', ', '، ').join(cite(s, l) for s in f[4]) + '</p>' if f[4] else '') for f in FAQ) + sources(list(dict.fromkeys(sum((f[4] for f in FAQ), []))), l) + '</div></div></section></main>'
    ld = {'@type': 'FAQPage', '@id': url('faq/', l) + '#faq', 'inLanguage': l, 'mainEntity': [{'@type': 'Question', 'name': f[ar], 'acceptedAnswer': {'@type': 'Answer', 'text': f[2 + ar]}} for f in FAQ]}
    page('faq/', l, _('Home Workout Questions: Belly Fat, Results, Equipment | Fifteen at home', 'أسئلة عن التمارين المنزلية: دهون البطن والنتائج والأدوات | 15 دقيقة في البيت'), _('Clear answers about 15-minute home workouts: whether they work, how to lose belly fat, how heavy dumbbells should be, missed days and where your data is saved.', 'إجابات واضحة عن تمارين 15 دقيقة في البيت: هل تفيد، وكيف تنقص دهون البطن، وكم يكون وزن الدمبل، والأيام الفائتة، وأين تُحفظ بياناتك.'),
      _('Common questions about 15-minute home workouts', 'أسئلة شائعة عن تمارين 15 دقيقة في البيت'), _('Short answers, with the studies behind them.', 'إجابات قصيرة مع الدراسات التي تستند إليها.'), body, [ld], [('faq/', NAMES['faq/'][ar])], ' data-where="faq_page"')

    # ----- about -----
    body = f'''<main><section class="band"><div class="in"><div class="txt2">
<h2>{_('How the plans were designed', 'كيف صُممت الخطط')}</h2><p>{_('Each part follows published research where possible:', 'كل جزء يستند إلى أبحاث منشورة قدر الإمكان:')}</p><ul>
<li><b>{_('Cardio days', 'أيام الكارديو')}</b> {_('copy an 11-minute session that raised aerobic fitness by about 7% in six weeks', 'مأخوذة من جلسة مدتها 11 دقيقة رفعت اللياقة الهوائية نحو 7% في ستة أسابيع')} {c('archila')}.</li>
<li><b>{_('Strength days', 'أيام القوة')}</b> {_('use harder versions or heavier dumbbells over time, an approach that matched barbell training for squats', 'تعتمد على نسخ أصعب أو دمبل أثقل مع الوقت، وهي طريقة ساوت التدريب بالبار في السكوات')} {c('wei')} {_('and light bench pressing for push-ups', 'والبنش الخفيف في الضغط')} {c('kikuchi')}.</li>
<li><b>{_('Effort', 'الشدة')}</b> {_('stops one to three reps before failure', 'تتوقف قبل التعب التام بتكرار إلى ثلاثة تكرارات')} {c('refalo')}.</li>
<li><b>{_('Weight-loss advice', 'نصائح إنقاص الوزن')}</b> {_('follows trials on aerobic exercise', 'تستند إلى تجارب عن التمارين الهوائية')} {c('jayedi')} {_('and CDC guidance', 'وإرشادات مراكز مكافحة الأمراض الأمريكية')} {c('cdc', 'CDC')}.</li></ul>
<h2>{_('What to keep in mind', 'أمور يجب معرفتها')}</h2><p>{_('Many of these studies were small, and this exact weekly schedule has not been tested as a whole. The content has not been reviewed by a doctor or a certified trainer. It is general information for adults, not medical advice.', 'كثير من هذه الدراسات صغير، وهذا الجدول الأسبوعي نفسه لم يُختبر كاملاً. ولم يراجع المحتوى طبيب أو مدرب معتمد. وهو معلومات عامة للبالغين وليس نصيحة طبية.')}</p>
<h2>{_('How AI was used', 'كيف استُخدم الذكاء الاصطناعي')}</h2><p>{_('This application was built using AI assistance. While the logic and scaffolding were generated by AI, the architecture, prompt engineering, and final reviews were guided by a human.', 'بُني هذا التطبيق بمساعدة الذكاء الاصطناعي. فقد أنشأ الذكاء الاصطناعي المنطق والهيكل البرمجي، بينما وجّه إنسان تصميم البنية وصياغة الأوامر والمراجعات النهائية.')}</p>
<h2>{_('Your data', 'بياناتك')}</h2><p>{_('Your plan, weight, waist and workout history stay in your browser and are never sent to a server. Google Analytics counts visits and which features are used, such as starting a workout, without your body measurements.', 'خطتك ووزنك وخصرك وسجل تمارينك تبقى في متصفحك ولا تُرسل إلى أي خادم. ويحصي Google Analytics الزيارات والميزات المستخدمة، مثل بدء التمرين، دون قياسات جسمك.')}</p>
{sources(list(SRC), l)}</div></div></section></main>'''
    page('about/', l, _('About Fifteen at home: How the Workout Plans Were Designed', 'عن موقع 15 دقيقة في البيت: كيف صُممت خطط التمارين'), _('How the 15-minute workout plans were designed, every study used, what the plans can and cannot do, and how your data is handled.', 'كيف صُممت خطط تمارين 15 دقيقة، والدراسات المستخدمة، وما الذي تستطيع الخطط تقديمه وما لا تستطيع، وكيف نتعامل مع بياناتك.'),
      _('About Fifteen at home', 'عن موقع 15 دقيقة في البيت'), _('A free home workout site in English and Arabic, built on published studies.', 'موقع مجاني للتمارين المنزلية بالعربية والإنجليزية، مبني على دراسات منشورة.'), body, [{'@type': 'AboutPage', '@id': url('about/', l) + '#about', 'url': url('about/', l), 'name': _('About Fifteen at home', 'عن موقع 15 دقيقة في البيت'), 'inLanguage': l, 'mainEntity': {'@id': PERSON['@id']}}], [('about/', NAMES['about/'][ar])], ' data-where="about_page"')

build('en'); build('ar')
write('tools/lastmod.json', json.dumps(stamps, indent=1, sort_keys=True) + '\n')

# ---------- crawling files ----------
paths = [p[0] for p in PAGES if p[1] == 'en']
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + ''.join(
  f'<url><loc>{url(p, l)}</loc><lastmod>{stamps[("ar/" if l == "ar" else "") + p]["date"]}</lastmod>' + ''.join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{url(p, "ar" if h == "ar" else "en")}"/>' for h in ('en', 'ar', 'x-default')) + '</url>\n' for l in ('en', 'ar') for p in paths) + '</urlset>\n')
def section(l): return '\n'.join(f'- [{n}]({url(p, l)}): {d}' for p, pl, t, d, n in PAGES if pl == l)
write('llms.txt', f'''# Fifteen at home (15 دقيقة في البيت)

> A free website with 15-minute home workouts in English and Arabic. It builds a weekly plan for losing weight or building muscle, with dumbbells or no equipment, and includes animated exercise guides, a workout timer and progress tracking saved in the browser. Built by alioh.com (https://alioh.com). Last reviewed {REVIEWED}.

> موقع مجاني لتمارين منزلية مدتها 15 دقيقة بالعربية والإنجليزية. يبني خطة أسبوعية لإنقاص الوزن أو بناء العضلات، بالدمبل أو بدون أدوات، مع رسوم متحركة لكل تمرين ومؤقت ومتابعة للتقدّم محفوظة في المتصفح. إعداد alioh.com (https://alioh.com). آخر مراجعة {REVIEWED}.

Key facts:
- Lose-weight week: 3 strength days, 3 cardio days, 1 easy day. Build-muscle week: 4 strength days, 1 cardio day, 2 easy days. Both goals together: 4 strength days, 2 cardio days, 1 easy day.
- Strength sessions take 14 minutes, cardio 11 and easy days 5.
- You cannot choose where fat comes off. Belly fat falls as the whole body loses fat, mainly through food, walking and strength training.
- Many of the studies used were small, and this exact weekly schedule has not been tested as a whole. The content has not been reviewed by a doctor or a certified trainer.

Safety: {SAFETY['en']}

السلامة: {SAFETY['ar']}

## Pages in English

{section('en')}

## الصفحات بالعربية

{section('ar')}

## Sources

''' + '\n'.join(f'- [{v[0]}]({v[1]}): {v[2]}' for v in SRC.values()) + '\n')
B = '/fifteen-at-home/'
write('404.html', f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
{GA}
<title>Page not found | Fifteen at home</title>
<meta name="robots" content="noindex">
<link rel="icon" type="image/svg+xml" href="{B}logo.svg">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&family=IBM+Plex+Sans+Arabic:wght@400;600;700&display=swap">
<link rel="stylesheet" href="{B}assets/site.css?v={ver['assets/site.css']}">
</head><body style="padding:0">
<main class="band sky head" style="min-height:100vh"><div class="in"><div class="bar1"><a class="home" href="{B}">{LOGO}<span>Fifteen at home</span></a></div>
<h1>This page doesn't exist</h1><p class="lead">The link may be old or mistyped. Try one of these instead.</p>
<ul class="links"><li><a href="{B}">Today's workout</a></li><li><a href="{B}exercises/">All exercises</a></li><li><a href="{B}lose-weight/">Lose weight</a></li><li><a href="{B}build-muscle/">Build muscle</a></li></ul>
<div lang="ar" dir="rtl" style="font-family:'IBM Plex Sans Arabic',system-ui,sans-serif;margin-top:44px"><h2>هذه الصفحة غير موجودة</h2><p class="lead">قد يكون الرابط قديماً أو مكتوباً بشكل خاطئ. جرّب أحد هذه الروابط.</p>
<ul class="links"><li><a href="{B}ar/">تمرين اليوم</a></li><li><a href="{B}ar/exercises/">كل التمارين</a></li><li><a href="{B}ar/lose-weight/">إنقاص الوزن</a></li><li><a href="{B}ar/build-muscle/">بناء العضلات</a></li></ul></div></div></main>
</body></html>
''')
print(len(PAGES), 'pages built')
