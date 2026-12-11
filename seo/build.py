#!/usr/bin/env python3
"""Builds theglodoc.in into ./site-seo (and deploy-packages/glodoc-seo-deploy.zip).
Run from the project root:  python3 seo/build.py
Design system v3 (editorial, 11 Dec 2026): seo/design.css + seo/app.js. Page copy lives here and in
seo/pages_growth.py (brand partnerships, media kit + PDF, trust pages). Facts and figures come from data/site.json.
Needs Pillow, plus node + playwright for the media kit PDF and the social share image."""
import re, os, json, shutil, zipfile, datetime, html, hashlib, subprocess
from PIL import Image

ROOT = 'https://theglodoc.in'
TODAY = datetime.date.today().isoformat()
OUT = 'site-seo'
DATA = json.load(open('data/site.json', encoding='utf-8'))
ST = DATA['stats']
IG = DATA['instagramUrl']
YT = DATA['youtubeUrl']
EMAIL = DATA['email']
CONS = DATA['consultations']
FOL = ST.get('instagramFollowers', '')
OG_IMG = ROOT + '/images/og-dr-athmika-prakash-theglodoc.jpg'
esc = lambda s: html.escape(str(s), quote=True)

# ====================================================================== images
shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(OUT + '/images')
IMG = {}  # name -> (w, h, [widths])

def make_img(src, name, widths, quality=78, crop=None):
    """Writes /images/<name>.jpg (largest) and /images/<name>-<w>.webp for each width; records sizes."""
    im = Image.open(src).convert('RGB')
    if crop: im = im.crop(crop)
    W, H = im.size
    ws = sorted({min(w, W) for w in widths})
    im.save(f'{OUT}/images/{name}.jpg', quality=82, optimize=True, progressive=True)
    for w in ws:
        h = round(H * w / W)
        (im if w == W else im.resize((w, h), Image.LANCZOS)).save(f'{OUT}/images/{name}-{w}.webp', quality=quality, method=6)
    IMG[name] = (W, H, ws)

def picture(name, alt, sizes='100vw', eager=False, cls=''):
    W, H, ws = IMG[name]
    srcset = ', '.join(f'/images/{name}-{w}.webp {w}w' for w in ws)
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    return (f'<picture><source type="image/webp" srcset="{srcset}" sizes="{sizes}">'
            f'<img{c} src="/images/{name}.jpg" alt="{esc(alt)}" width="{W}" height="{H}" {load}></picture>')

# portrait (keeps the file names used in structured data and earlier links)
make_img('photos/portrait.jpg', 'dr-athmika-prakash-portrait', [480, 720, 980])
shutil.copy(f'{OUT}/images/dr-athmika-prakash-portrait-980.webp', f'{OUT}/images/dr-athmika-prakash-portrait.webp')
shutil.copy(f'{OUT}/images/dr-athmika-prakash-portrait-480.webp', f'{OUT}/images/dr-athmika-prakash-portrait-640.webp')
# stills from her own Reels (photos/stills/README.txt)
for n in ['portrait-close', 'white-coat', 'skin-closeup', 'coat-explain', 'consult-smile', 'coat-curls']:
    make_img(f'photos/stills/{n}.jpg', 'dr-athmika-' + n, [360, 540, 720])

VIDEOS = [  # YouTube Shorts: (id, title, slug, category key, category label)
 ('5NUlKnJgj9U', 'Gizele, Bigg Boss Malayalam 7', 'gizele-bigg-boss-malayalam-7', 'trending', 'Pop culture'),
 ('s0Oc1AWgpJc', 'Gizele Thakral, part 2', 'gizele-thakral-part-2', 'trending', 'Pop culture'),
 ('pfNJ9mEm_Ak', 'Health checks before marriage', 'health-checks-before-marriage', 'women', "Women's health"),
 ('lvnbt2G5gy8', 'Straw bottles and ageing', 'straw-bottles-and-ageing', 'skin', 'Skin and ageing'),
 ('AzWIMHtlgk0', 'Skin whitening treatment', 'skin-whitening-treatment', 'skin', 'Skin and ageing'),
]
for i, v in enumerate(VIDEOS, 1):
    make_img(f'thumbs/short-{i}.jpg', 'video-' + v[2], [320])
    shutil.copy(f'{OUT}/images/video-{v[2]}-{IMG["video-" + v[2]][2][0]}.webp', f'{OUT}/images/video-{v[2]}.webp')

for f in ['favicon.svg', 'favicon.png', 'apple-touch-icon.png', 'favicon.ico']:
    shutil.copy('icons/' + f, f'{OUT}/{f}')
# versioned favicon copies: browsers keep favicons for a long time
for a, b in [('favicon.svg', 'favicon-v2.svg'), ('favicon.png', 'favicon-v2.png'), ('favicon-32.png', 'favicon-32-v2.png'), ('apple-touch-icon.png', 'apple-touch-icon-v2.png')]:
    shutil.copy('icons/' + a, f'{OUT}/{b}')
for f in ['theglodoc-logo.png', 'theglodoc-logo-white.png', 'theglodoc-mark-512.png']:
    shutil.copy('icons/' + f, f'{OUT}/images/{f}')
for f in ['theglodoc-logo', 'theglodoc-logo-white']:
    shutil.copy(f'icons/{f}.png', f'{OUT}/images/{f}-v2.png')
    Image.open(f'icons/{f}.png').save(f'{OUT}/images/{f}-v2.webp', 'WEBP', quality=90, method=6)
Image.open('icons/theglodoc-mark-512.png').resize((128, 128), Image.LANCZOS).save(f'{OUT}/images/theglodoc-mark-128.webp', 'WEBP', quality=90, method=6)
shutil.copytree('fonts', OUT + '/fonts', dirs_exist_ok=True, ignore=shutil.ignore_patterns('README.txt'))
if os.path.isdir('brand-videos'):
    shutil.copytree('brand-videos', OUT + '/videos/brand', dirs_exist_ok=True)
    for f in os.listdir('brand-videos'):
        if f.endswith('.jpg'): Image.open('brand-videos/' + f).save(f'{OUT}/videos/brand/{f[:-4]}.webp', quality=80, method=6)
if os.path.isdir('brand-logos'):
    shutil.copytree('brand-logos', OUT + '/images/brands', dirs_exist_ok=True, ignore=shutil.ignore_patterns('.gitkeep'))
    for f in os.listdir('brand-logos'):
        if f.endswith('.png'): Image.open('brand-logos/' + f).save(f'{OUT}/images/brands/{f[:-4]}.webp', 'WEBP', quality=90, method=6)

def brand_slug(name):
    return re.sub(r'[^a-z0-9]+', '-', name.lower().split('(')[0]).strip('-')
def brand_logo(name, h=28):
    """<img> for brand-logos/<slug>.(svg|png|webp) (slug of the name before any bracket), else ''."""
    for ext in ('svg', 'png', 'webp'):
        if os.path.exists(f'brand-logos/{brand_slug(name)}.{ext}'):
            ext = 'webp' if ext == 'png' else ext
            w, hh = Image.open(f'brand-logos/{brand_slug(name)}.png').size if ext == 'webp' else (h * 4, h)
            return f'<img src="/images/brands/{brand_slug(name)}.{ext}" alt="{esc(name.split("(")[0].strip())}" width="{round(w * h / hh)}" height="{h}" loading="lazy" decoding="async">'
    return ''
def brand_marquee(names):
    """Slow endless row of brand logos (second copy hidden from screen readers; static when reduced motion is on)."""
    items = ''.join(f'<li title="{esc(x)}">{brand_logo(x) or f"<span class=bn>{esc(x)}</span>"}<span class="sr-only">{esc(x)}</span></li>' for x in names)
    return f'<div class="marquee"><div class="marquee-track"><ul class="brands">{items}</ul><ul class="brands" aria-hidden="true">{items}</ul></div></div>'
def logo_wall(names):
    return '<ul class="logo-wall">' + ''.join(f'<li>{brand_logo(x, 34) or f"<span class=bn>{esc(x)}</span>"}<span>{esc(x)}</span></li>' for x in names) + '</ul>'

