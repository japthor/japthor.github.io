# Builds ../portfolio.html from data.json. Run: python3 tools/build.py
import json, re, html, os, time, datetime
HERE=os.path.dirname(os.path.abspath(__file__))
d=json.load(open(os.path.join(HERE,'data.json'),encoding='utf-8'))
E=html.escape
def slug(t): return re.sub(r'[^a-z0-9]+','-',t.lower()).strip('-')
def label(l):
    h=l['href'].lower(); t=(l['title'] or '').lower()
    if 'play.google' in h: return 'Android','fa-android'
    if 'apps.apple' in h: return 'iOS','fa-apple'
    if 'youtu' in h or 'x.com' in h or 'video' in t: return 'Video','fa-play'
    if 'crazygames' in h: return 'Play online','fa-gamepad'
    if 'android' in h or 'android' in t: return 'Android','fa-android'
    if 'iphone' in h or 'ios' in t or 'updatestar' in h: return 'iOS','fa-apple'
    return 'Link','fa-external-link'
P=d['projects']; N=len(P)
def img(src,w,h,small,sizes):  # responsive image: a lighter file for small screens, the full one for large or dense ones
    return f'src="{src}" srcset="{src.replace(".webp",f"-{small}.webp")} {small}w, {src} {w}w" sizes="{sizes}" width="{w}" height="{h}"'
gh=[x['href'] for x in d['social'] if 'github' in x['href']][0]
li=[x['href'] for x in d['social'] if 'linkedin' in x['href']][0]
slugs=[slug(p['title']) for p in P]

ORG={'Monopoly GO!':'Scopely','Skyline Bowling':'Voodoo','Derailed: Survival Adventure':'Kwalee','Helix Jump':'Voodoo','Sharpshooter Blitz':'Kwalee','Baseball Boy':'Voodoo','Oil Digging 3D':'Kwalee','Drawer Sort':'Kwalee','Tower Smash':'Kwalee','Hospital Simulator 3D':'Kwalee','Wheel Race':'Kwalee','Car Dealer 3D':'Kwalee','Build It 3D':'Kwalee','A Dose Of You':'Super Awesome Hyper Dimensional Team'}
assert set(ORG)=={p['title'] for p in P},set(p['title'] for p in P)^set(ORG)
cards=[]; dialogs=[]
BIG=(1,2,3,4)
for i,p in enumerate(P):
    s=slugs[i]
    cls='card card--hero' if i==0 else ('card card--big' if i in BIG else 'card')
    org=ORG[p['title']]
    now='<span class="card-now">Current</span>' if i==0 else ''
    cards.append(f'''
				<li class="{cls}" data-reveal>
					<button type="button" class="card-hit" data-open="dlg-{s}" aria-haspopup="dialog">
						<img {img(p['modal_img'],1920,1080,960,'(max-width: 1200px) 100vw, 1200px') if i==0 else img(p['thumb'],1200,675,800,'(max-width: 600px) 100vw, (max-width: 960px) 50vw, 600px' if i in BIG else '(max-width: 600px) 100vw, (max-width: 960px) 50vw, 400px')} loading="lazy" decoding="async" alt="">
						{now}
						<span class="card-body">@@PILL:{org}@@<span class="card-title">{E(p['title'])}</span></span>
						<span class="card-go" aria-hidden="true"><i class="arrow"></i></span>
					</button>
				</li>''')
    links=''.join(f'<a class="chip-link" href="{E(l["href"])}" target="_blank" rel="noopener noreferrer"><i class="fa {label(l)[1]}" aria-hidden="true"></i>{label(l)[0]}</a>' for l in sorted((x for x in p['links'] if not x['disabled']), key=lambda x: label(x)[0]!='Video'))
    paras=f'<p>{E(p["intro"])}</p><p class="dlg-sub">Highlights</p><ul class="dlg-points">'+''.join(f'<li>{E(x)}</li>' for x in p['points'])+'</ul>'
    prv=slugs[(i-1)%N]; nxt=slugs[(i+1)%N]
    dialogs.append(f'''
	<dialog id="dlg-{s}" class="dlg" aria-labelledby="dlg-{s}-t">
		<div class="dlg-panel">
			<button type="button" class="dlg-close" data-close aria-label="Close"><span aria-hidden="true">&times;</span></button>
			<figure class="dlg-media">
				<img {img(p['modal_img'],1920,1080,960,'(max-width: 932px) 100vw, 900px')} loading="lazy" decoding="async" alt="{E(p['title'])} screenshot">
				<figcaption class="dlg-count">Project {i+1:02d} / {N:02d}</figcaption>
				@@LABEL:{org}@@
			</figure>
			<div class="dlg-body">
				<h3 id="dlg-{s}-t">{E(p['title'])}</h3>
				<div class="dlg-text">{paras}</div>
			</div>
			<div class="dlg-foot">
				<div class="dlg-links">{links}</div>
				<div class="dlg-nav">
					<button type="button" class="dlg-step" data-step="dlg-{prv}" aria-label="Previous project: {E(P[(i-1)%N]['title'])}"><i class="arrow arrow--left"></i><span>Prev</span></button>
					<button type="button" class="dlg-step" data-step="dlg-{nxt}" aria-label="Next project: {E(P[(i+1)%N]['title'])}"><span>Next</span><i class="arrow"></i></button>
				</div>
			</div>
		</div>
	</dialog>''')

