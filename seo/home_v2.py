# Homepage v2 layout (5 Dec 2026). exec'd by seo/build.py after the legacy homepage `body` is assembled:
# reuses its animated H1, lede, credential line and the partnership-quick form, and replaces the rest.
import re as _re

def _grab(pat):
    m = _re.search(pat, body, _re.S)
    assert m, pat
    return m.group(0)

_h1 = _grab(r'<h1 class="reveal".*?</h1>')
_lede = _grab(r'<p class="lede hero-lede">.*?</p>')
_cred = _grab(r'<p class="cred">.*?</p>')
_form = _grab(r'<form class="enq-form" name="partnership-quick".*?</form>')

def ico(name):
    P = {
     'women': '<circle cx="12" cy="8" r="5"/><path d="M12 13v8M9 18h6"/>',
     'gut': '<path d="M7 3v4a4 4 0 0 0 4 4h2a4 4 0 0 1 4 4v1a5 5 0 0 1-5 5H9"/><path d="M17 3v3"/>',
     'skin': '<path d="M12 3c3 4 6 7 6 11a6 6 0 0 1-12 0c0-4 3-7 6-11z"/>',
     'spark': '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 17l.7 1.8 1.8.7-1.8.7L19 22l-.7-1.8-1.8-.7 1.8-.7z"/>',
     'play': '<rect x="3" y="5" width="18" height="14" rx="4"/><path d="M10 9.5v5l4.5-2.5z"/>',
     'cap': '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2.5 9 2.5 12 0v-5"/>',
     'users': '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 14c2 .8 3.5 2.8 3.5 6"/>',
     'shield': '<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
     'pin': '<path d="M12 21s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/>',
     'screen': '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
    }
    return f'<span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24">{P[name]}</svg></span>'

ARR = '<span class="arr" aria-hidden="true">→</span>'
TOPICS = [('/womens-health/', 'women', "Women's health", 'Periods, checkups, hormones and pregnancy myths, explained simply.'),
          ('/gut-health/', 'gut', 'Gut and everyday health', 'Digestion, routine tests and the everyday habits that matter.'),
          ('/skin-and-hair/', 'skin', 'Skin and hair', "What actually works for skin and hair, and what's a myth."),
          ('/medical-cosmetology/', 'spark', 'Medical cosmetology', 'What procedures are, who they suit and what to ask first.')]
_fol = ST.get('instagramFollowers', '')
_fol_stat = (f'<div><strong data-site="instagramFollowers">{_fol}</strong><span>Instagram followers</span></div>' if _fol else '')

hero = f'''<header class="h2-hero" id="top">
  <div class="wrap">
    <div class="hero-copy">
      <p class="eyebrow">Health education by a doctor</p>
      {_h1}
      {_lede}
      {_cred}
      <div class="cta-row">
        <a class="btn" href="/consultations/">Book a consultation {ARR}</a>
        <a class="btn ghost" href="/brand-partnerships/">Work with Dr. Athmika</a>
      </div>
      <div class="hstats">
        <div><strong class="bignum" data-site="consultations">{DATA['consultations']}</strong><span>patient consultations</span></div>
        {_fol_stat}
        <div><strong>BHMS, FMC</strong><span>Fellowship, ILAMED</span></div>
      </div>
    </div>
    <div class="hero-media">
      <div class="portrait">{pic('dr-athmika-prakash-portrait', 'Dr. Athmika Prakash, doctor and health educator, wearing a stethoscope', 980, 1280, lazy=False, sizes='(max-width:900px) 100vw, 520px', srcset640=True)}</div>
      <div class="float-card">{ico('pin')}<div><strong>Online and offline consultations</strong><span>Kannur, Kerala</span></div></div>
    </div>
  </div>
</header>'''

chips = ('<section class="chips" aria-label="Health topics"><div class="wrap"><ul>'
         + ''.join(f'<li><a href="{h}">{ico(i)}{t}</a></li>' for h, i, t, _ in TOPICS)
         + f'<li><a href="/videos/">{ico("play")}Videos</a></li></ul></div></section>')

why = f'''<section id="about">
  <div class="wrap">
    <div class="shead"><p class="eyebrow">Why THEGLODOC</p><h2>Health advice you can <em>actually use.</em></h2>
      <p class="lede">Short, clear explanations from a qualified doctor, so you know what to ask and when to see someone in person.</p></div>
    <div class="why">
      <div>{ico('cap')}<h3>Qualified doctor</h3><p>BHMS, with a Fellowship in Medical Cosmetology from ILAMED and certification as a consultant medical cosmetologist.</p><a class="link" href="/about/">About Dr. Athmika</a></div>
      <div>{ico('users')}<h3><span data-site="consultations">{DATA['consultations']}</span> consultations</h3><p>Years of real conversations with patients shape what she explains and how she explains it.</p><a class="link" href="/consultations/">How consultations work</a></div>
      <div>{ico('shield')}<h3>Clear and honest</h3><p>Education first. No guaranteed results, and every brand partnership is reviewed and disclosed.</p><a class="link" href="/editorial-policy/">Editorial policy</a></div>
    </div>
  </div>
</section>'''

topics = ('<section class="tint" id="focus"><div class="wrap">'
          '<div class="shead"><p class="eyebrow">Health topics</p><h2>What Dr. Athmika <em>talks about.</em></h2>'
          '<p class="lede">Everyday questions, answered in plain language.</p></div><div class="topics">'
          + ''.join(f'<a class="topic" href="{h}">{ico(i)}<h3>{t}</h3><p>{d}</p><span class="pill">Explore topic {ARR}</span></a>' for h, i, t, d in TOPICS)
          + '</div></div></section>')