# config.js: values from data/site.json that app.js writes into [data-site] elements
_cfg = {k: DATA[k] for k in ['instagramHandle', 'instagramUrl', 'youtubeUrl', 'youtubeHandle', 'consultations', 'email', 'ga4Id']}
_cfg.update(ST)
open(f'{OUT}/config.js', 'w', encoding='utf-8').write('/* Generated from data/site.json by seo/build.py. Edit data/site.json, not this file. */\nwindow.SITE = ' + json.dumps(_cfg, ensure_ascii=False, indent=2) + ';\n')
shutil.copy('seo/design.css', f'{OUT}/styles.css')
shutil.copy('seo/app.js', f'{OUT}/app.js')

# ====================================================================== shared pieces
ARR = '<span class="arr" aria-hidden="true">→</span>'
PLAY = '<span class="play" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M6 4l14 8-14 8z"/></svg></span>'
ICONS = {
 'women': '<circle cx="12" cy="8.5" r="5"/><path d="M12 13.5V21M8.5 18h7"/>',
 'gut': '<path d="M7 3v4a4 4 0 0 0 4 4h2a4 4 0 0 1 4 4v1a5 5 0 0 1-5 5H9"/><path d="M17 3v3"/>',
 'skin': '<path d="M12 3c3 4 6 7 6 11a6 6 0 0 1-12 0c0-4 3-7 6-11z"/>',
 'spark': '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/>',
 'screen': '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
 'pin': '<path d="M12 21s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/>',
 'ig': '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r=".6"/>',
 'yt': '<rect x="2.5" y="5" width="19" height="14" rx="4"/><path d="M10 9.3v5.4l4.6-2.7z"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 6.5l8.5 6.5 8.5-6.5"/>',
 'info': '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/>',
 'shield': '<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 'chat': '<path d="M4 5h16v11H9l-5 4z"/>',
 'brief': '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5h6v2M3 12h18"/>',
 'cap': '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2.5 9 2.5 12 0v-5"/>',
 'reel': '<rect x="3" y="3" width="18" height="18" rx="5"/><path d="M3 8.5h18M8 3l3 5.5M13.5 3l3 5.5M10 12v5l4.3-2.5z"/>',
 'users': '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 14c2 .8 3.5 2.8 3.5 6"/>',
}
def ico(n): return f'<svg viewBox="0 0 24 24" aria-hidden="true" stroke-linecap="round" stroke-linejoin="round">{ICONS[n]}</svg>'

NAV = [('/about/', 'About'), ('/health-education/', 'Health Education'),
       ('/videos/', 'Videos'), ('/brand-partnerships/', 'Partnerships'), ('/media-kit/', 'Media Kit'), ('/contact/', 'Contact')]

def header(active=''):
    cur = lambda h: ' aria-current="page"' if h == active else ''
    links = ''.join(f'<a href="{h}"{cur(h)}>{t}</a>' for h, t in NAV)
    mlinks = ''.join(f'<li><a href="{h}"{cur(h)}>{t}<small>0{i + 1}</small></a></li>' for i, (h, t) in enumerate(NAV))
    return (f'<a class="skip" href="#main">Skip to content</a>\n'
            f'<header class="site-head"><div class="wrap">'
            f'<a class="logo" href="/" aria-label="THEGLODOC home"><img src="/images/theglodoc-logo-v2.webp" alt="THEGLODOC" width="139" height="40"></a>'
            f'<nav class="nav-links" aria-label="Main">{links}</nav>'
            f'<div class="nav-cta"><a class="btn btn-sm" href="/brand-partnerships/">Paid Collabs</a>'
            f'<button class="menu-btn" type="button" aria-expanded="false" aria-controls="mobile-nav"><span class="mb-t">Menu</span><span class="bars" aria-hidden="true"><i></i><i></i></span></button></div>'
            f'</div></header>\n'
            f'<div class="mobile-nav" id="mobile-nav" aria-hidden="true" inert><nav aria-label="Mobile"><ul>{mlinks}</ul></nav>'
            f'<div class="m-foot"><a class="btn" href="/brand-partnerships/#enquiry">Book a Paid Collab {ARR}</a>'
            f'<div class="m-social"><a href="{IG}" data-site-href="instagramUrl" target="_blank" rel="noopener">Instagram</a><a href="{YT}" data-site-href="youtubeUrl" target="_blank" rel="noopener">YouTube</a><a href="mailto:{EMAIL}" data-site-mailto="email">Email</a></div></div></div>\n')

FOOT = f'''<footer class="site-foot on-dark"><div class="wrap">
<div class="foot-top">
<div class="foot-brand"><a class="logo" href="/" aria-label="THEGLODOC home"><img src="/images/theglodoc-logo-white-v2.webp" alt="THEGLODOC" width="153" height="44" loading="lazy"></a>
<p class="big">Ask the doctor. <em>Skip the jargon.</em></p>
<p>THEGLODOC is the health education and brand collaboration work of Dr. Athmika Prakash, a doctor and certified consultant medical cosmetologist in Kannur, Kerala.</p></div>
<div class="foot-cols">
<div><h2>Explore</h2><ul><li><a href="/about/">About</a></li><li><a href="/health-education/">Health education</a></li><li><a href="/videos/">Videos</a></li><li><a href="/contact/">Contact</a></li></ul></div>
<div><h2>Brands</h2><ul><li><a href="/brand-partnerships/">Brand partnerships</a></li><li><a href="/media-kit/">Media kit</a></li><li><a href="/brand-partnerships/#enquiry">Send a brief</a></li><li><a href="/editorial-policy/">Editorial policy</a></li></ul></div>
<div><h2>Connect</h2><ul><li><a href="{IG}" data-site-href="instagramUrl" target="_blank" rel="noopener">Instagram <span data-site="instagramHandle">{esc(DATA["instagramHandle"])}</span></a></li><li><a href="{YT}" data-site-href="youtubeUrl" target="_blank" rel="noopener">YouTube <span data-site="youtubeHandle">{esc(DATA["youtubeHandle"])}</span></a></li><li><a href="mailto:{EMAIL}" data-site-mailto="email">Email</a></li><li><a href="/privacy-policy/">Privacy policy</a></li><li><a href="/medical-disclaimer/">Medical disclaimer</a></li><li><a href="/terms/">Terms of use</a></li></ul></div>
</div></div>
<svg class="foot-word" viewBox="0 0 1000 190" aria-hidden="true" focusable="false"><text x="0" y="160" textLength="1000" lengthAdjust="spacingAndGlyphs">theglodoc</text></svg>
<div class="foot-fine"><span>What I share here is general health education. It is not a substitute for seeing a doctor. In an emergency, go to your nearest hospital.</span><span>© 2026 THEGLODOC · Dr. Athmika Prakash</span></div>
</div></footer>'''

PERSON_ID, ORG_ID, SITE_ID = ROOT + '/#person', ROOT + '/#organization', ROOT + '/#website'
person = {
 '@type': 'Person', '@id': PERSON_ID, 'name': 'Dr. Athmika Prakash', 'alternateName': ['Dr Athmika', 'Athmika Prakash'],
 'url': ROOT + '/about/', 'image': ROOT + '/images/dr-athmika-prakash-portrait.jpg',
 'jobTitle': 'Doctor, certified consultant medical cosmetologist and health educator',
 'description': f'Doctor (BHMS), certified consultant medical cosmetologist, health educator and content creator with {FOL} Instagram followers and {CONS} patient consultations.',
 'email': EMAIL, 'worksFor': {'@id': ORG_ID},
 'address': {'@type': 'PostalAddress', 'addressLocality': 'Kannur', 'addressRegion': 'Kerala', 'addressCountry': 'IN'},
 'knowsAbout': ["Women's health", 'Gut health', 'Hormonal health', 'Skin health', 'Hair health', 'Medical cosmetology', 'Health education'],
 'sameAs': [IG, YT],
 'hasCredential': [{'@type': 'EducationalOccupationalCredential', 'credentialCategory': 'degree', 'name': 'Bachelor of Homoeopathic Medicine and Surgery (BHMS)'},
                   {'@type': 'EducationalOccupationalCredential', 'credentialCategory': 'certificate', 'name': 'Fellowship in Medical Cosmetology (FMC)', 'recognizedBy': {'@type': 'Organization', 'name': 'ILAMED'}},
                   {'@type': 'EducationalOccupationalCredential', 'credentialCategory': 'certificate', 'name': 'Certified Consultant Medical Cosmetologist'}],
}
org = {'@type': 'Organization', '@id': ORG_ID, 'name': 'THEGLODOC', 'url': ROOT + '/', 'logo': ROOT + '/images/theglodoc-mark-512.png',
       'founder': {'@id': PERSON_ID}, 'email': EMAIL, 'sameAs': [IG, YT]}