LD_=os.path.join(HERE,'logos','')
def _rd(n): return open(LD_+n,encoding='utf-8').read().strip()
LOGOS={k:_rd(f) for k,f in (('Scopely','scopely-icon.svg'),('Voodoo','voodoo-icon.svg'),('Kwalee','kwalee-icon.svg'),('Super Awesome Hyper Dimensional Team','sahdt-icon.svg'),('Teesside University','teesside-icon.svg'),('ESAT','esat-icon.svg'))}
LOGO_H={'Scopely':.98,'Voodoo':.82,'Kwalee':.87,'Super Awesome Hyper Dimensional Team':.95,'Teesside University':.84,'ESAT':.86,'Iction':.98,'Infinite Games Studios':.98}
SVGICON={k:'<svg class="ico" viewBox="'+vb+'" fill="currentColor" aria-hidden="true"><path d="'+_rd(f)+'"/></svg>' for k,f,vb in (('Unity Engine','unity.path','0 0 24 24'),('Unreal Engine','unreal-u.path','5 4 14 15'))}
SHORT={'Super Awesome Hyper Dimensional Team':'Super Mega Team'}
URL={'Scopely':'https://scopely.com','Voodoo':'https://voodoo.io','Kwalee':'https://kwalee.com','Super Awesome Hyper Dimensional Team':'https://supermegateam.com'}
def nm(o):
    t=E(SHORT.get(o,o))
    return '<a class="org-link" href="'+URL[o]+'" target="_blank" rel="noopener noreferrer">'+t+'</a>' if o in URL else t
GENERIC={'Iction','Infinite Games Studios'}
def logo(org):
    if org in GENERIC: return f'<span class="job-logo job-logo--fa" aria-hidden="true" style="--s:{LOGO_H[org]}"><i class="fa fa-gamepad"></i></span>'
    return f'<span class="job-logo" aria-hidden="true" style="--s:{LOGO_H[org]}">{LOGOS[org]}</span>' if org in LOGOS else ''
