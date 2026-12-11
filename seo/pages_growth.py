# Growth pages for theglodoc.in: brand partnerships, media kit, trust pages.
# exec'd by seo/build.py after its helpers are defined (shares build.py's namespace).
# Every statistic comes from data/site.json; empty values are hidden, never invented.

STAT_LABELS = [
    ('instagramFollowers', 'Instagram followers'),
    ('youtubeSubscribers', 'YouTube subscribers'),
    ('avgReelViews', 'Average Reel views'),
    ('avgReach30d', 'Average 30-day reach'),
    ('engagementRate', 'Engagement rate'),
]
AUDIENCE_LABELS = [
    ('audienceTopCountries', 'Top audience countries'),
    ('audienceTopCities', 'Top audience cities'),
    ('audienceAge', 'Audience age'),
    ('audienceGender', 'Audience gender'),
]
MISSING = [lbl for k, lbl in STAT_LABELS + AUDIENCE_LABELS if not ST.get(k)]
if not DATA.get('contentLanguages'): MISSING.append('Content languages')
if not DATA.get('statsAsOf'): MISSING.append('Date the statistics were taken (statsAsOf)')
if not DATA.get('registration'): MISSING.append('Registration number and council (optional to show)')

def stat_items():
    out = ''
    for k, lbl in STAT_LABELS:
        if ST.get(k):
            out += f'<li><strong data-site="{k}">{html.escape(ST[k])}</strong><span>{lbl}</span></li>'
    out += f'<li><strong data-site="consultations">{html.escape(DATA["consultations"])}</strong><span>patient consultations</span></li>'
    return out

def audience_rows():
    rows = ''.join(f'<li><b>{lbl}</b><span>{html.escape(ST[k])}</span></li>' for k, lbl in AUDIENCE_LABELS if ST.get(k))
    return rows

AS_OF = f'<p class="small">Figures as of {html.escape(DATA["statsAsOf"])}, from platform insights.</p>' if DATA.get('statsAsOf') else ''
QUALS = ''.join(f'<li>{html.escape(q)}</li>' for q in DATA['qualifications'])
LANGS = DATA.get('contentLanguages', '')

POSITIONING = ("Dr. Athmika Prakash is a doctor (BHMS) with a Fellowship in Medical Cosmetology, and a health and skincare creator from Kannur, Kerala. "
               "As THEGLODOC, she explains skin, hair, women's health and everyday health in short, plain-language videos for people who want "
               "advice they can trust. For skincare, haircare, personal care and wellness brands, and for healthcare organisations, she creates "
               "doctor-explained content that is checked for accuracy and clearly disclosed.")

FORMATS = [
    ('Doctor-explained product Reels', 'For skincare, sunscreen, haircare and personal care brands: what the product does, the key ingredients, who it suits and how to use it, shown on camera by a doctor. Labelled as a paid partnership.'),
    ('Ingredient and routine explainers', 'Content built around an ingredient or a routine (for example niacinamide, sunscreen use or a hair-fall routine) that features the product naturally.'),
    ('Launch Story sets', 'Story sequences with a link for launches, offers and marketplace listings.'),
    ('Health awareness campaigns', 'Short videos and Story sets that explain a health topic, a screening or a habit, for awareness days, hospital outreach and public health messaging.'),
    ('Educational content series', 'A multi-part series that explains a topic properly, where one Reel is not enough.'),
    ('Expert interviews and podcasts', 'Interviews, panels, Lives and podcast episodes on women\'s health, skin, hair and everyday health.'),
    ('Events and speaking', 'Talks, workshops and health camps for organisations, colleges and corporate wellness programmes.'),
]
NOT_DONE = [
    'Promotion or endorsement of prescription medicines or medical devices.',
    'Claims of cure, guaranteed results, or words such as "best", "100%" or "no side effects".',
    'Patient testimonials, before-and-after images or patient stories without documented consent.',
    'Fear-based messaging, or content that encourages self-diagnosis or self-medication.',
    'Supplement or wellness claims that the brand cannot back with evidence or approved labelling.',
    'Undisclosed paid content. Every paid partnership is labelled.',
]
PROCESS = [
    ('Enquiry', 'You share the brief using the form below.'),
    ('Fit check', 'Dr. Athmika checks whether the product or campaign fits her audience and her professional standards. Not every enquiry is accepted.'),
    ('Claims review', 'Every claim is checked against evidence and the brand\'s approved information. Wording is agreed in writing.'),
    ('Approvals', 'Where a campaign needs regulatory approval, for example an advertiser permit or a health authority approval in the UAE, it proceeds only once that is in place.'),
    ('Publish and report', 'Content goes live with clear disclosure, and performance figures are shared after the campaign.'),
]
AUDIENCES = [
    ('Skincare and beauty brands', 'Sunscreens, serums, cleansers and D2C skincare: product education Reels with a doctor explaining ingredients and use.'),
    ('Haircare and personal care', 'Hair-fall, scalp care and everyday personal care products, explained without overpromising.'),
    ('Hospitals and clinics', 'Awareness campaigns, screening drives, health camps and patient education.'),
    ('Health-tech and diagnostics', 'Explaining tests, apps and digital health tools in plain language.'),
    ('Wellness and nutrition', 'Supplements, gut health, nutrition and lifestyle products, with claims checked against the label.'),
    ('Agencies and PR teams', 'Doctor-led voices for healthcare communication and media campaigns.'),
    ('Public health and NGOs', 'Myth-busting, awareness days and community health education.'),
    ('Colleges and corporates', 'Talks and workshops on women\'s health and everyday wellbeing.'),
]
METROS = ['Mumbai', 'Delhi NCR', 'Bengaluru', 'Hyderabad', 'Chennai', 'Kolkata', 'Pune', 'Ahmedabad']
METRO_TXT = ', '.join(METROS[:-1]) + ' and ' + METROS[-1]
FAQ = [
    ('We are a brand in Mumbai, Delhi NCR or Bengaluru. Can we work with Dr. Athmika?', f'Yes. Brands and agencies in {METRO_TXT}, and anywhere else in India, can collaborate with her remotely. Briefs, scripts, approvals and contracts are handled by email, and the finished content is delivered ready to post.'),
    ('Can she travel for shoots, launches or events?', 'In-person shoots, product launches, panels and events in other cities are discussed case by case. Mention the city and dates in your enquiry.'),
    ('Do you collaborate with skincare and haircare brands?', 'Yes. Product education for skincare, sunscreen, haircare and personal care brands is one of the main formats. Dr. Athmika explains what the product does, the key ingredients, who it suits and how to use it, and the post is labelled as a paid partnership.'),
    ('Can we use the content in our ads or on our marketplace listings?', 'Usage rights, ad whitelisting and reposting are agreed per campaign and priced with the brief.'),
    ('Does Dr. Athmika accept every partnership?', 'No. Each enquiry is checked for fit with her audience, the evidence behind the product, and the professional and advertising rules that apply to doctors. She declines work that does not meet those standards.'),
    ('Which countries do you work with?', 'Enquiries are welcome from organisations in India, the UAE and the wider Gulf. Dr. Athmika is based in Kannur, Kerala. For campaigns aimed at the UAE, the required permits and approvals are confirmed before any content is produced.'),
    ('Is paid content disclosed?', 'Yes. Every paid partnership is labelled clearly at the start of the content, in line with ASCI guidelines in India and the rules of the platform.'),
    ('Can she promote medicines or treatments?', 'No. She does not endorse prescription medicines or medical devices, and she does not promise treatment outcomes. Over-the-counter wellness products and supplements are considered case by case, with claims checked against the label.'),
    ('What are the rates?', 'Rates depend on the format, the number of deliverables and usage rights. They are shared after the brief is reviewed.'),
    ('How soon will we hear back?', 'The team aims to reply to complete enquiries within a few working days.'),
]