website = {'@type': 'WebSite', '@id': SITE_ID, 'url': ROOT + '/', 'name': 'THEGLODOC', 'inLanguage': 'en-IN', 'publisher': {'@id': ORG_ID}}

def crumbs_ld(trail):
    return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': ROOT + u} for i, (n, u) in enumerate(trail)]}

FONT_CSS = ("@font-face{font-family:'Cormorant Garamond';font-style:normal;font-weight:300 700;font-display:swap;src:url(/fonts/cormorant-garamond-latin-var.woff2) format('woff2')}"
            "@font-face{font-family:'Cormorant Garamond';font-style:italic;font-weight:300 700;font-display:swap;src:url(/fonts/cormorant-garamond-italic-latin-var.woff2) format('woff2')}"
            "@font-face{font-family:'DM Sans';font-style:normal;font-weight:100 1000;font-display:swap;src:url(/fonts/dm-sans-latin-var.woff2) format('woff2')}")

def head(title, desc, path, ld, og_type='website', preload=''):
    assert len(title) <= 65, (len(title), title)
    assert 70 <= len(desc) <= 160, (len(desc), desc)
    url = ROOT + path
    graph = {'@context': 'https://schema.org', '@graph': ld}
    return f'''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#f8f4ec">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/svg+xml" href="/favicon-v2.svg">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32-v2.png">
<link rel="icon" type="image/png" sizes="64x64" href="/favicon-v2.png">
<link rel="apple-touch-icon" href="/apple-touch-icon-v2.png">
<meta property="og:site_name" content="THEGLODOC">
<meta property="og:locale" content="en_IN">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{OG_IMG}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Dr. Athmika Prakash, doctor and health educator, THEGLODOC">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{OG_IMG}">
<link rel="preload" as="font" type="font/woff2" href="/fonts/cormorant-garamond-latin-var.woff2" crossorigin>
<link rel="preload" as="font" type="font/woff2" href="/fonts/dm-sans-latin-var.woff2" crossorigin>
<style>{FONT_CSS}</style>
<link rel="stylesheet" href="/styles.css">
<script>document.documentElement.className+=" js";window.GLODOC_LIVE=true</script>
{preload}<script type="application/ld+json">{json.dumps(graph, ensure_ascii=False, separators=(',', ':'))}</script>
</head>
<body>
'''
TAIL = '\n<script src="/config.js"></script>\n<script src="/app.js" defer></script>\n</body>\n</html>\n'

DISC = (f'<div class="callout">{ico("info")}<p><strong>A quick note.</strong> This page is general health education. It isn\'t a diagnosis or personal medical advice, and it doesn\'t replace seeing a doctor. '
        'If you feel unwell or a symptom is worrying you, please get checked in person. In an emergency, go to the nearest hospital.</p></div>')

def crumbs(trail):
    items = ''.join((f'<li><a href="{u}">{esc(n)}</a></li>' if i < len(trail) - 1 else f'<li aria-current="page">{esc(n)}</li>') for i, (n, u) in enumerate(trail))
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{items}</ol></nav>'

def page_hero(h1, lede, trail, eyebrow='', media='', extra=''):
    ey = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ''
    copy = f'<div class="ph-copy">{crumbs(trail)}{ey}<h1>{h1}</h1><p class="lede">{lede}</p>{extra}</div>'
    if media:
        return f'<section class="page-hero"><div class="wrap ph-grid">{copy}<div class="ph-media" data-reveal>{media}</div></div></section>'
    return f'<section class="page-hero"><div class="wrap">{copy}</div></section>'

def webpage_ld(title, desc, path, kind='WebPage'):
    return {'@type': kind, '@id': ROOT + path + '#webpage', 'url': ROOT + path, 'name': title, 'description': desc,
            'isPartOf': {'@id': SITE_ID}, 'about': {'@id': PERSON_ID}, 'inLanguage': 'en-IN', 'dateModified': TODAY,
            'breadcrumb': {'@id': ROOT + path + '#breadcrumb'}}

def write(path, title, desc, hero, body, trail, kind='WebPage', extra=None, og_type='website', active=None, preload=''):
    ld = [website, org, person, webpage_ld(title, desc, path, kind)]
    bc = crumbs_ld(trail); bc['@id'] = ROOT + path + '#breadcrumb'; ld.append(bc)
    if extra: ld += extra
    nav_active = active if active is not None else path
    out = head(title, desc, path, ld, og_type, preload) + header(nav_active) + '<main id="main">\n' + hero + '\n' + body + '\n</main>\n' + FOOT + TAIL
    os.makedirs(OUT + path, exist_ok=True)
    open(OUT + path + 'index.html', 'w', encoding='utf-8').write(out)

def form(name, kind):
    """kind: contact (general) or quick (short brand enquiry). Field names are kept from earlier versions."""
    if kind == 'contact':
        top = ('<div class="f full"><label for="c-reason">What\'s this about?</label><select id="c-reason" name="reason" required>'
               '<option value="">Select one</option><option>A brand partnership</option>'
               '<option>Media or interview</option><option>Something else</option></select></div>')
        msg, ph, pid, btn = 'Your message', 'A few lines is plenty. Please leave out medical reports and health history.', 'c', 'Send message'
        ok = 'Thanks, your message is on its way. You will get a reply by email.'
        extra = ''
    else:
        top = ''
        extra = ('<div class="f"><label for="q-company">Brand or company</label><input id="q-company" name="company" type="text" autocomplete="organization" required></div>'
                 '<div class="f"><label for="q-type">What is it for?</label><select id="q-type" name="partnership_type" required><option value="">Select one</option>'
                 + ''.join(f'<option>{x}</option>' for x in ['Product education (skincare, haircare, wellness)', 'Health awareness campaign', 'Health education content', 'Podcast or interview', 'Event or talk', 'Something else']) +
                 '</select></div>')
        msg, ph, pid, btn = 'Tell me about the campaign', 'What you are promoting, who it is for, what you need and roughly when.', 'q', 'Send enquiry'
        ok = 'Thanks, your enquiry is in. You will hear back by email.'
    return f'''<form class="enq-form" name="{name}" method="POST" data-netlify="true" netlify-honeypot="bot-field" data-ok="{ok}">
<input type="hidden" name="form-name" value="{name}">
<p class="hp" aria-hidden="true"><label>Leave this empty <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
<div class="f"><label for="{pid}-name">Your name</label><input id="{pid}-name" name="name" type="text" autocomplete="name" required></div>
<div class="f"><label for="{pid}-email">Email</label><input id="{pid}-email" name="email" type="email" autocomplete="email" required></div>
{extra}{top}
<div class="f full"><label for="{pid}-msg">{msg}</label><textarea id="{pid}-msg" name="message" rows="5" required placeholder="{ph}"></textarea></div>
<div class="f full enq-actions"><button class="btn" type="submit">{btn} {ARR}</button><p class="enq-status" role="status" aria-live="polite"></p></div>
</form>'''