def job(w):
    techs=[b for b in w['bullets'] if b.lower().startswith('technologies:')]
    rest=[b for b in w['bullets'] if b not in techs]
    chips=''
    if techs:
        items=[x.strip()[0].upper()+x.strip()[1:] for x in techs[0].split(':',1)[1].rstrip('.').split(',') if x.strip()]
        wide=[len(x)>=16 for x in items]
        nn=wide.count(False)
        solo=max((k for k,w in enumerate(wide) if not w),default=-1) if nn%2 else -1
        chips='<ul class="tech" aria-label="Technologies">'+''.join('<li'+(' class="is-wide"' if wide[k] or k==solo else '')+f'>{E(x)}</li>' for k,x in enumerate(items))+'</ul>'
    lis=''.join(f'<li>{E(b)}</li>' for b in rest)
    return f'''
				<li class="job" data-reveal>
					<span class="job-node" aria-hidden="true"></span>
					<div class="job-side">
						<p class="job-dates">{E(w['dates'].replace(' - ',' – ')).replace('Present','<span class="now">Present</span>')}</p>
						<h3 class="job-org" style="--n:{len(SHORT.get(w['org'],w['org']))};--lw:{2 if (w['org'] in LOGOS or w['org'] in GENERIC) else 0}">{logo(w['org'])}{nm(w['org'])}</h3>
						{('<p class="job-full">'+E(w['org'])+'</p>') if w['org'] in SHORT else ''}<p class="job-role">{E(w['role'])}</p>
					</div>
					<div class="job-main">
						<ul class="job-points">{lis}</ul>
						{chips}
					</div>
				</li>'''
jobs=''.join(job(w) for w in d['work'])

def edu_item(e):
    grade,_,rest=e['text'].partition('. ')
    m=re.search(r'^(.*?)\s*\((\d+)%\)',grade)
    label_,pct=(m.group(1),m.group(2)) if m else (grade,None)
    subjects='<ul class="tech tech--wide" aria-label="Subjects">'+''.join(f'<li>{E(x.strip())}</li>' for x in rest.rstrip('.').split(', ') if x.strip())+'</ul>'
    gb=f'<div class="grade"><div class="grade-top"><strong>{pct}%</strong><span>{E(label_)}</span></div><div class="grade-bar"><i style="--w:{pct}%"></i></div></div>' if pct else ''
    return f'''
				<li class="job" data-reveal>
					<span class="job-node" aria-hidden="true"></span>
					<div class="job-side">
						<p class="job-dates">{E(e['dates'].replace(' - ',' – '))}</p>
						<h3 class="job-org" style="--n:{len(e['org'])};--lw:{2 if (e['org'] in LOGOS or e['org'] in GENERIC) else 0}">{logo(e['org'])}{nm(e['org'])}</h3>
						<p class="job-role">{E(e['role'])}</p>
					</div>
					<div class="job-main">
						{gb}
						{subjects}
					</div>
				</li>'''
edu=''.join(edu_item(e) for e in d['edu'])