videos = f'''<section id="videos">
  <div class="wrap">
    <div class="vids-head"><div class="shead left" style="margin-bottom:0"><p class="eyebrow">Watch</p><h2>Featured <em>videos.</em></h2></div>
      <a class="btn ghost" href="/videos/">All videos {ARR}</a></div>
    <div class="carousel">{vid_cards()}</div>
  </div>
</section>'''

_v = VIDEOS
_bvh = (DATA.get('brandVideos') or [])[:2]
_split_media = ('<div class="split-media">' + ''.join(f'<a href="/brand-partnerships/#brand-videos" aria-label="Watch the {html.escape(b["brand"])} brand video"><img src="/videos/brand/{b["slug"]}.jpg" alt="Brand video for {html.escape(b["brand"])}: {html.escape(b["title"])}" width="360" height="640" loading="lazy" decoding="async"></a>' for b in _bvh) + '</div>') if len(_bvh) == 2 else (
    '<div class="split-media">' + pic('video-' + _v[2][2], 'Video thumbnail: ' + _v[2][1], 300, 464) + pic('video-' + _v[3][2], 'Video thumbnail: ' + _v[3][1], 300, 464) + '</div>')
_past = DATA.get('pastCollaborations') or []
brands = ('<section class="chips" aria-label="Brands she has worked with"><div class="wrap" style="padding-block:24px 0"><p class="eyebrow" style="text-align:center;margin-bottom:14px">Brands she has worked with</p><ul class="brands">'
          + ''.join(f'<li>{brand_logo(x)}<span>{html.escape(x)}</span></li>' for x in _past) + '</ul></div></section>') if _past else ''
partner = f'''<section class="tint" id="partnerships">
  <div class="wrap">
    <div class="split">
      {_split_media}
      <div class="dark-card">
        <p class="eyebrow">Partnerships</p>
        <h2>Partner with <em>THEGLODOC.</em></h2>
        <p>Paid collaborations for skincare, haircare, wellness and healthcare brands and agencies. Every partnership is reviewed and disclosed.</p>
        <ul class="ticks"><li>Doctor-explained skincare and haircare product Reels</li><li>Health awareness campaigns and education series</li><li>Talks, podcasts and interviews</li></ul>
        <div class="cta-row"><a class="btn light" href="/brand-partnerships/">Brand partnerships {ARR}</a><a class="btn line-light" href="/media-kit/">View the media kit</a></div>
      </div>
    </div>
  </div>
</section>'''

consult = f'''<section id="consultations">
  <div class="wrap">
    <div class="shead"><p class="eyebrow">Consultations</p><h2>Available <em>online and offline.</em></h2>
      <p class="lede">Consult from wherever you are, or meet in person in Kannur, Kerala.</p></div>
    <div class="modes2">
      <div>{ico('screen')}<h3>Online</h3><p>Consult from wherever you are.</p></div>
      <div>{ico('pin')}<h3>Offline</h3><p>Meet in person for a consultation.</p></div>
    </div>
    <p style="text-align:center;margin-top:32px"><a class="btn" href="/consultations/">How consultations work {ARR}</a></p>
  </div>
</section>'''

ig = f'''<section id="instagram">
  <div class="wrap" style="padding-top:0">
    <div class="ig-band">
      <p class="eyebrow">Instagram</p>
      <p class="handle" data-site="instagramHandle">@the.glodoc</p>
      {f'<p><span data-site="instagramFollowers">{_fol}</span> followers</p>' if _fol else ''}
      <a class="btn light" href="{IG}" data-site-href="instagramUrl" target="_blank" rel="noopener">Follow on Instagram</a>
      <p class="small" style="color:rgba(255,255,255,.8)">Also on <a class="link" href="{YT}" data-site-href="youtubeUrl" target="_blank" rel="noopener">YouTube</a></p>
    </div>
  </div>
</section>'''

FAQS = [('Is the content on THEGLODOC medical advice?', 'No. The videos and pages are general health education. For a diagnosis or treatment, consult a doctor in person or book a consultation.'),
        ('Does Dr. Athmika offer consultations?', 'Yes, both online and offline. The <a class="link" href="/consultations/">consultations page</a> explains how they work.'),
        ('What are her qualifications?', 'BHMS (Bachelor of Homoeopathic Medicine and Surgery), a Fellowship in Medical Cosmetology (FMC) from ILAMED, and certification as a consultant medical cosmetologist.'),
        ('What topics does she cover?', "Women's health, gut and everyday health, skin and hair, and medical cosmetology, with new videos on Instagram and YouTube."),
        ('How can brands and hospitals work with her?', 'Use the <a class="link" href="/brand-partnerships/#enquiry">partnership form</a> or the media kit. Every partnership is disclosed, and she does not endorse prescription medicines or medical devices.')]
faq = ('<section class="tint" id="faq"><div class="wrap"><div class="shead"><p class="eyebrow">FAQ</p><h2>Common <em>questions.</em></h2></div>'
       '<div class="faqs faq-wrap">' + ''.join(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQS)
       + '</div></div></section>')

enquiry = f'''<section class="tint" id="enquiry">
  <div class="wrap" style="padding-top:0">
    <div class="enq-card enq">
      <div class="enq-intro">
        <p class="eyebrow">Enquiry</p>
        <h2>Work with <em>Dr. Athmika.</em></h2>
        <p class="lede">Tell us about your organisation and campaign. For a detailed brief, use the <a class="link" href="/brand-partnerships/#enquiry">full partnership form</a>. Patients, please use the <a class="link" href="/contact/">contact page</a>.</p>
      </div>
      {_form}
    </div>
  </div>
</section>'''

body = (header() + '\n\n' + hero + '\n\n<main>\n' + '\n\n'.join([chips, brands, why, topics, videos, partner, consult, ig, faq, enquiry])
        + '\n</main>\n\n' + FOOT)