def vcard(v, feature=False, tag=True):
    vid, title, slug, ck, cl = v
    return (f'<a class="vcard{" feature" if feature else ""}" href="https://www.youtube.com/shorts/{vid}" target="_blank" rel="noopener" data-yt="{vid}" data-title="{esc(title)}" data-cat="{ck}">'
            f'<span class="frame">{picture("video-" + slug, "Video thumbnail: " + title, "(max-width:560px) 50vw, 260px")}{PLAY}'
            + (f'<span class="tag">{cl}</span>' if tag else '') + f'</span><span class="vt">{esc(title)}</span><span class="vs">YouTube Short · Watch</span></a>')

BV = DATA.get('brandVideos') or []
def work(b, lazy=True):
    return (f'<figure class="work" data-reveal><div class="frame" role="button" tabindex="0" aria-label="Play the {esc(b["brand"])} video: {esc(b["title"])}" '
            f'data-bvideo="/videos/brand/{b["slug"]}.mp4" data-poster="/videos/brand/{b["slug"]}.jpg" data-title="{esc(b["brand"])}: {esc(b["title"])}">'
            f'<picture><source type="image/webp" srcset="/videos/brand/{b["slug"]}.webp"><img src="/videos/brand/{b["slug"]}.jpg" alt="Still from the {esc(b["brand"])} video: {esc(b["title"])}" width="360" height="640" loading="lazy" decoding="async"></picture>'
            f'<span class="paid">Paid partnership</span>{PLAY}</div>'
            f'<figcaption><span class="who">{brand_logo(b["brand"], 18) or esc(b["brand"])}<span class="sr-only">{esc(b["brand"])}</span></span><span class="what">{esc(b["title"])}</span></figcaption></figure>')

TOPICS = [
 ('/womens-health/', 'women', "Women's Health", 'dr-athmika-coat-explain', 'Periods, PCOS, hormones and pregnancy myths. The questions people often feel too shy to ask.'),
 ('/gut-health/', 'gut', 'Gut & Everyday Health', 'dr-athmika-coat-curls', 'Bloating, acidity, routine blood tests and vitamin levels. The everyday stuff.'),
 ('/skin-and-hair/', 'skin', 'Skin & Hair', 'dr-athmika-skin-closeup', 'Pigmentation, hair fall, sunscreen, and the skincare trends you can safely ignore.'),
 ('/medical-cosmetology/', 'spark', 'Medical Cosmetology', 'dr-athmika-consult-smile', 'What a procedure actually involves, who it suits, and what to ask before you book.'),
]
TOPIC_ALT = {'dr-athmika-coat-explain': "Dr. Athmika Prakash in a white coat, speaking to camera in one of her health videos",
             'dr-athmika-coat-curls': 'Dr. Athmika Prakash smiling while explaining a health topic in a video',
             'dr-athmika-skin-closeup': 'Close-up of Dr. Athmika Prakash touching her cheek while explaining skincare',
             'dr-athmika-consult-smile': 'Dr. Athmika Prakash in a white coat, smiling, during a skincare explainer'}

def cta_split():
    return f'''<section class="section tight"><div class="wrap final">
<div class="cta-panel brand on-dark" data-reveal><div class="stack"><p class="kicker">For brands</p><h2>Have a campaign <em>in mind?</em></h2><p>Tell me what you are launching or raising awareness about. I will tell you honestly whether I am the right fit.</p></div>
<div class="cta-row"><a class="btn btn-light" href="/brand-partnerships/#enquiry">Send a brief {ARR}</a><a class="tlink" href="/media-kit/">See the media kit</a></div></div>
<div class="cta-panel patient" data-reveal style="--d:.1s"><div class="stack"><p class="kicker">Media kit</p><h2>Want the <em>details first?</em></h2><p>Formats, past brand work and how a collab runs, all in one PDF.</p></div>
<div class="cta-row"><a class="btn" href="/media-kit/theglodoc-media-kit.pdf">Download the media kit {ARR}</a><a class="tlink" href="/media-kit/">Or read it online</a></div></div>
</div></section>'''

# ====================================================================== HOME
h_title = 'Dr. Athmika Prakash | Doctor & Health Content Creator, Kerala'
h_desc = "Dr. Athmika Prakash is a doctor and medical cosmetologist in Kerala who explains skin, hair and women's health on Instagram, and works with brands."
fol_li = f'<li><strong data-site="instagramFollowers">{esc(FOL)}</strong><span>Instagram followers</span></li>' if FOL else ''
RING = ('<div class="ring" aria-hidden="true"><svg viewBox="0 0 120 120"><defs><path id="rp" d="M60,60 m-48,0 a48,48 0 1,1 96,0 a48,48 0 1,1 -96,0"/></defs>'
        '<text><textPath href="#rp" textLength="296" lengthAdjust="spacing">Kannur · Kerala · @the.glodoc ·</textPath></text></svg>'
        '<img src="/images/theglodoc-mark-128.webp" alt="" width="44" height="44"></div>')
hero = f'''<section class="hero" id="top"><div class="wrap hero-grid">
<div class="hero-copy">
<p class="eyebrow">Doctor · Medical cosmetologist · Kannur, Kerala</p>
<h1><span class="line">Hi, I'm</span> <span class="line"><em class="nm">Dr. Athmika.</em></span></h1>
<p class="lede">I'm a doctor and certified consultant medical cosmetologist. On Instagram, I talk about women's health, gut health, skin and hair the way I would with someone sitting across from me: plainly, and without the scare stories.</p>
<div class="cta-row"><a class="btn" href="/brand-partnerships/#enquiry">Book a Paid Collab {ARR}</a><a class="btn btn-ghost" href="/health-education/">See what I talk about</a></div>
<p class="hero-mk">Planning a campaign? <a class="link" href="/media-kit/theglodoc-media-kit.pdf">Grab the media kit (PDF)</a></p>
<ul class="cred-row">{fol_li}<li><strong class="bignum" data-site="consultations">{esc(CONS)}</strong><span>patient consultations</span></li><li><strong>BHMS · FMC</strong><span>Fellowship, ILAMED</span></li></ul>
</div>
<div class="hero-media">
<div class="frame arch">{picture('dr-athmika-prakash-portrait', 'Dr. Athmika Prakash, doctor and health content creator, in a sage blazer with a stethoscope', '(max-width:860px) 92vw, 520px', eager=True)}</div>
<a class="handle-tag" href="{IG}" data-site-href="instagramUrl" target="_blank" rel="noopener"><span class="dot">{ico("ig")}</span><span><span data-site="instagramHandle">{esc(DATA["instagramHandle"])}</span>{f'<small><span data-site="instagramFollowers">{esc(FOL)}</span> followers</small>' if FOL else ''}</span></a>
{RING}
</div>
</div></section>'''

_past = DATA.get('pastCollaborations') or []
brandstrip = (f'<section class="brandstrip" aria-label="Brands Dr. Athmika has worked with"><div class="wrap"><p class="label">Recent collaborations</p>{brand_marquee(_past)}</div></section>') if _past else ''

intro = f'''<section class="section" id="about"><div class="wrap intro-grid">
<div class="intro-media solo" data-reveal>
<div class="frame main">{picture('dr-athmika-portrait-close', 'Dr. Athmika Prakash smiling, wearing a sage blazer and a stethoscope', '(max-width:860px) 80vw, 520px')}</div>
</div>
<div class="intro-copy" data-reveal style="--d:.1s">
<p class="eyebrow">About me</p>
<h2>Nice to <em>meet you.</em></h2>
<p class="big">I want you to come away knowing three things: what's normal, what needs attention, and when it's time to see a doctor.</p>
<p>I'm a BHMS doctor in Kannur, Kerala, with a Fellowship in Medical Cosmetology. I've completed {esc(CONS)} patient consultations, online and in person, and I post short health videos on Instagram and YouTube as THEGLODOC.</p>
<ul class="quals">
<li><b>BHMS</b><span>Bachelor of Homoeopathic Medicine and Surgery</span></li>
<li><b>FMC</b><span>Fellowship in Medical Cosmetology, ILAMED</span></li>
<li><b>CCMC</b><span>Certified Consultant Medical Cosmetologist</span></li>
<li><b data-site="consultations">{esc(CONS)}</b><span>Patient consultations, online and in person</span></li>
</ul>
<div class="socials"><a class="chip-link" href="{IG}" data-site-href="instagramUrl" target="_blank" rel="noopener">{ico("ig")}Instagram <em data-site="instagramHandle">{esc(DATA["instagramHandle"])}</em></a><a class="chip-link" href="{YT}" data-site-href="youtubeUrl" target="_blank" rel="noopener">{ico("yt")}YouTube <em data-site="youtubeHandle">{esc(DATA["youtubeHandle"])}</em></a></div>
<a class="tlink" href="/about/">More about me {ARR}</a>
</div>
</div></section>'''