sk=d['skills']
core=sk[0]['groups'][0]['items']; also=sk[1]['groups'][0]['items']
soft=sk[2]['groups'][0]['items']; langs=[x.replace(' - ',' – ') for x in sk[2]['groups'][1]['items']]
ICONS={'Data Structures':'database','Algorithms':'calculator','SOLID':'th-large','Dependency Injection':'share-alt','Code Review':'search','Mentoring':'graduation-cap','Addressables / Asset Bundles':'archive','Async Programming':'paper-plane','Automated Testing':'check-square','CI/CD (Jenkins)':'cogs','Crash Monitoring (Bugsnag)':'exclamation-triangle','Agile':'repeat','Unreal Engine':'cube','C++':'code','Debugging':'bug','Profiling':'area-chart','Testing':'check-square-o','Build & Release':'rocket','Internal Tools':'wrench','DOTween':'play-circle','Jira':'tasks','Notion':'file-text-o','UML':'share-alt','Shaders (Basic)':'paint-brush','AI-assisted Development':'magic','Server-side Support':'cloud','Collaboration':'users','Communication':'comments','Problem Solving':'bullseye','Adaptability':'random','Task Estimation':'calendar','Agile Workflow':'repeat','Ownership':'flag','Attention to Detail':'eye','English – Professional':'globe','Spanish – Native':'globe','Unity Engine':'cube','C#':'code','OOP':'sitemap','Optimisation':'tachometer','Code Architecture':'cubes','Design Patterns':'puzzle-piece','A/B Testing':'flask','Analytics':'pie-chart','Live Operations':'refresh','SDK Integrations':'plug','iOS / Android':'mobile','Git / Version Control':'git-square','Gameplay / UI Systems':'gamepad'}
GROUPS=[('Engine &amp; Code',['Unity Engine','Unreal Engine','C#','C++','Shaders (Basic)','DOTween','OOP','Code Architecture','Design Patterns','SOLID','Dependency Injection','Data Structures','Algorithms','Async Programming','Gameplay / UI Systems','Addressables / Asset Bundles']),
('Quality &amp; Live Ops',['Optimisation','Profiling','Debugging','Automated Testing','Code Review','Crash Monitoring (Bugsnag)','Mentoring','Live Operations','A/B Testing','Analytics','SDK Integrations','Server-side Support']),
('Tools &amp; Pipeline',['Git / Version Control','Build & Release','CI/CD (Jenkins)','iOS / Android','Jira','Internal Tools','Agile','AI-assisted Development'])]
assert sorted(sum((g[1] for g in GROUPS),[]))==sorted(core+also),'skills mismatch'
def amp(t): return t.replace('&amp;','<span class="amp">&amp;</span>')
def ico(x): return SVGICON.get(x) or '<i class="fa fa-'+ICONS.get(x,'circle')+'" aria-hidden="true"></i>'
def cells(items,start=0):
    return ''.join(f'<li style="--i:{start+n}">{ico(x)}<span>{amp(E(x))}</span></li>' for n,x in enumerate(items))
skill_rows='\n\t\t\t\t\t'.join(f'<div class="skill-row"><dt><span>{amp(l)}</span></dt><dd><ul class="cells">{cells(it)}</ul></dd></div>' for l,it in GROUPS)
head_meta=open(os.path.join(HERE,'head_meta.html'),encoding='utf-8').read()
LD='{"@context":"https://schema.org","@type":"Person","name":"Javier Pastor Serrano","jobTitle":"Programmer","worksFor":{"@type":"Organization","name":"Scopely"},"url":"https://japthor.github.io/portfolio.html","email":"javierpastorserrano@gmail.com","sameAs":["https://www.linkedin.com/in/javierpastorserrano/","https://github.com/japthor"]}'
head_meta=re.sub(r'\n\s*\n','\n',head_meta).strip()
head_meta=head_meta.replace('Game Programmer Portfolio','Programmer Portfolio')
head_meta=re.sub(r'game programmer','programmer',head_meta,flags=re.I)
head_meta=re.sub(r'(<meta name="description" content=")[^"]*',r'\1Portfolio of Javier Pastor Serrano, a programmer with 6+ years building interactive experiences. Features and systems used by millions of users.',head_meta)
head_meta=re.sub(r'(<meta (?:property|name)="(?:og|twitter):description" content=")[^"]*',r'\1Programmer with 6+ years building interactive experiences. Features and systems used by millions of users.',head_meta)
c=d['contact']; email=c.get('Email me at'); phone=c.get('Call me at'); loc=c.get('Where to find me')
phone_fmt=phone.replace('(+34)','+34 ')
phone_fmt=re.sub(r'(\+34 )(\d{3})(\d{3})(\d{3})',r'\1\2 \3 \4',phone_fmt)
import base64
phone_b64=base64.b64encode(phone_fmt.encode()).decode()
small=''.join(f'<img {img(P[i]["thumb"],1200,675,800,"(max-width: 980px) 32vw, 280px")} alt="" decoding="async">' for i in (1,2,3,4))
collage=f'<figure class="tile-big"><img {img(P[0]["thumb"],1200,675,800,"(max-width: 980px) 94vw, 560px")} alt="" fetchpriority="high" decoding="async"><span class="card-now">Current</span></figure>'+small
title_words=' '.join(f'<span class="word"><span class="word-in" style="--i:{i}">{w}</span></span>' for i,w in enumerate('Javier Pastor Serrano'.split()))