def li_pairs(items):
    return ''.join(f'<li><strong>{a}.</strong> {b}</li>' for a, b in items)

def partnership_form():
    opt = lambda xs: ''.join(f'<option>{x}</option>' for x in xs)
    return f'''<form class="enq-form" name="partnership" method="POST" data-netlify="true" netlify-honeypot="bot-field" data-ok="Thank you. Your enquiry has been received. The team will review the brief and reply by email.">
<input type="hidden" name="form-name" value="partnership">
<p class="hp" aria-hidden="true"><label>Leave this empty <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
<div class="f"><label for="p-company">Organisation name</label><input id="p-company" name="company" type="text" autocomplete="organization" required></div>
<div class="f"><label for="p-name">Contact person</label><input id="p-name" name="name" type="text" autocomplete="name" required></div>
<div class="f"><label for="p-email">Business email</label><input id="p-email" name="email" type="email" autocomplete="email" required></div>
<div class="f"><label for="p-website">Company website</label><input id="p-website" name="website" type="url" inputmode="url" placeholder="https://" required></div>
<div class="f"><label for="p-industry">Industry</label><select id="p-industry" name="industry" required><option value="">Select one</option>{opt(['Hospital or clinic', 'Diagnostics or laboratory', 'Health-tech or telemedicine', 'Medical education', 'Wellness or nutrition', 'Skincare or haircare', 'Agency or PR', 'NGO or public health', 'Corporate wellness', 'Media', 'Other'])}</select></div>
<div class="f"><label for="p-country">Country</label><input id="p-country" name="country" type="text" autocomplete="country-name" required></div>
<div class="f full"><label for="p-type">Type of enquiry</label><select id="p-type" name="partnership_type" required><option value="">Select one</option>{opt(['Health awareness campaign', 'Health education content', 'Medical communication project', 'Corporate wellness initiative', 'Public health project', 'Podcast or interview invitation', 'Event or speaking invitation', 'Media enquiry', 'Product education (wellness, skincare, haircare)', 'Other'])}</select></div>
<div class="f full"><label for="p-goals">Campaign objectives</label><textarea id="p-goals" name="objectives" rows="3" required placeholder="What should the campaign achieve?"></textarea></div>
<div class="f"><label for="p-audience">Target audience</label><input id="p-audience" name="target_audience" type="text" placeholder="For example, women 25 to 40 in Kerala" required></div>
<div class="f"><label for="p-deliv">Expected deliverables</label><input id="p-deliv" name="deliverables" type="text" placeholder="For example, 2 Reels and 1 Story set" required></div>
<div class="f"><label for="p-time">Proposed timeline</label><input id="p-time" name="timeline" type="text" placeholder="For example, launch in March" required></div>
<div class="f"><label for="p-budget">Budget range <span>(optional)</span></label><select id="p-budget" name="budget"><option value="">Prefer to discuss</option>{opt(['Under ₹50,000', '₹50,000 to ₹1,50,000', '₹1,50,000 to ₹5,00,000', 'Above ₹5,00,000', 'Under AED 5,000', 'AED 5,000 to 20,000', 'Above AED 20,000'])}</select></div>
<div class="f full"><label for="p-msg">Additional information <span>(optional)</span></label><textarea id="p-msg" name="message" rows="4" placeholder="Product or service, key messages, links, approvals already in place."></textarea></div>
<div class="f full check"><label><input type="checkbox" name="standards_ack" value="yes" required> I understand that all content is subject to Dr. Athmika's editorial and claims review, and that paid content is always disclosed.</label></div>
<div class="f full enq-actions"><button class="btn" type="submit">Send partnership enquiry {ARR}</button><p class="enq-status" role="status" aria-live="polite"></p></div>
</form>'''