def topic_item(i, t):
    h, ic, name, img, d = t
    return (f'<a class="topic" href="{h}" data-reveal style="--d:{(i % 2) * .08}s"><span class="frame">{picture(img, TOPIC_ALT[img], "(max-width:860px) 86vw, 46vw")}</span>'
            f'<span class="meta"><span class="top"><span class="num">0{i + 1}</span><h3>{name}</h3></span><p>{d}</p><span class="tlink">Explore {ARR}</span></span></a>')
topics = f'''<section class="section bg-cream" id="topics"><div class="wrap">
<div class="shead-row"><div class="shead"><p class="eyebrow">What I talk about</p><h2>Four topics I <em>keep coming back to.</em></h2><p class="lede">No miracle fixes and no guaranteed results. Just enough understanding to make a sensible decision, or to know when to get checked.</p></div>
<a class="btn btn-ghost" href="/health-education/">Browse all topics {ARR}</a></div>
<div class="topics">{''.join(topic_item(i, t) for i, t in enumerate(TOPICS))}</div>
</div></section>'''

videos = f'''<section class="section" id="videos"><div class="wrap">
<div class="shead-row"><div class="shead"><p class="eyebrow">Watch</p><h2>Recent <em>videos.</em></h2><p class="lede">A few Shorts from my YouTube channel, if you want a feel for how I explain things.</p></div>
<a class="btn btn-ghost" href="/videos/">All videos {ARR}</a></div>
<div class="vgrid scroller">{''.join(vcard(v) for v in VIDEOS)}</div>
</div></section>'''

FORMATS_SHORT = ['Product Reels I script and present', 'Ingredient and routine explainers', 'Health awareness campaigns', 'Short education series',
                 'Launch Stories with links', 'Podcasts, Lives and interviews', 'Talks and events']
partner = f'''<section class="section bg-forest on-dark partner" id="partnerships"><div class="wrap partner-grid">
<div class="partner-copy" data-reveal>
<p class="eyebrow">For brands</p>
<h2>Collabs I'd put <em>my name to.</em></h2>
<p class="lede">When I talk about a sunscreen or a supplement, I talk about it the way I would with a patient: what's in it, who it's for, and who should skip it. People can tell when a doctor means it.</p>
<ol class="formats">{''.join(f'<li>{x}</li>' for x in FORMATS_SHORT)}</ol>
<div class="cta-row"><a class="btn btn-light" href="/brand-partnerships/">How collabs work {ARR}</a><a class="btn btn-line-light" href="/media-kit/">See the media kit</a></div>
<p class="small" style="color:var(--on-dark-muted)">Every paid post is checked for accuracy and carries a paid-partnership label. No exceptions.</p>
</div>
<div class="showcase">{''.join(work(b) for b in BV[:4])}</div>
</div></section>'''


GAL = DATA.get('instagramGallery') or []
for i, g in enumerate(GAL):
    make_img(g['image'], f'ig-{i + 1}', [320])
ig_tiles = ''.join(f'<a class="ig-tile" href="{esc(g.get("url") or IG)}" target="_blank" rel="noopener" data-reveal style="--d:{i * .05:.2f}s">{picture(f"ig-{i + 1}", "Instagram Reel: " + g["caption"], "(max-width:560px) 33vw, 200px")}<span class="reel">{ico("reel")}</span><span class="cap">{esc(g["caption"])}</span></a>' for i, g in enumerate(GAL))
instagram = f'''<section class="section bg-cream" id="instagram"><div class="wrap">
<div class="ig-head"><div class="stack" style="gap:14px"><p class="eyebrow">Where I post most</p><p class="ig-handle"><a href="{IG}" data-site-href="instagramUrl" target="_blank" rel="noopener">@the.<em>glodoc</em></a></p></div>
<div class="ig-meta">{f'<p class="count"><span data-site="instagramFollowers">{esc(FOL)}</span><small>followers on Instagram</small></p>' if FOL else ''}<a class="btn" href="{IG}" data-site-href="instagramUrl" target="_blank" rel="noopener">Follow on Instagram {ARR}</a><a class="tlink" href="/brand-partnerships/">Collaborate with me {ARR}</a></div></div>
<div class="ig-grid">{ig_tiles}</div>
</div></section>''' if GAL else ''

FAQS = [('I work for a brand. How do we get started?', 'Send a brief through the <a class="link" href="/brand-partnerships/#enquiry">partnership form</a>, or start with the <a class="link" href="/media-kit/">media kit</a> if you want the details first. Every paid post is labelled, and I don\'t promote prescription medicines or medical devices.'),
        ('What kind of brands do you work with?', 'Mostly skincare, haircare, wellness and healthcare. Over-the-counter supplements are considered case by case, with every claim checked against the label. So far I have worked with Purplle (Dermdoc), Coforest, Wrrens, HK Vitals and Nutriwave.'),
        ('Is what you post medical advice?', "No, it's general health education. A video can't diagnose or treat anyone, so if something is worrying you, please see a doctor in person."),
        ('What are your qualifications?', 'BHMS (Bachelor of Homoeopathic Medicine and Surgery), a Fellowship in Medical Cosmetology (FMC) from ILAMED, and certification as a consultant medical cosmetologist.'),
        ('What do you post about?', "Women's health, gut and everyday health, skin and hair, and medical cosmetology. New videos go up on Instagram and YouTube.")]
def faq_list(items):
    return '<div class="faq-list">' + ''.join(f'<details class="faq"><summary>{q}<span class="pm" aria-hidden="true"></span></summary><div class="ans"><p>{a}</p></div></details>' for q, a in items) + '</div>'
faq = f'''<section class="section" id="faq"><div class="wrap faq-grid">
<div class="shead" data-reveal><p class="eyebrow">FAQ</p><h2>Questions I <em>get asked.</em></h2><p class="lede">Didn't find yours? <a class="link" href="/contact/">Send me a message</a>.</p></div>
<div data-reveal style="--d:.1s">{faq_list(FAQS)}</div>
</div></section>'''

home_ld = [website, org, person, {'@type': 'ProfilePage', '@id': ROOT + '/#webpage', 'url': ROOT + '/', 'name': h_title, 'description': h_desc, 'inLanguage': 'en-IN',
           'isPartOf': {'@id': SITE_ID}, 'mainEntity': {'@id': PERSON_ID}, 'dateModified': TODAY},
           {'@type': 'FAQPage', '@id': ROOT + '/#faq', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a)}} for q, a in FAQS]}]
W0 = IMG['dr-athmika-prakash-portrait'][2]
preload = (f'<link rel="preload" as="image" type="image/webp" imagesrcset="{", ".join(f"/images/dr-athmika-prakash-portrait-{w}.webp {w}w" for w in W0)}" '
           'imagesizes="(max-width:860px) 92vw, 520px" fetchpriority="high">\n')
home = (head(h_title, h_desc, '/', home_ld, preload=preload) + header('/') + '<main id="main">\n'
        + '\n'.join([hero, brandstrip, partner, intro, topics, videos, instagram, faq, cta_split()]) + '\n</main>\n' + FOOT + TAIL)
open(OUT + '/index.html', 'w', encoding='utf-8').write(home)