page=f'''<!DOCTYPE html>
<html lang="en">
<head>
	<meta charset="utf-8">
	<script type="application/ld+json">{LD}</script>
	<title>Javier Pastor Serrano | Programmer Portfolio</title>
	{head_meta}
	<meta name="viewport" content="width=device-width, initial-scale=1">
	<meta name="theme-color" content="#121212">
	<link rel="preload" href="fonts/archivo/archivo-latin-subset.woff2" as="font" type="font/woff2" crossorigin>
	<link rel="preload" href="css/font-awesome/fonts/fontawesome-webfont.woff?v=4.2.0" as="font" type="font/woff" crossorigin>
	<link rel="stylesheet" href="css/font-awesome/css/font-awesome.min.css">
	<link rel="stylesheet" href="css/site.css?v=1794321394">
	<link rel="icon" type="image/svg+xml" href="favicon.svg">
	<link rel="icon" type="image/png" sizes="32x32" href="favicon.png">
	<link rel="apple-touch-icon" href="apple-touch-icon.png">
</head>
<body>
	<a class="skip" href="#work">Skip to projects</a>
	<div class="progress" aria-hidden="true"></div>

	<span id="top"></span>
	<header class="site-header">
		<div class="wrap header-inner">
			<a class="brand" href="#top"><span class="pixel" aria-hidden="true"></span>Javier Pastor Serrano<span class="brand-sub">Portfolio</span></a>
			<button type="button" class="nav-toggle" aria-expanded="false" aria-controls="site-nav"><span class="nav-toggle-bars" aria-hidden="true"></span><span class="sr-only">Menu</span></button>
			<nav id="site-nav" class="site-nav" aria-label="Main">
				<a href="#intro">Home</a>
				<a href="#work">Work</a>
				<a href="#experience">Experience</a>
				<a href="#about">About</a>
				<a href="#contact">Contact</a>
				<a class="nav-cv" href="{d['cv']}" target="_blank" rel="noopener noreferrer">CV</a>
			</nav>
		</div>
	</header>

	<main>
		<section class="hero" id="intro">
			<div class="wrap hero-inner">
				<div class="hero-copy">
					<h1 class="hero-title" aria-label="Javier Pastor Serrano">{title_words}</h1>
					<p class="hero-role" data-hero style="--d:300ms">Programmer <span class="role-sep" aria-hidden="true">·</span> Games <span class="amp">&amp;</span> Live Products</p>
					<p class="hero-lede" data-hero style="--d:380ms">With 6+ years building interactive experiences, I create features and systems used by millions of users. Currently working on Monopoly GO! at Scopely.</p>
					<div class="hero-ctas" data-hero style="--d:460ms">
						<a class="btn btn-ghost" href="#work">See projects</a>
						<a class="btn btn-ghost" href="{d['cv']}" target="_blank" rel="noopener noreferrer">Download CV</a>
						<a class="btn btn-ghost" href="#contact">Contact me</a>
					</div>
				</div>
				<div class="hero-collage" aria-hidden="true">{collage}</div>
			</div>
		<a class="scroll-hint" href="#work" aria-label="Scroll to projects"><span></span></a>
		</section>

		<section id="work" class="section section-work">
			<div class="wrap">
				<div class="section-head">
					<h2 class="section-title" data-reveal>Work</h2>
				</div>
				<ul class="cards">{''.join(cards)}
				</ul>
			</div>
		</section>

		<section id="experience" class="section section-exp">
			<div class="wrap">
				<div class="section-head">
					<h2 class="section-title" data-reveal>Experience</h2>
					</div>
				<ol class="jobs">{jobs}
				</ol>
				</div>
		</section>

		<section id="education" class="section section-edu">
			<div class="wrap">
				<div class="section-head">
					<h2 class="section-title" data-reveal>Education</h2>
				</div>
				<ol class="jobs">{edu}
				</ol>
			</div>
		</section>

		<section id="about" class="section section-about">
			<div class="wrap">
				<div class="about-top">
					<figure class="about-figure" data-reveal>
						<img class="about-photo" src="images/profile-pic.webp" width="640" height="640" loading="lazy" decoding="async" alt="Javier Pastor Serrano">
					</figure>
					<div class="about-copy">
						<h2 class="section-title" data-reveal>About</h2>
						<p class="about-text" data-reveal>{E(d['about'])}</p>
						<div class="about-links" data-reveal>
							<a class="btn btn-line" href="{d['cv']}" target="_blank" rel="noopener noreferrer"><i class="fa fa-file-text-o" aria-hidden="true"></i>CV</a>
							<a class="btn btn-line" href="{li}" target="_blank" rel="noopener noreferrer"><i class="fa fa-linkedin" aria-hidden="true"></i>LinkedIn</a>
							<a class="btn btn-line" href="{gh}" target="_blank" rel="noopener noreferrer"><i class="fa fa-github" aria-hidden="true"></i>GitHub</a>
						</div>
					</div>
				</div>
				<dl class="skill-rows" data-reveal>
					{skill_rows}
					<div class="skill-row"><dt>Soft skills</dt><dd><ul class="cells">{cells(soft)}</ul></dd></div>
					<div class="skill-row"><dt>Languages</dt><dd><ul class="cells">{cells(langs)}</ul></dd></div>
				</dl>
			</div>
		</section>

		<section id="contact" class="section section-contact">
			<div class="contact-deco contact-deco--l" aria-hidden="true"><i></i><i></i><i></i><i></i></div><div class="contact-deco contact-deco--r" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
			<div class="wrap">
				<div class="contact-card">
					<h2 class="contact-title" data-reveal>Let&rsquo;s talk!</h2>
					<p class="contact-lead" data-reveal>{E(d['contact_lead'])}</p>
					<div class="contact-actions" data-reveal>
						<a class="btn btn-red contact-mail" href="mailto:{email}"><i class="fa fa-envelope-o" aria-hidden="true"></i>{email}</a>
						<button type="button" class="btn btn-ghost phone-btn" data-p="{phone_b64}"><i class="fa fa-phone" aria-hidden="true"></i><span>Show phone</span></button>
						<a class="btn btn-ghost" href="{li}" target="_blank" rel="noopener noreferrer"><i class="fa fa-linkedin" aria-hidden="true"></i>LinkedIn</a>
						<button type="button" class="btn btn-ghost ref-btn" data-mail="{email}"><i class="fa fa-users" aria-hidden="true"></i><span aria-live="polite">References</span></button>
					</div>
					<div class="contact-meta" data-reveal><div><small>Based in</small><b><i class="fa fa-map-marker" aria-hidden="true"></i>{E(loc)}</b></div><div><small>Local time</small><b><i class="fa fa-clock-o" aria-hidden="true"></i><span class="local-time">--:--</span></b></div><div><small>Status</small><b><span class="pixel" aria-hidden="true"></span>Open to new roles</b></div></div>
				</div>
			</div>
		</section>
	</main>

	<footer class="site-footer">
		<div class="wrap footer-inner">
			<p>&copy; 2026 Javier Pastor Serrano</p>
			<a href="#top">Back to top<i class="fa fa-arrow-up" aria-hidden="true"></i></a>
		</div>
	</footer>
{''.join(dialogs)}

	<script src="js/site.js?v=1794321394" defer></script>
</body>
</html>
'''
import json as _j,re as _re
_IC=_j.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'icons.json')))
_used=set(_re.findall(r'<i class="fa fa-([a-z0-9-]+)"(?: aria-hidden="true")?></i>',page))|{'arrow-up-right'}
assert _used<=set(_IC),_used-set(_IC)
page=_re.sub(r'<i class="fa fa-([a-z0-9-]+)"(?: aria-hidden="true")?></i>',lambda m:'<svg class="ico" aria-hidden="true"><use href="#i-'+m.group(1)+'"/></svg>',page)
import re as _r2
_ORGSHORT={'Super Awesome Hyper Dimensional Team':'Super Mega Team'}
_orgs=sorted(set(_r2.findall(r'@@(?:PILLNOW|PILL|LABEL):([^@]+)@@',page)))
_LG={}
for _o in _orgs:
    _m=_r2.search(r'<svg[^>]*viewBox="([^"]+)"[^>]*>(.*)</svg>',LOGOS[_o],_r2.S); _LG[_o]=(_m.group(1),_m.group(2),'l-'+_r2.sub(r'[^a-z0-9]+','-',_o.lower()).strip('-'))