# ================= BRAND PARTNERSHIPS =================
t = [('Home', '/'), ('Brand partnerships', '/brand-partnerships/')]
_past = DATA.get('pastCollaborations') or []
def stat_pills():
    out = ''.join(f'<span class="pill"><b data-site="{k}">{esc(ST[k])}</b> {lbl}</span>' for k, lbl in STAT_LABELS if ST.get(k))
    return out + f'<span class="pill"><b data-site="consultations">{esc(CONS)}</b> patient consultations</span><span class="pill"><b>BHMS · FMC</b></span>'
def stats_ul():
    return f'<ul class="stats">{stat_items()}<li><strong>4</strong><span>content pillars</span></li></ul>'
bp_hero = page_hero('Brand collaborations with <em>Dr. Athmika.</em>',
    'Doctor-explained product Reels and health campaigns for skincare, haircare, wellness and healthcare brands in Mumbai, Delhi NCR, Bengaluru and across India, plus the UAE.', t, 'Brand partnerships',
    f'<div class="frame">{picture("dr-athmika-white-coat", "Dr. Athmika Prakash in a white coat, explaining a skincare product to camera", "(max-width:860px) 92vw, 420px", eager=True)}</div>',
    f'<div class="ph-stats">{stat_pills()}</div><div class="cta-row"><a class="btn" href="#enquiry">Send a partnership enquiry {ARR}</a><a class="btn btn-ghost" href="/media-kit/">View the media kit</a></div>')