# ====================================================================== ABOUT
t = [('Home', '/'), ('About', '/about/')]
about_hero = page_hero('The person behind <em>THEGLODOC.</em>',
    "I'm Dr. Athmika Prakash: a doctor, a certified consultant medical cosmetologist and, these days, a health content creator too. I live and work in Kannur, Kerala.", t, 'About',
    f'<div class="frame arch">{picture("dr-athmika-prakash-portrait", "Portrait of Dr. Athmika Prakash wearing a stethoscope", "(max-width:860px) 92vw, 420px", eager=True)}</div>',
    f'<div class="ph-stats">{f"<span class=pill><b data-site=instagramFollowers>{esc(FOL)}</b> Instagram followers</span>" if FOL else ""}<span class="pill"><b>{esc(CONS)}</b> consultations</span><span class="pill"><b>BHMS · FMC</b></span></div>')
about_body = f'''<section class="section"><div class="wrap split center">
<div class="intro-media solo" data-reveal><div class="frame main">{picture('dr-athmika-portrait-close', 'Dr. Athmika Prakash smiling, wearing a sage blazer and a stethoscope', '(max-width:860px) 80vw, 520px')}</div></div>
<div class="stack" data-reveal style="--d:.1s"><p class="eyebrow">My story</p><h2>Why I explain things <em>on camera.</em></h2>
<p class="big serif" style="font-size:clamp(23px,2.1vw,29px);line-height:1.35;color:var(--charcoal)">THEGLODOC is where I put the explanations I'd want someone to give my own family: short, honest, and free of scare tactics.</p>
<p>I focus on the things people actually wonder about. Periods and hormones. Digestion and routine blood tests. Skin and hair. What a cosmetic procedure really involves, and whether it's worth it.</p>
<p>My {esc(CONS)} patient consultations, online and in person, shape how I explain all of it. I would rather tell you what's common, what isn't and when to see a doctor than sell you a quick fix.</p>
<div class="socials"><a class="chip-link" href="{IG}" data-site-href="instagramUrl" target="_blank" rel="noopener">{ico("ig")}Instagram <em data-site="instagramHandle">{esc(DATA["instagramHandle"])}</em></a><a class="chip-link" href="{YT}" data-site-href="youtubeUrl" target="_blank" rel="noopener">{ico("yt")}YouTube <em data-site="youtubeHandle">{esc(DATA["youtubeHandle"])}</em></a></div>
</div></div></section>
<section class="section bg-white"><div class="wrap split">
<div class="shead" data-reveal><p class="eyebrow">Qualifications</p><h2>My training, <em>in plain terms.</em></h2><p class="lede">Listed exactly as I hold them. Nothing rounded up.</p></div>
<div data-reveal style="--d:.1s"><ul class="quals">
<li><b>BHMS</b><span>Bachelor of Homoeopathic Medicine and Surgery</span></li>
<li><b>FMC</b><span>Fellowship in Medical Cosmetology, ILAMED</span></li>
<li><b>CCMC</b><span>Certified Consultant Medical Cosmetologist</span></li>
<li><b>{esc(CONS)}</b><span>Patient consultations completed, online and in person</span></li>
<li><b>Creator</b><span>Health educator on <a class="link" href="{IG}" target="_blank" rel="noopener" data-site-href="instagramUrl">Instagram</a>{f' (<span data-site="instagramFollowers">{esc(FOL)}</span> followers)' if FOL else ''} and <a class="link" href="{YT}" target="_blank" rel="noopener" data-site-href="youtubeUrl">YouTube</a></span></li>
</ul></div></div></section>
<section class="section bg-cream"><div class="wrap">
<div class="shead-row"><div class="shead"><p class="eyebrow">What I cover</p><h2>What you'll find <em>on my channels.</em></h2></div><a class="btn btn-ghost" href="/health-education/">Start reading {ARR}</a></div>
<div class="topic-cards">{''.join(f'<a class="tcard" href="{h}" data-reveal style="--d:{i * .06:.2f}s"><span class="frame">{picture(img, TOPIC_ALT[img], "(max-width:560px) 45vw, 280px")}</span><h3>{n}</h3><p>{d}</p></a>' for i, (h, ic, n, img, d) in enumerate(TOPICS))}</div>
</div></section>
<section class="section"><div class="wrap split">
<div class="shead" data-reveal><p class="eyebrow">How I work</p><h2>A few rules <em>I stick to.</em></h2></div>
<ul class="ticks" data-reveal style="--d:.1s"><li>I explain health in general terms. A video can't diagnose you or stand in for a check-up.</li><li>I don't promise results, and I don't do shock headlines.</li><li>Paid partnerships are checked for accuracy and always labelled.</li><li>I don't endorse prescription medicines or medical devices.</li><li>The full detail is in my <a class="link" href="/editorial-policy/">editorial policy</a> and <a class="link" href="/medical-disclaimer/">medical disclaimer</a>.</li></ul>
</div></section>
{cta_split()}'''
write('/about/', 'About Dr. Athmika Prakash | Doctor & Health Educator, Kerala',
      'Dr. Athmika Prakash (BHMS, FMC) is a doctor, medical cosmetologist and health content creator in Kannur, Kerala. Her training, her story and how she works.',
      about_hero, about_body, t, kind='ProfilePage')

# ====================================================================== HEALTH EDUCATION HUB
t = [('Home', '/'), ('Health education', '/health-education/')]
he_hero = page_hero('Health questions, <em>answered plainly.</em>', "Women's health, gut and everyday health, skin and hair, and medical cosmetology. Pick a topic to see what I cover, or skip straight to the videos.", t, 'Health education')
he_body = f'''<section class="section tight"><div class="wrap">
<div class="topics">{''.join(topic_item(i, x) for i, x in enumerate(TOPICS))}</div>
</div></section>
<section class="section bg-cream"><div class="wrap">
<div class="shead-row"><div class="shead"><p class="eyebrow">Watch</p><h2>Prefer to <em>watch?</em></h2></div><a class="btn btn-ghost" href="/videos/">All videos {ARR}</a></div>
<div class="vgrid scroller">{''.join(vcard(v) for v in VIDEOS)}</div></div></section>
<section class="section tight"><div class="wrap narrow">{DISC}</div></section>
{cta_split()}'''
write('/health-education/', "Health Education: Women's, Gut, Skin & Hair | Dr. Athmika",
      "Plain-language health education from Dr. Athmika Prakash on women's health, gut health, skin and hair, and medical cosmetology, with short videos.",
      he_hero, he_body, t, kind='CollectionPage')

# ====================================================================== TOPIC PAGES
def topic(path, title, desc, name, h1, lede, img, intro, questions, vsel, related):
    tr = [('Home', '/'), ('Health education', '/health-education/'), (name, path)]
    hero = page_hero(h1, lede, tr, 'Health education',
                     f'<div class="frame">{picture(img, TOPIC_ALT[img], "(max-width:860px) 92vw, 420px", eager=True)}</div>')
    qs = ''.join(f'<li>{q}</li>' for q in questions)
    rel_cards = ''.join(f'<a class="tcard" href="{h}"><span class="frame">{picture(im, TOPIC_ALT[im], "(max-width:560px) 45vw, 280px")}</span><h3>{n}</h3><p>{d}</p></a>'
                        for h, ic, n, im, d in TOPICS if h in [r[0] for r in related])
    vids = ''.join(vcard(v, tag=False) for v in VIDEOS if v[0] in (vsel or []))
    toc = [('overview', 'Overview'), ('questions', 'Questions')] + ([('watch', 'Watch')] if vids else []) + [('next', 'Keep going')]
    body = f'''<section class="section tight"><div class="wrap article">
<aside class="toc" aria-label="On this page"><p class="t">On this page</p><ol>{''.join(f'<li><a href="#{a}">{b}</a></li>' for a, b in toc)}</ol></aside>
<article class="prose">
<div class="byline"><img src="/images/dr-athmika-prakash-portrait-480.webp" alt="" width="48" height="48" loading="lazy"><span><strong>Dr. Athmika Prakash</strong>BHMS, FMC · Certified Consultant Medical Cosmetologist</span></div>
<h2 id="overview">Overview</h2>
{intro}
<h2 id="questions">What I'll answer here</h2>
<ol class="qlist">{qs}</ol>
<p>Full answers to these are on the way, and I review each one myself before it goes up. Until then, you'll find shorter takes on <a href="{IG}" target="_blank" rel="noopener" data-site-href="instagramUrl">my Instagram</a> and on <a href="/videos/">the videos page</a>.</p>
{f'<h2 id="watch">Watch</h2><div class="vlib">{vids}</div>' if vids else ''}
<h2 id="next">Keep going</h2>
<p>There's more on <a href="/videos/">the videos page</a>, or try one of the related topics below.</p>
{DISC}
</article></div></section>
<section class="section bg-cream"><div class="wrap">
<div class="shead-row"><div class="shead"><p class="eyebrow">Related</p><h2>You might <em>also like.</em></h2></div><a class="btn btn-ghost" href="/health-education/">All topics {ARR}</a></div>
<div class="topic-cards">{rel_cards}<a class="card" href="/videos/"><span class="ix">{ico("reel")}</span><h3>Health videos</h3><p>Quick explainers from Instagram and YouTube.</p><span class="tlink">Watch {ARR}</span></a></div>
</div></section>'''
    write(path, title, desc, hero, body, tr, kind='CollectionPage', active='/health-education/')