def _mk(kind):
    def f(m):
        o=m.group(1); vb,_,i=_LG[o]
        lg='<svg class="org-logo" viewBox="'+vb+'" aria-hidden="true"><use href="#'+i+'"/></svg>'
        nm=_ORGSHORT.get(o,o)
        if kind=='PILLNOW': return '<span class="card-org card-org--now">'+lg+nm+' <span class="now-sep" aria-hidden="true">&middot;</span> Now</span>'
        if kind=='PILL': return '<span class="card-org">'+lg+nm+'</span>'
        if o in URL: return '<a class="dlg-org" href="'+URL[o]+'" target="_blank" rel="noopener noreferrer" aria-label="'+nm+' website (opens in a new tab)">'+lg+nm+'<svg class="ico" aria-hidden="true"><use href="#i-arrow-up-right"/></svg></a>'
        return '<p class="dlg-org">'+lg+nm+'</p>'
    return f
page=_r2.sub(r'@@PILLNOW:([^@]+)@@',_mk('PILLNOW'),page); page=_r2.sub(r'@@PILL:([^@]+)@@',_mk('PILL'),page); page=_r2.sub(r'@@LABEL:([^@]+)@@',_mk('LABEL'),page)
assert '@@' not in page
_sprite='<!-- Icons: Phosphor Icons, MIT licence, https://phosphoricons.com -->\n\t<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'+''.join('<symbol id="i-'+k+'" viewBox="0 0 256 256" fill="currentColor">'+_IC[k]+'</symbol>' for k in sorted(_used))+''.join('<g id="'+i+'">'+inner+'</g>' for _,inner,i in _LG.values())+'</defs></svg>'
page=page.replace('<body>\n','<body>\n\t'+_sprite+'\n',1)
page=_re.sub(r'\t<link rel="preload" href="css/font-awesome[^\n]*\n','',page)
page=_re.sub(r'\t<link rel="stylesheet" href="css/font-awesome[^\n]*\n','',page)
assert 'fa fa-' not in page and 'font-awesome' not in page
page=page.replace(d['cv']+'"', d['cv']+'?v='+str(int(os.path.getmtime(os.path.join(os.path.dirname(HERE),d['cv']))))+'"')  # a new CV is never served from an old cache
page=_re.sub(r'(site\.(?:css|js)\?v=)\d+', lambda m: m.group(1)+str(int(time.time())), page)  # cache-bust on every build
ROOT=os.path.dirname(HERE)
open(os.path.join(ROOT,'portfolio.html'),'w',encoding='utf-8').write(page)
nf=os.path.join(ROOT,'404.html'); s4=open(nf,encoding='utf-8').read()
open(nf,'w',encoding='utf-8').write(_re.sub(r'site\.css(\?v=\d+)?"','site.css?v='+str(int(time.time()))+'"',s4))  # the 404 page gets the current stylesheet too
sm=os.path.join(ROOT,'sitemap.xml'); s=open(sm,encoding='utf-8').read()
open(sm,'w',encoding='utf-8').write(_re.sub(r'<lastmod>[^<]*</lastmod>','<lastmod>'+datetime.date.today().isoformat()+'</lastmod>',s))
print('written', len(page))