FMT_CARDS = ''.join(f'<div class="card" data-reveal style="--d:{(i % 3) * .06:.2f}s"><span class="num">0{i + 1}</span><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(FORMATS))
faq_html = faq_list(FAQ)
bp_body = f'''{f"""<section class="section tight"><div class="wrap">
<div class="shead center"><p class="eyebrow">Collaborations</p><h2>Brands she has <em>worked with.</em></h2></div>
{logo_wall(_past)}</div></section>""" if _past else ''}
{f"""<section class="section bg-forest on-dark" id="brand-videos"><div class="wrap">
<div class="shead-row"><div class="shead"><p class="eyebrow">Recent brand work</p><h2>Campaigns, <em>in her words.</em></h2><p class="lede">Doctor-explained product videos from recent paid collaborations, each labelled as a paid partnership. Tap to play.</p></div></div>
<div class="works-row">{''.join(work(b) for b in BV)}</div></div></section>""" if BV else ''}
<section class="section"><div class="wrap split">
<div class="stack" data-reveal><p class="eyebrow">Why a doctor-led voice</p><p class="quote">Explain clearly. <em>Never overstate.</em></p></div>
<div class="stack" data-reveal style="--d:.1s"><p class="big serif" style="font-size:clamp(22px,2vw,27px);line-height:1.4;color:var(--charcoal)">{POSITIONING}</p>
<p>People increasingly look to doctors on social media to tell them what is true. That trust is the reason brands want doctor-creators, and the reason it has to be protected. Dr. Athmika's content is built on her medical training, her experience of {esc(CONS)} patient consultations, and a simple rule: explain clearly, never overstate.</p>
{stats_ul()}{AS_OF}</div>
</div></section>
<section class="section bg-cream"><div class="wrap">
<div class="shead-row"><div class="shead"><p class="eyebrow">Formats</p><h2>Ways to <em>collaborate.</em></h2></div><a class="btn btn-ghost" href="#enquiry">Send a brief {ARR}</a></div>
<div class="fmt-grid">{FMT_CARDS}</div></div></section>
<section class="section"><div class="wrap">
<div class="shead"><p class="eyebrow">Industries</p><h2>Brands and organisations <em>she works with.</em></h2></div>
<div class="cards">{''.join(f'<div class="card" data-reveal><h3>{a}</h3><p>{b}</p></div>' for a, b in AUDIENCES)}</div>
</div></section>
<section class="section bg-mint" id="india"><div class="wrap split center">
<div class="stack" data-reveal><p class="eyebrow">Across India</p><h2>For brands in <em>India's metro cities.</em></h2>
<p>Based in Kannur, Kerala, Dr. Athmika works with skincare, haircare, wellness and healthcare brands and agencies across India. Teams in these cities can brief her remotely, with no travel needed.</p>
<ul class="chips-list">{''.join(f'<li>{c}</li>' for c in METROS)}</ul></div>
<ul class="ticks" data-reveal style="--d:.1s"><li><span><strong>Remote by default.</strong> Briefs, scripts and approvals are handled by email. She creates the content and delivers it ready to post.</span></li>
<li><span><strong>Agency friendly.</strong> Influencer marketing and PR agencies can book her for multi-creator campaigns, with usage rights and timelines agreed up front.</span></li>
<li><span><strong>Events in person.</strong> Launches, panels and talks in other cities are considered case by case. Share the city and dates in the form below.</span></li></ul>
</div></section>
<section class="section bg-forest on-dark"><div class="wrap">
<div class="shead"><p class="eyebrow">Workflow</p><h2>How a partnership <em>works.</em></h2></div>
<ol class="steps">{''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in PROCESS)}</ol>
</div></section>
<section class="section"><div class="wrap split">
<div class="shead" data-reveal><p class="eyebrow">Standards</p><h2>What she <em>does not do.</em></h2><p class="lede">Every enquiry is checked for fit, evidence and the professional and advertising rules that apply to doctors.</p><a class="tlink" href="/editorial-policy/">Editorial policy {ARR}</a></div>
<ul class="ticks cross" data-reveal style="--d:.1s">{''.join(f'<li>{x}</li>' for x in NOT_DONE)}</ul>
</div></section>
<section class="section bg-cream"><div class="wrap faq-grid">
<div class="shead" data-reveal><p class="eyebrow">FAQ</p><h2>Questions <em>brands ask.</em></h2><p class="lede">Rates depend on format, deliverables and usage rights, and are shared after the brief is reviewed.</p></div>
<div data-reveal style="--d:.1s">{faq_html}</div></div></section>
<section class="section" id="enquiry"><div class="wrap enq-wrap">
<div class="enq-side"><p class="eyebrow">Enquiry</p><h2>Send a <em>partnership enquiry.</em></h2>
<p class="lede">Share the brief and the team will reply by email. Prefer email? Write to <a class="link" href="mailto:{EMAIL}" data-site="email" data-site-mailto="email">{EMAIL}</a>.</p>
<div class="cta-row"><a class="btn btn-ghost" href="/media-kit/theglodoc-media-kit.pdf" download>Download the media kit (PDF)</a></div>
<p class="small">Patients: please use the <a class="link" href="/contact/#patient">contact page</a> for consultation enquiries.</p></div>
{partnership_form()}</div></section>'''
write('/brand-partnerships/', 'Doctor Influencer for Brand Collaborations | Dr. Athmika',
      'Hire Dr. Athmika Prakash, a doctor-creator, for skincare, haircare and wellness collaborations with brands in Mumbai, Delhi, Bengaluru and across India.',
      bp_hero, bp_body, t, extra=[{'@type': 'Service', '@id': ROOT + '/brand-partnerships/#service', 'name': 'Doctor-led brand collaborations and product education content',
       'serviceType': 'Influencer marketing and health education content', 'provider': {'@id': PERSON_ID},
       'description': f'Doctor-explained product education, awareness campaigns and talks by Dr. Athmika Prakash ({FOL} Instagram followers, {CONS} patient consultations). Paid content is always disclosed.',
       'areaServed': [{'@type': 'Country', 'name': 'India'}] + [{'@type': 'City', 'name': c.replace(' NCR', ''), 'containedInPlace': {'@type': 'Country', 'name': 'India'}} for c in METROS] + [{'@type': 'Country', 'name': 'United Arab Emirates'}],
       'audience': {'@type': 'BusinessAudience', 'audienceType': 'Skincare, haircare, personal care, wellness and healthcare brands and agencies'},
       'url': ROOT + '/brand-partnerships/'},
       {'@type': 'FAQPage', '@id': ROOT + '/brand-partnerships/#faq', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}])

# ================= MEDIA KIT =================
t = [('Home', '/'), ('Media kit', '/media-kit/')]
aud = audience_rows()
lang_row = f'<li><b>Languages</b><span>{esc(LANGS)}</span></li>' if LANGS else ''
mk_hero = page_hero('Media <em>kit.</em>', 'Dr. Athmika Prakash, doctor and health educator. THEGLODOC on Instagram and YouTube.', t, 'For brands and agencies',
    extra=f'<div class="cta-row"><a class="btn" href="/media-kit/theglodoc-media-kit.pdf" download>Download the media kit (PDF) {ARR}</a><a class="btn btn-ghost" href="/brand-partnerships/#enquiry">Send a partnership enquiry</a></div>')
mk_body = f'''<section class="section tight"><div class="wrap">
<div class="profile" data-reveal>
<div class="frame">{picture('dr-athmika-prakash-portrait', 'Portrait of Dr. Athmika Prakash wearing a stethoscope', '(max-width:860px) 92vw, 480px')}</div>
<div class="pbody"><p class="eyebrow">Creator profile</p><h2>{esc(DATA["name"])}</h2>
<p class="creds">BHMS · FMC (Fellowship in Medical Cosmetology, ILAMED) · Certified Consultant Medical Cosmetologist · Health educator and content creator</p>
<ul class="stats">{stat_items()}</ul>{AS_OF}
<ul class="kv">
<li><b>Brand</b><span>{esc(DATA["brand"])}</span></li>
<li><b>Based in</b><span>{esc(DATA["basedIn"])}</span></li>
<li><b>Works with</b><span>Brands and agencies across India, including {METRO_TXT}, plus the UAE (remote collaborations)</span></li>
{lang_row}
<li><b>Platforms</b><span><a class="link" href="{IG}" target="_blank" rel="noopener">Instagram {esc(DATA["instagramHandle"])}</a> · <a class="link" href="{YT}" target="_blank" rel="noopener">YouTube {esc(DATA["youtubeHandle"])}</a></span></li>
<li><b>Contact</b><span><a class="link" href="mailto:{EMAIL}" data-site="email" data-site-mailto="email">{EMAIL}</a></span></li>
</ul></div></div>
</div></section>
<section class="section"><div class="wrap split">
<div class="shead" data-reveal><p class="eyebrow">Positioning</p><h2>Doctor-explained, <em>clearly disclosed.</em></h2></div>
<div class="stack" data-reveal style="--d:.1s"><p class="big serif" style="font-size:clamp(22px,2vw,27px);line-height:1.4;color:var(--charcoal)">{POSITIONING}</p>
<h3>Audience</h3>{f'<ul class="kv">{aud}</ul>' if aud else '<p>Detailed audience insights (top countries and cities, age and gender, average reach and Reel views) are shared with brands on request, taken from current platform insights.</p>'}</div>
</div></section>
<section class="section bg-cream"><div class="wrap">
<div class="shead"><p class="eyebrow">Content pillars</p><h2>What she <em>talks about.</em></h2></div>
<div class="topic-cards">{''.join(f'<a class="tcard" href="{h}" data-reveal style="--d:{i * .06:.2f}s"><span class="frame">{picture(img, TOPIC_ALT[img], "(max-width:560px) 45vw, 280px")}</span><h3>{n}</h3><p>{d}</p></a>' for i, (h, ic, n, img, d) in enumerate(TOPICS))}</div>
</div></section>
<section class="section"><div class="wrap split">
<div class="shead" data-reveal><p class="eyebrow">Collaboration formats</p><h2>Seven ways <em>to work together.</em></h2><a class="tlink" href="/brand-partnerships/">Brand partnerships {ARR}</a></div>
<ol class="formats light" data-reveal style="--d:.1s">{''.join(f'<li><div><strong>{a}</strong><span>{b}</span></div></li>' for a, b in FORMATS)}</ol>
</div></section>
{f"""<section class="section tight"><div class="wrap"><div class="shead center"><p class="eyebrow">Selected collaborations</p><h2>Brands she has <em>worked with.</em></h2></div>{logo_wall(_past)}</div></section>""" if _past else ''}
{f"""<section class="section bg-forest on-dark"><div class="wrap">
<div class="shead-row"><div class="shead"><p class="eyebrow">Content samples</p><h2>Recent <em>brand work.</em></h2><p class="lede">Each video is labelled as a paid partnership. Tap to play.</p></div></div>
<div class="works-row">{''.join(work(b) for b in BV)}</div></div></section>""" if BV else ''}
<section class="section"><div class="wrap split">
<div class="shead" data-reveal><p class="eyebrow">Standards</p><h2>Every partnership is <em>reviewed.</em></h2></div>
<ul class="ticks cross" data-reveal style="--d:.1s">{''.join(f'<li>{x}</li>' for x in NOT_DONE)}</ul>
</div></section>
<section class="section bg-cream"><div class="wrap">
<div class="shead-row"><div class="shead"><p class="eyebrow">Content samples</p><h2>Health <em>videos.</em></h2></div><a class="btn btn-ghost" href="/videos/">All videos {ARR}</a></div>
<div class="vgrid scroller">{''.join(vcard(v) for v in VIDEOS)}</div></div></section>
<section class="section tight"><div class="wrap final" style="grid-template-columns:1fr">
<div class="cta-panel brand on-dark"><div class="stack"><p class="kicker">Planning a campaign?</p><h2>Let's create something <em>meaningful.</em></h2><p>Share the brief and the team will reply by email.</p></div>
<div class="cta-row"><a class="btn btn-light" href="/brand-partnerships/#enquiry">Send a partnership enquiry {ARR}</a><a class="btn btn-line-light" href="/media-kit/theglodoc-media-kit.pdf" download>Download PDF</a></div></div>
</div></section>'''
write('/media-kit/', 'Media Kit: Dr. Athmika Prakash, Doctor Creator | THEGLODOC',
      'Media kit for Dr. Athmika Prakash (THEGLODOC), doctor-creator for skincare, wellness and health brands in Mumbai, Delhi, Bengaluru and across India. PDF.',
      mk_hero, mk_body, t)

# ================= printable media kit (PDF via seo/pdf.js) and share image =================
here = os.path.abspath('.')
os.makedirs('build', exist_ok=True)
Image.open('photos/portrait.jpg').convert('RGB').resize((735, 960), Image.LANCZOS).save('build/portrait-print.jpg', quality=82)
FONTS_PRINT = FONT_CSS.replace('url(/fonts/', f'url(file://{here}/fonts/')
stat_print = ''.join(f'<div><b>{esc(ST[k])}</b><span>{lbl}</span></div>' for k, lbl in STAT_LABELS if ST.get(k))
stat_print += f'<div><b>{esc(CONS)}</b><span>Patient consultations</span></div><div class="q"><b>BHMS · FMC</b><span>Fellowship, ILAMED</span></div>'
aud_print = ''.join(f'<p><b>{lbl}:</b> {esc(ST[k])}</p>' for k, lbl in AUDIENCE_LABELS if ST.get(k)) or '<p>Detailed audience insights (countries, cities, age, gender, reach) are shared on request, from current Instagram insights.</p>'
logos_print = ''.join(f'<div class="lg"><img src="file://{here}/brand-logos/{brand_slug(x)}.png" alt=""><span>{esc(x)}</span></div>' if os.path.exists(f'brand-logos/{brand_slug(x)}.png') else f'<div class="lg"><span>{esc(x)}</span></div>' for x in _past)
works_print = ''.join(f'<figure><img src="file://{here}/brand-videos/{b["slug"]}.jpg" alt=""><figcaption><b>{esc(b["brand"])}</b>{esc(b["title"])}</figcaption></figure>' for b in BV[:5])
PCSS = f'''{FONTS_PRINT}
@page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;font-family:'DM Sans',sans-serif;color:#2a2724;font-size:10pt;line-height:1.5}}
.pg{{width:210mm;height:297mm;padding:16mm 16mm 20mm;position:relative;overflow:hidden;page-break-after:always;background:#f8f4ec}}
.ey{{font-size:7.5pt;letter-spacing:.24em;text-transform:uppercase;color:#1f3a2c;font-weight:600}}
h1,h2,h3{{font-family:'Cormorant Garamond',serif;font-weight:500;margin:0;letter-spacing:-.01em}}
h1{{font-size:54pt;line-height:.95}}h1 em,h2 em{{font-style:italic;font-weight:400;color:#1f3a2c}}
h2{{font-size:24pt;line-height:1.05;margin:0 0 4mm}}h3{{font-size:14pt;margin:0 0 2mm}}
p{{margin:0 0 2.4mm}}ul,ol{{margin:0;padding-left:4.5mm}}li{{margin-bottom:1.6mm}}
.cover{{display:grid;grid-template-columns:1fr 82mm;gap:10mm;align-items:stretch;padding:0}}
.cover .l{{padding:18mm 0 18mm 16mm;display:flex;flex-direction:column;justify-content:space-between}}
.cover .r{{position:relative;background:#e2ebe1}}
.cover .r img.p{{position:absolute;left:8mm;right:8mm;top:22mm;width:66mm;height:150mm;object-fit:cover;object-position:50% 18%;border-radius:40mm 40mm 6mm 6mm}}
.cover .logo{{height:12mm}}
.stats{{display:grid;grid-template-columns:repeat(3,1fr);border-top:.3mm solid #c9c1b3}}
.stats div{{padding:4mm 3mm 4mm 0;border-bottom:.3mm solid #c9c1b3}}
.stats b{{display:block;font-family:'Cormorant Garamond',serif;font-weight:500;font-size:22pt;line-height:1;color:#1f3a2c}}
.stats span{{font-size:7.5pt;color:#6a645b}}.stats .q b{{font-size:15pt;white-space:nowrap;padding-top:2mm}}
.cols{{display:grid;grid-template-columns:1fr 1fr;gap:9mm}}
.box{{background:#fff;border:.3mm solid #e2dacb;border-radius:5mm;padding:6mm}}
.mint{{background:#e2ebe1;border-color:#e2ebe1}}
.pillars{{display:grid;grid-template-columns:1fr 1fr;gap:4mm}}
.pillars div{{background:#efe7da;border-radius:4mm;padding:4.5mm}}
.pillars b{{font-family:'Cormorant Garamond',serif;font-size:14pt;font-weight:600;display:block;color:#1f3a2c}}
.fmts{{list-style:none;padding:0;counter-reset:f;border-top:.3mm solid #c9c1b3}}
.fmts li{{counter-increment:f;display:grid;grid-template-columns:9mm 1fr;padding:2.2mm 0;border-bottom:.3mm solid #c9c1b3;margin:0}}
.fmts li::before{{content:counter(f,decimal-leading-zero);font-family:'Cormorant Garamond',serif;font-style:italic;color:#1f3a2c;font-size:11pt}}
.fmts b{{display:block}}.fmts span{{color:#6a645b;font-size:8.5pt}}
.logos{{display:grid;grid-template-columns:repeat(5,1fr);gap:3mm}}
.lg{{background:#fff;border-radius:3mm;height:18mm;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1mm;padding:2mm}}
.lg img{{max-height:7mm;max-width:80%;object-fit:contain}}.lg span{{font-size:6.5pt;color:#6a645b}}
.works{{display:grid;grid-template-columns:repeat(5,1fr);gap:3mm}}
.works img{{width:100%;aspect-ratio:9/16;object-fit:cover;border-radius:3mm}}
.works figure{{margin:0}}.works figcaption{{font-size:7pt;color:#6a645b;margin-top:1.5mm;line-height:1.35}}.works figcaption b{{display:block;color:#2a2724}}
.foot{{position:absolute;bottom:9mm;left:16mm;right:16mm;font-size:7.5pt;color:#6a645b;display:flex;justify-content:space-between;border-top:.3mm solid #c9c1b3;padding-top:3mm}}
.dark{{background:#1f3a2c;color:#f3eee4}}.dark h2{{color:#f3eee4}}.dark h2 em{{color:#cdd6c3}}.dark .ey{{color:#cdd6c3}}
'''
print_html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>THEGLODOC media kit</title><style>{PCSS}</style></head><body>
<section class="pg cover"><div class="l">
<div><img class="logo" src="file://{here}/icons/theglodoc-logo.png" alt=""></div>
<div><p class="ey">Media kit · {datetime.date.today().year}</p><h1 style="margin:5mm 0 6mm">Dr. Athmika<br><em>Prakash</em></h1>
<p style="font-size:11pt;max-width:95mm">Doctor (BHMS) · Fellowship in Medical Cosmetology (FMC), ILAMED · Certified Consultant Medical Cosmetologist · Health educator and content creator</p>
<p style="color:#6a645b;max-width:95mm">{esc(DATA["basedIn"])}. Works with brands across India, including {METRO_TXT}, plus the UAE.</p></div>
<div class="stats">{stat_print}</div>
</div><div class="r"><img class="p" src="file://{here}/build/portrait-print.jpg" alt="">
<p class="ey" style="position:absolute;left:8mm;bottom:16mm">@the.glodoc · theglodoc.in</p></div></section>

<section class="pg"><p class="ey">Profile</p><h2 style="margin-top:3mm">Doctor-explained, <em>clearly disclosed.</em></h2>
<p style="font-family:'Cormorant Garamond',serif;font-size:14.5pt;line-height:1.4;margin-bottom:7mm">{POSITIONING}</p>
<div class="cols"><div class="box"><h3>Reach</h3><div class="stats" style="grid-template-columns:1fr 1fr">{stat_print}</div>
{('<p style="font-size:8pt;color:#6a645b;margin-top:3mm">Figures as of ' + esc(DATA["statsAsOf"]) + ', from platform insights.</p>') if DATA.get('statsAsOf') else ''}</div>
<div class="box mint"><h3>Audience</h3>{aud_print}<h3 style="margin-top:5mm">Platforms</h3><p>Instagram {esc(DATA["instagramHandle"])}<br>{esc(IG)}</p><p>YouTube {esc(DATA["youtubeHandle"])}<br>{esc(YT)}</p>
{('<p>Content languages: ' + esc(LANGS) + '</p>') if LANGS else ''}</div></div>
<h3 style="margin-top:8mm">Content pillars</h3>
<div class="pillars"><div><b>Women's health</b>Periods, hormones, checkups and pregnancy myths</div><div><b>Gut and everyday health</b>Digestion, routine tests and deficiencies</div><div><b>Skin and hair</b>Common concerns and myths, explained honestly</div><div><b>Medical cosmetology</b>What procedures involve and who they suit</div></div>
<h3 style="margin-top:8mm">Qualifications</h3><ul>{QUALS}</ul>
<div class="foot"><span>THEGLODOC · Media kit</span><span>theglodoc.in/media-kit</span></div></section>

<section class="pg"><p class="ey">Working together</p><h2 style="margin-top:3mm">Collaboration <em>formats.</em></h2>
<ol class="fmts">{''.join(f'<li><div><b>{a}</b><span>{b}</span></div></li>' for a, b in FORMATS)}</ol>
{('<h3 style="margin-top:7mm">Selected collaborations</h3><div class="logos">' + logos_print + '</div>') if _past else ''}
{('<div class="works" style="margin-top:5mm">' + works_print + '</div>') if BV else ''}
<div class="foot"><span>Every paid collaboration is labelled as a paid partnership.</span><span>Page 3</span></div></section>

<section class="pg dark"><p class="ey">Process and standards</p><h2 style="margin-top:3mm">How a partnership <em>works.</em></h2>
<ol class="fmts" style="border-color:rgba(243,238,228,.25)">{''.join(f'<li style="border-color:rgba(243,238,228,.25)"><div><b>{a}</b><span style="color:rgba(243,238,228,.75)">{b}</span></div></li>' for a, b in PROCESS)}</ol>
<h3 style="margin-top:8mm">What she does not do</h3><ul style="color:rgba(243,238,228,.85)">{''.join(f'<li>{x}</li>' for x in NOT_DONE)}</ul>
<div style="position:absolute;left:16mm;right:16mm;bottom:24mm"><p class="ey">Contact</p><h2 style="font-size:30pt;margin-top:3mm">Let's create something <em>meaningful.</em></h2>
<p style="font-size:11pt">{esc(EMAIL)} · Instagram {esc(DATA["instagramHandle"])} · theglodoc.in/brand-partnerships</p></div>
<div class="foot" style="color:rgba(243,238,228,.7);border-color:rgba(243,238,228,.25)"><span>THEGLODOC</span><span>Updated {TODAY}</span></div></section>
</body></html>'''
os.makedirs('build', exist_ok=True)
open('build/media-kit-print.html', 'w', encoding='utf-8').write(print_html)
og_html = f'''<!doctype html><html><head><meta charset="utf-8"><style>{FONTS_PRINT}
html,body{{margin:0;width:1200px;height:630px;overflow:hidden}}body{{background:#f8f4ec;font-family:'DM Sans';color:#2a2724;position:relative}}
.c{{position:absolute;left:72px;top:70px;width:640px}}.c img{{height:52px}}
h1{{font-family:'Cormorant Garamond';font-weight:500;font-size:104px;line-height:.92;margin:56px 0 26px;letter-spacing:-1px}}h1 em{{font-style:italic;font-weight:400;color:#1f3a2c}}
p{{font-size:25px;color:#6a645b;margin:0}}.s{{position:absolute;left:72px;bottom:62px;font-size:21px;color:#1f3a2c;letter-spacing:.14em;text-transform:uppercase;font-weight:600}}
.ph{{position:absolute;right:70px;top:40px;width:360px;height:590px;border-radius:180px 180px 0 0;overflow:hidden}}.ph img{{width:100%;height:100%;object-fit:cover;object-position:50% 15%}}
.blob{{position:absolute;right:-120px;top:-140px;width:700px;height:700px;border-radius:50%;background:radial-gradient(closest-side,rgba(205,214,195,.8),rgba(205,214,195,0))}}
</style></head><body><div class="blob"></div><div class="c"><img src="file://{here}/icons/theglodoc-logo.png" alt=""><h1>Dr. Athmika<br><em>Prakash</em></h1>
<p>Doctor · Medical cosmetologist · Health educator</p></div><p class="s">{esc(FOL)} on Instagram · {esc(CONS)} consultations</p>
<div class="ph"><img src="file://{here}/photos/portrait.jpg" alt=""></div></body></html>'''
open('build/og.html', 'w', encoding='utf-8').write(og_html)

# ================= TRUST PAGES =================
def legal(path, title, desc, h1, lede, inner, kind='WebPage'):
    tr = [('Home', '/'), (re.sub('<[^>]+>', '', h1).rstrip('.'), path)]
    b = f'<section class="section tight"><div class="wrap narrow"><div class="prose"><p class="small">Last updated {TODAY}</p>{inner}</div></div></section>'
    write(path, title, desc, page_hero(h1, lede, tr, 'Trust and transparency'), b, tr, kind=kind)

legal('/editorial-policy/', 'Editorial Policy | THEGLODOC by Dr. Athmika Prakash',
      'How THEGLODOC health content is written, sourced, reviewed and updated by Dr. Athmika Prakash, and how paid partnerships are kept separate and disclosed.',
      'Editorial <em>policy.</em>', 'How health content on THEGLODOC is written, checked and updated.', f'''
<h2>Who writes the content</h2><p>Health content on this site and on THEGLODOC channels is written or reviewed by Dr. Athmika Prakash ({html.escape(", ".join(DATA["qualifications"]))}). Each article names its author and reviewer and shows when it was published and last reviewed.</p>
<h2>Sources</h2><p>Articles are based on recognised sources such as the World Health Organization, the Indian Council of Medical Research, the Ministry of Health and Family Welfare, national and international clinical guidelines, and peer-reviewed research. Sources are listed at the end of each article.</p>
<h2>Accuracy and limits</h2><ul><li>Content explains health topics in general terms. It is not a diagnosis or a treatment plan for any individual.</li><li>Where evidence is limited or uncertain, the article says so.</li><li>Content does not promise results, and avoids sensational headlines.</li></ul>
<h2>Review and updates</h2><p>Articles are reviewed at least once a year, and sooner when guidance changes. If you spot an error, email <a href="mailto:{EMAIL}">{EMAIL}</a> and it will be checked and corrected.</p>
<h2>Paid partnerships</h2><p>Editorial content is never paid for. Paid partnerships are labelled clearly, follow the standards on the <a href="/brand-partnerships/">brand partnerships</a> page, and do not influence health articles. Dr. Athmika does not endorse prescription medicines or medical devices.</p>
<h2>Use of artificial intelligence</h2><p>Tools may help with drafting or formatting, but every health statement is checked by Dr. Athmika against the sources before it is published.</p>''')

legal('/medical-disclaimer/', 'Medical Disclaimer | THEGLODOC by Dr. Athmika Prakash',
      'THEGLODOC content is general health education by Dr. Athmika Prakash. It is not a diagnosis or personal medical advice and does not replace a consultation.',
      'Medical <em>disclaimer.</em>', 'Health education, not personal medical advice.', '''
<p>The information on theglodoc.in and on THEGLODOC Instagram and YouTube channels is for general education. It is not a diagnosis, a prescription or personal medical advice, and it does not create a doctor and patient relationship.</p>
<ul><li>Always speak to a qualified doctor about your own symptoms, test results or treatment.</li><li>Do not stop, start or change any medicine because of something you read or watched here.</li><li>In an emergency, go to the nearest hospital or call your local emergency number.</li></ul>
<p>Every person is different, so results of any treatment or procedure vary and are never guaranteed.</p>
<p>Some content is produced in paid partnership with brands. Such content is labelled, and it is not a medical recommendation for any individual.</p>''')

legal('/privacy-policy/', 'Privacy Policy | THEGLODOC',
      'How theglodoc.in collects and uses the information you send through its enquiry forms, how analytics are used, and how to ask for your data to be deleted.',
      'Privacy <em>policy.</em>', 'What information this site collects and how it is used.', f'''
<h2>What we collect</h2><ul><li><strong>Enquiry forms.</strong> When you send an enquiry, we receive what you enter, such as your name, email, organisation and message. Forms are sent by email through our hosting provider, Hostinger.</li><li><strong>Analytics.</strong> If analytics are enabled, Google Analytics collects anonymous usage data such as pages visited, device type and approximate location, using cookies.</li><li><strong>Email.</strong> If you email us, we receive your email address and message.</li></ul>
<h2>How we use it</h2><p>Only to reply to your enquiry, to manage consultations and partnerships, and to understand how the site is used. We do not sell your information.</p>
<h2>Health information</h2><p>Please do not send medical history, reports or other sensitive health information through the forms. If a consultation needs it, you will be told how to share it safely.</p>
<h2>How long we keep it</h2><p>Enquiries are kept for as long as needed to respond and for related records, and then deleted.</p>
<h2>Your choices</h2><p>To see, correct or delete the information you sent us, email <a href="mailto:{EMAIL}">{EMAIL}</a>. You can block or delete cookies in your browser settings.</p>
<h2>Contact</h2><p>{html.escape(DATA["name"])}, {html.escape(DATA["basedIn"])}. Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>''')

legal('/terms/', 'Terms of Use | THEGLODOC',
      'Terms of use for theglodoc.in, the website of Dr. Athmika Prakash (THEGLODOC): use of content, health information, partnerships and links to other sites.',
      'Terms of <em>use.</em>', 'The terms for using theglodoc.in.', f'''
<h2>Using this site</h2><p>By using theglodoc.in you agree to these terms. If you do not agree, please do not use the site.</p>
<h2>Health information</h2><p>Content is for general education only. Please read the <a href="/medical-disclaimer/">medical disclaimer</a>.</p>
<h2>Content ownership</h2><p>Text, images and videos on this site belong to THEGLODOC unless stated otherwise. You may share links, but please do not copy or republish content without written permission.</p>
<h2>Enquiries and partnerships</h2><p>Sending an enquiry does not create an agreement. Consultations and partnerships are confirmed separately in writing.</p>
<h2>Links to other sites</h2><p>This site links to Instagram, YouTube and other websites. We are not responsible for their content or privacy practices.</p>
<h2>Changes</h2><p>These terms may be updated. The date at the top shows the latest version. Questions: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>''')