topic('/womens-health/', "Women's Health Education: Periods, PCOS, Hormones | Dr. Athmika",
      "Periods, PCOS, hormones, health checks before marriage and pregnancy myths, explained in plain language by Dr. Athmika Prakash, a doctor in Kerala.",
      "Women's health", "Women's health, <em>without the awkwardness.</em>", 'Periods, hormones, check-ups and pregnancy myths, talked about openly.', 'dr-athmika-coat-explain',
      "<p class=\"lead\">A lot of women's health questions never get asked, because they feel embarrassing or too small to bother a doctor with.</p><p>They aren't. Here I go through the common ones in plain language: what is usually normal, what is worth getting checked, and when you shouldn't wait.</p>",
      ['What are the common causes of irregular periods?', 'What is PCOS, and how is it different from PCOD?', 'What are the signs of a hormonal imbalance?', 'Which health checks are worth doing before marriage?', 'What are the common myths about pregnancy?', "What should a routine women's health checkup include?"],
      ['pfNJ9mEm_Ak'], [('/gut-health/', 'Gut and everyday health'), ('/skin-and-hair/', 'Skin and hair'), ('/videos/', 'Health videos')])
topic('/gut-health/', 'Gut Health & Everyday Health Education | Dr. Athmika Prakash',
      'Bloating, acidity, vitamin D and B12, thyroid symptoms and routine blood tests, explained simply by Dr. Athmika Prakash, a doctor and health educator.',
      'Gut and everyday health', 'Gut and everyday health, <em>minus the jargon.</em>', 'Digestion, routine tests, vitamins and thyroid, in everyday words.', 'dr-athmika-coat-curls',
      '<p class="lead">Bloating after every meal. Feeling tired all the time. A blood report you can\'t make sense of.</p><p>These are everyday problems, and they deserve straight answers. This section covers digestion, the routine tests people are often unsure about, and common worries like vitamin deficiencies and thyroid symptoms.</p>',
      ['What does gut health mean, and why does it matter?', 'What are the common causes of bloating and acidity?', 'What are the signs of vitamin D and B12 deficiency?', 'What are the common symptoms of thyroid problems?', 'Which routine health tests are worth doing, and how often?', 'What lifestyle habits affect digestion and energy?'],
      None, [('/womens-health/', "Women's health"), ('/skin-and-hair/', 'Skin and hair'), ('/videos/', 'Health videos')])
topic('/skin-and-hair/', 'Skin & Hair Education: Pigmentation, Hair Fall | Dr. Athmika',
      'Pigmentation, hair fall, sunscreen and skin whitening myths, explained by Dr. Athmika Prakash, a certified consultant medical cosmetologist in Kerala.',
      'Skin and hair', 'Skin and hair, <em>myths sorted out.</em>', "What helps, what's hype, and when to see a doctor.", 'dr-athmika-skin-closeup',
      '<p class="lead">There is always a new skincare trend, and most of them are not worth your money.</p><p>As a certified consultant medical cosmetologist, I try to separate what has evidence behind it from what doesn\'t, and to tell you honestly when a skin or hair problem needs a doctor rather than another product.</p>',
      ['Why does skin pigmentation happen?', 'What are the common causes of hair fall?', 'Do skin whitening treatments really work, and are they safe?', 'What is a sensible, simple skincare routine?', 'When should a skin or hair concern be seen by a doctor?', 'How do everyday habits affect skin and hair?'],
      ['AzWIMHtlgk0', 'lvnbt2G5gy8'], [('/medical-cosmetology/', 'Medical cosmetology'), ('/womens-health/', "Women's health"), ('/videos/', 'Health videos')])
topic('/medical-cosmetology/', 'Medical Cosmetology Explained | Dr. Athmika Prakash, Kerala',
      'What medical cosmetology procedures involve, who they suit, the risks and the questions to ask first. By Dr. Athmika Prakash, medical cosmetologist in Kerala.',
      'Medical cosmetology', 'Medical cosmetology, <em>honestly.</em>', 'Before you book anything, here is what to know.', 'dr-athmika-consult-smile',
      "<p class=\"lead\">Medical cosmetology means skin and hair procedures done by trained doctors. It is not the same as a salon treatment.</p><p>I explain what a procedure involves and who it tends to suit. Everyone's skin and hair are different, so whether something is right for you can only be decided after a proper assessment, and no result is ever guaranteed.</p>",
      ['What is medical cosmetology, and how is it different from a salon treatment?', 'How do I know whether a procedure suits my skin or hair?', 'What questions should I ask before any procedure?', 'What are the risks and recovery for common procedures?', 'How do I choose a qualified practitioner?'],
      None, [('/skin-and-hair/', 'Skin and hair'), ('/videos/', 'Health videos'), ('/womens-health/', "Women's health")])

# ====================================================================== VIDEOS
t = [('Home', '/'), ('Videos', '/videos/')]
v_hero = page_hero('Short videos, <em>straight answers.</em>', "Quick takes on everyday health, women's health and skin, plus the brand collaborations I've done, all in one place.", t, 'Videos',
                   media='<div class="fan" aria-hidden="true">' + ''.join(f'<span class="frame">{picture("video-" + VIDEOS[i][2], "", "200px")}</span>' for i in (2, 0, 4)) + '</div>',
                   extra=f'<div class="cta-row"><a class="btn" href="{YT}" data-site-href="youtubeUrl" target="_blank" rel="noopener">Subscribe on YouTube {ARR}</a><a class="btn btn-ghost" href="{IG}" data-site-href="instagramUrl" target="_blank" rel="noopener">Follow on Instagram</a></div>')
cats = []
for v in VIDEOS:
    if (v[3], v[4]) not in cats: cats.append((v[3], v[4]))
v_body = f'''<section class="section tight"><div class="wrap">
<div class="filters" role="group" aria-label="Filter videos"><button type="button" data-f="all" aria-pressed="true">All</button>{''.join(f'<button type="button" data-f="{k}" aria-pressed="false">{l}</button>' for k, l in cats)}</div>
<div class="vlib">{''.join(vcard(v) for v in VIDEOS)}</div>
<p class="small" style="margin-top:28px">Videos play here in YouTube's privacy-enhanced mode. You can also watch every one of them on <a class="link" href="{YT}" target="_blank" rel="noopener" data-site-href="youtubeUrl">YouTube</a>.</p>
</div></section>
{f"""<section class="section bg-forest on-dark" id="brand-videos"><div class="wrap">
<div class="shead-row"><div class="shead"><p class="eyebrow">Brand collaborations</p><h2>Brand videos, <em>done my way.</em></h2><p class="lede">Recent paid collaborations. Each one is labelled as a paid partnership, and every claim was checked before it went live.</p></div>
<a class="btn btn-light" href="/brand-partnerships/">Collaborate with me {ARR}</a></div>
<div class="works-row">{''.join(work(b) for b in BV)}</div></div></section>""" if BV else ''}
{cta_split()}'''
write('/videos/', 'Health Videos & YouTube Shorts | Dr. Athmika Prakash',
      "Short health videos by Dr. Athmika Prakash on women's health, pre-marriage health checks, skin and ageing, plus her labelled brand collaborations.",
      v_hero, v_body, t, kind='CollectionPage')

# ====================================================================== GROWTH PAGES (brand partnerships, media kit, trust pages)
exec(open('seo/pages_growth.py', encoding='utf-8').read())

# ====================================================================== CONTACT
t = [('Home', '/'), ('Contact', '/contact/')]
ct_hero = page_hero('Let\'s <em>talk.</em>', 'Brand, agency, journalist, or just curious? Pick what your message is about and the right form will show up.', t, 'Contact')
ct_body = f'''<section class="section tight"><div class="wrap contact-grid">
<div class="c-paths">
<fieldset class="paths" data-paths><legend class="eyebrow">What is this about?</legend>
<label class="pathcard"><input type="radio" name="path" value="brand"><span><strong>Brand collaboration</strong><small>A paid collab, campaign, event or talk.</small></span></label>
<label class="pathcard"><input type="radio" name="path" value="general"><span><strong>Something else</strong><small>Press, interviews or anything else.</small></span></label>
</fieldset>
</div>
<ul class="kv c-info">
<li><b>Email</b><a class="link" href="mailto:{EMAIL}" data-site="email" data-site-mailto="email">{EMAIL}</a></li>
<li><b>Instagram</b><a class="link" href="{IG}" target="_blank" rel="noopener" data-site-href="instagramUrl"><span data-site="instagramHandle">{esc(DATA["instagramHandle"])}</span></a></li>
<li><b>YouTube</b><a class="link" href="{YT}" target="_blank" rel="noopener" data-site-href="youtubeUrl"><span data-site="youtubeHandle">{esc(DATA["youtubeHandle"])}</span></a></li>
<li><b>Based in</b><span>{esc(DATA["basedIn"])}</span></li>
</ul>
<div class="c-forms">
<div data-pane="contact"><div class="stack" style="margin-bottom:24px"><h2 style="font-size:clamp(32px,3vw,44px)">Drop me <em>a line.</em></h2><p>You'll get a reply by email. Please don't send medical reports or health history here, and if it's an emergency, go to the nearest hospital.</p></div>{form('contact', 'contact')}</div>
<div data-pane="brand" hidden><div class="stack" style="margin-bottom:24px"><h2 style="font-size:clamp(32px,3vw,44px)">What are you <em>working on?</em></h2><p>A few lines is enough to start. If you already have deliverables, dates and a budget, the <a class="link" href="/brand-partnerships/#enquiry">full brief form</a> is quicker. Or look through the <a class="link" href="/media-kit/">media kit</a> first.</p></div>{form('partnership-quick', 'quick')}</div>
</div>
</div></section>'''
write('/contact/', 'Contact Dr. Athmika Prakash | Brand Collabs & Media',
      'Get in touch with Dr. Athmika Prakash (THEGLODOC) about a brand collaboration, a health campaign, an interview or anything else, by email or form.',
      ct_hero, ct_body, t, kind='ContactPage')

# ====================================================================== 404
nf = head('Page not found | THEGLODOC', 'The page you are looking for could not be found. Go back to the THEGLODOC homepage for Dr. Athmika Prakash.', '/404.html',
          [website]).replace('index, follow, max-image-preview:large', 'noindex, follow')
nf = re.sub(r'<link rel="canonical"[^>]*>\n', '', nf)
nf += header() + f'''<main id="main"><section class="page-hero" style="min-height:70vh"><div class="wrap"><div class="ph-copy"><p class="eyebrow">Error 404</p><h1>Hmm, <em>that page isn't here.</em></h1><p class="lede">It may have moved, or the link might be broken.</p>
<div class="cta-row"><a class="btn" href="/">Back to the homepage {ARR}</a><a class="btn btn-ghost" href="/health-education/">Browse health topics</a></div></div></div></section></main>''' + FOOT + TAIL
open(OUT + '/404.html', 'w', encoding='utf-8').write(nf)

# ====================================================================== robots / sitemap / headers / redirects
pages = ['/', '/about/', '/health-education/', '/womens-health/', '/gut-health/', '/skin-and-hair/', '/medical-cosmetology/', '/videos/', '/brand-partnerships/', '/media-kit/', '/contact/',
         '/editorial-policy/', '/medical-disclaimer/', '/privacy-policy/', '/terms/']
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in pages:
    sm += f'  <url>\n    <loc>{ROOT}{u}</loc>\n    <lastmod>{TODAY}</lastmod>\n  </url>\n'
open(OUT + '/sitemap.xml', 'w').write(sm + '</urlset>\n')
open(OUT + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {ROOT}/sitemap.xml\n')
open(OUT + '/_headers', 'w').write('''/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: SAMEORIGIN
  Permissions-Policy: camera=(), microphone=(), geolocation=()
/images/*
  Cache-Control: public, max-age=2592000
/fonts/*
  Cache-Control: public, max-age=31536000, immutable
/favicon.*
  Cache-Control: public, max-age=2592000
/media-kit/*.pdf
  Cache-Control: public, max-age=86400
''')
open(OUT + '/_redirects', 'w').write('/index.html  /  301\n/home  /  301\n/partnerships  /brand-partnerships/  301\n/partnerships/  /brand-partnerships/  301\n/collaborations/  /brand-partnerships/  301\n/mediakit/  /media-kit/  301\n/consultations/  /  301\n/consultations  /  301\n')

# ====================================================================== media kit PDF + share image (rendered by Chromium)
os.makedirs(OUT + '/media-kit', exist_ok=True)
for inp, out in [('build/media-kit-print.html', OUT + '/media-kit/theglodoc-media-kit.pdf'), ('build/og.html', OUT + '/images/og-dr-athmika-prakash-theglodoc.png')]:
    r = subprocess.run(['node', 'seo/pdf.js', inp, out], capture_output=True, text=True)
    print(r.stdout.strip() or r.stderr.strip())
    assert os.path.exists(out), f'{out} not generated; needs node + playwright'
Image.open(OUT + '/images/og-dr-athmika-prakash-theglodoc.png').convert('RGB').save(OUT + '/images/og-dr-athmika-prakash-theglodoc.jpg', quality=86, optimize=True, progressive=True)
os.remove(OUT + '/images/og-dr-athmika-prakash-theglodoc.png')

# ====================================================================== cache busting
# Hostinger caches CSS/JS for a year, so pages link them with a content hash (?v=...).
_ver = {a: hashlib.md5(open(f'{OUT}/{a}', 'rb').read()).hexdigest()[:10] for a in ['styles.css', 'app.js', 'config.js']}
for _dp, _dn, _fn in os.walk(OUT):
    for _f in _fn:
        if _f.endswith('.html'):
            _p = os.path.join(_dp, _f); _h = open(_p, encoding='utf-8').read()
            for a, v in _ver.items():
                _h = _h.replace(f'"/{a}"', f'"/{a}?v={v}"')
            open(_p, 'w', encoding='utf-8').write(_h)

# ====================================================================== zip
os.makedirs('deploy-packages', exist_ok=True)
if os.path.exists('deploy-packages/glodoc-seo-deploy.zip'): os.remove('deploy-packages/glodoc-seo-deploy.zip')
with zipfile.ZipFile('deploy-packages/glodoc-seo-deploy.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for r, _, fs in os.walk(OUT):
        for f in fs:
            full = os.path.join(r, f); z.write(full, os.path.relpath(full, OUT))
n = sum(1 for _ in zipfile.ZipFile('deploy-packages/glodoc-seo-deploy.zip').infolist())
print(f'built {OUT}/ ({n} files) and deploy-packages/glodoc-seo-deploy.zip')
