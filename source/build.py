import re
import os,json,html,shutil,re,sys,random
from urllib.parse import quote
sys.path.insert(0,'content')
from dhams import DHAMS
from places import PLACES
from guides import G
import more
from guides import G,FAQS,REG,HELI,ul,table
from more import HI

SITE="https://tarunsbh.github.io/chardham"   # canonical address
# Defaults for assets/config.js. Email is left blank for the owner to fill in there.
CFG=dict(brand="Char Dham Yatra",whatsapp="919555009712",phone="+919555009712",email="",address="Delhi NCR, India",hours="",instagram="",facebook="",youtube="")
TODAY="2026-12-31"; OUT="dist/chardham"
e=html.escape
REPO=os.environ.get('SITE_REPO','')
shutil.rmtree('dist',ignore_errors=True); os.makedirs(OUT+'/assets')

def art(name,sky1,sky2,peak,temple,seed):
    r=random.Random(seed)
    def ridge(y,amp,col):
        return f"<path fill='{col}' d='M0 900 "+" ".join(f"L{x} {y-r.random()*amp:.0f}" for x in range(0,1650,150))+" L1600 900Z'/>"
    t={"kedarnath":"<path d='M690 720V560h40l70-90 70 90h40v160zM770 470l30-50 30 50z'/>",
       "badrinath":"<path d='M670 720V570h70v-60q60-70 120 0v60h70v150zM785 470l15-40 15 40z'/>",
       "gangotri":"<path d='M700 720V580h30q20-90 70-130 50 40 70 130h30v140z'/>",
       "yamunotri":"<path d='M710 720V590l90-80 90 80v130zM760 510q40-90 80 0z'/>"}.get(temple,"")
    open(f'{OUT}/assets/{name}.svg','w').write(f"<svg xmlns='http://www.w3.org/2000/svg' width='1600' height='900' viewBox='0 0 1600 900' preserveAspectRatio='xMidYMid slice'><defs><linearGradient id='s' x1='0' y1='0' x2='0' y2='1'><stop stop-color='{sky1}'/><stop offset='1' stop-color='{sky2}'/></linearGradient></defs><rect width='1600' height='900' fill='url(#s)'/><circle cx='1250' cy='180' r='46' fill='#ffe2b0'/><path fill='{peak}' d='M80 900L520 250l130 150L820 120l200 290 110-120 420 610z'/><path fill='#fdf7ec' d='M820 120l95 138-55-20-38 45-35-50-55 30zM520 250l68 79-52-10-30 38-40-42z'/>"
       +ridge(690,110,'#21425a')+ridge(800,90,'#10283a')+f"<g fill='#d99135'>{t}</g>"+ridge(900,120,'#07182a')+"</svg>")
art('home','#111b45','#e79a5c','#8796b8','kedarnath',1)
art('yamunotri','#1d3b63','#e8b98a','#90a3bd','yamunotri',7)
art('gangotri','#0f4461','#bfe0e0','#8fb0bf','gangotri',11)
art('kedarnath','#1a1740','#d9775a','#8b88ad','kedarnath',3)
art('badrinath','#22305c','#f0b45f','#9a9bb8','badrinath',5)
art('hills','#163a4a','#d8c6a2','#8da6a8','',9)
PHOTO={}; AI=set()
# AI-generated illustrations already used (and labelled) on the live site
for slug,f in [("haridwar","haridwar-aarti-960.webp"),("rishikesh","rishikesh-bridge-960.webp")]:
    src=os.path.join(REPO,'assets/images/kumbh',f)
    if REPO and os.path.exists(src): shutil.copy(src,f'{OUT}/assets/{f}'); PHOTO[slug]=f; AI.add(slug)
# Your own licensed photos: put photos/<page>.jpg beside build.py and rebuild
if os.path.isdir('photos'):
    for f in os.listdir('photos'): shutil.copy('photos/'+f,f'{OUT}/assets/{f}'); k=f.rsplit('.',1)[0]; PHOTO[k]=f; AI.discard(k)
# Wikimedia Commons photos. Credits page links each author and licence.
C={"kedarnath":"Kedarnath_Temple_with_Snow_Covered_Mountains_in_Background.jpg","badrinath":"Badrinath_Temple,_Uttarakhand_(Photo-_Vishwanath_Negi).jpg","gangotri":"Gangotri_temple.jpg","yamunotri":"Yamunotri_temple_and_ashram.jpg",
"haridwar":"Har_Ki_Pauri_l_Haridwar.jpg","devprayag":"Devprayag_Confluence.jpg","mana-village":"Mana_village(gram).jpg","chopta":"Tungnath_temple.jpg","triyuginarayan":"Triyuginarayan_Temple,_Rudraprayag,_Uttarakhand.jpg","home":"Kedarnath_temple_view.jpg",
"room":"Modern_double_bed_in_a_decorated_hotel_room.jpg","guesthouse":"Room_of_The_Calm_Cottages_Nathuakhan_-_panoramio.jpg","cottage":"Oaks_Cottage.jpg","dorm":"WRA_Dorm.jpg","cab":"Toyota_Innova_Crysta.jpg","bus":"RSRTC_Volvo_Bus_Jodhpur_To_Delhi.jpg","train":"Ganga_Gomti_Express.jpg","aarti":"Evening_prayers_at_Har-Ki-Pairi_Ghat_in_Haridwar.jpg"}
GALLERY={"yamunotri":["Yamunotri_temple_and_ashram.jpg","Yamunotri.jpg"],"gangotri":["Gangotri_temple.jpg","Gangotri_temple_in_Uttarakhand..jpg"],
"kedarnath":["Kedarnath_temple_view.jpg","Kedarnath_Temple_-_OCT_2014.jpg","Kedarnath_Temple_in_Rainy_season.jpg"],"badrinath":["Badrinath_Temple_Aesthetic_View.jpg","Badrinath_temple.jpg","Badrinath_Temple_(front_view).JPG"]}
for slug,key in {"private-taxi":"cab","road-travel":"cab","bus-travel":"bus","how-to-reach-char-dham":"train","stay-haridwar":"room","stay-guptkashi":"guesthouse","stay-harsil":"cottage","stay-sonprayag":"dorm"}.items(): C[slug]=C[key]
C.update({"tungnath":"Tungnath_temple.jpg","hemkund-sahib":"Hemkunt_Sahib_06.JPG","valley-of-flowers":"Valley_of_flowers_National_Park_04.JPG"})
PG={"rishikesh":["Lakshman_Jhula_Hanging_Bridge,_Rishikesh,_India.jpg","Laxman_Jhula,_Rishikesh,_Uttaranchal.jpg","Rishikesh,_Lakshman_Jhula.jpg"],
"hemkund-sahib":["Hemkunt_Sahib_06.JPG","Hemkunt-003.jpg"],
"valley-of-flowers":["Valley_of_flowers_National_Park_04.JPG","Valley_of_flowers.JPG","Vbf_13.JPG"]}
GALLERY["kedarnath"]+=["Side_view_of_Kedarnath_Temple.jpg","Majestic_and_Serene_Kedarnath_temple.jpg","Kedarnath_temple_in_uttarakhand.jpg"]
def gallery(title,files,alt): return sec(f"<h2>{title}</h2><div class='gallery'>"+"".join(f"<figure>{photo('home',alt,url=commons(f,960))}</figure>" for f in files)+"</div><p class='meta'><a href='{p}photo-credits/index.html'>Photo credits</a></p>")
def commons(f,w): return "https://commons.wikimedia.org/wiki/Special:FilePath/"+quote(f,safe="")+f"?width={w}"
def fallback(k): return (k if k in('yamunotri','gangotri','kedarnath','badrinath','home') else 'hills')+'.svg'
def psrc(k,p,w=960): return commons(C[k],w) if k in C else p+'assets/'+img(k)
def photo(k,alt,p='{p}',w=960,url=None):
    fb=p+'assets/'+fallback(k)
    u=url or psrc(k,p,w)
    rs=f' srcset="{u.replace(f"width={w}","width=480")} 480w, {u} {w}w" sizes="(max-width:700px) 90vw, 400px"' if 'width=' in u else ''
    return f"<img src=\"{u}\"{rs} decoding=\"async\" alt=\"{e(alt)}\" loading=\"lazy\" width=\"1600\" height=\"1000\" onerror=\"this.onerror=null;this.removeAttribute('srcset');this.src='{fb}'\">"
def img(k): return PHOTO.get(k) or (k+'.svg' if os.path.exists(f'{OUT}/assets/{k}.svg') else 'hills.svg')
def cap(k): return '' if k in C else 'Illustration' if img(k).endswith('.svg') else 'AI-generated illustration' if k in AI else ''

GEN="Namaste! I would like information about Char Dham Yatra packages. Please help me plan my journey."
def u(slug,p): return p+(slug+'/' if slug else '')+'index.html'
def wa(msg,label="Enquire on WhatsApp",url=False,cls="btn wa"):
    return f"<a class='{cls}' href='https://wa.me/{CFG['whatsapp']}?text={quote(msg)}' data-wa=\"{e(msg)}\"{' data-url=1' if url else ''} rel='noopener'>{label}</a>"
def mail(subj,label="Email enquiry",cls="btn ghost",show=False):
    hide='' if CFG['email'] else " style='display:none'"
    return f"<a class='{cls}' href='mailto:{CFG['email']}?subject={quote(subj)}' data-mail=\"{e(subj)}\"{' data-show=1' if show else ''}{hide}>{label}</a>"
NAV=[("","Home"),("char-dham","Char Dham"),("yatra-packages","Yatra Packages"),("do-dham-yatra","Do Dham"),("ek-dham-yatra","Ek Dham"),("helicopter-yatra","Helicopter"),("char-dham-yatra-registration","Registration"),("travel-guide","Travel Guide"),("destinations","Destinations"),("hotels-stays","Hotels &amp; Stays"),("char-dham-yatra-faq","FAQs"),("travel-tips","Trip Tips"),("find-your-package","Find Package"),("information-centre","All Information"),("hi","हिन्दी"),("about-us","About"),("contact-us","Contact")]
PAGES={}
def faqhtml(f): return "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q,a in f)
def faqld(f): return {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in f]}
def cta(p,msg): return f"<section class='dark'><div class='wrap'><h2>Your Sacred Journey Begins With One Conversation.</h2><p>Tell us your travel plans and let us help you explore the right Char Dham Yatra journey.</p><br><div class='btns'>{wa(msg,'Plan Your Yatra on WhatsApp')}{mail('Char Dham Yatra enquiry','Send an Email Enquiry')}<a class='btn' href='{u('plan-your-yatra',p)}'>Use the trip planner</a></div></div></section>"
def page(slug,title,desc,body,h1=None,lead="",hero="hills",faq=(),msg=GEN,sources=(),ld=(),kind="WebPage",lang="en-IN"):
    p='../' if slug else ''
    url=SITE+'/'+(slug+'/' if slug else '')
    main={"@type":kind,"name":title,"headline":title,"description":desc,"url":url,"dateModified":TODAY}
    if kind=="Article": main["author"]={"@type":"Organization","name":CFG['brand']+" editorial team"}
    graph=[main,*ld]
    if slug: graph.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":SITE+'/'},{"@type":"ListItem","position":2,"name":h1 or title,"item":url}]})
    if faq: graph.append(faqld(faq))
    nav="".join(f"<a href='{u(s,p)}'>{n}</a>" for s,n in NAV)
    explore='' if slug else "<a class='btn' href='char-dham/index.html'>Explore Char Dham</a>"
    hk_=hero if slug else 'kedarnath'; fb_=f"url('{p}assets/{fallback(hero)}')"
    herocss=f"<style>.hero{{background-image:url('{psrc(hk_,p,1600)}'),{fb_}}}@media(max-width:700px){{.hero{{background-image:url('{psrc(hk_,p,800)}'),{fb_}}}}}</style>"
    herohtml=f"<div class='hero{'' if slug else ' home'}'><span class='cap'>{cap(hero)}</span><div class='wrap'><p class='eyebrow'>Char Dham Yatra 2027 · Uttarakhand</p><h1>{e(h1 or title)}</h1><p class='lead'>{e(lead or desc)}</p><div class='btns'>{explore}{wa(msg,'Plan Your Yatra on WhatsApp',bool(slug))}{mail(title+' enquiry')}</div></div></div>"
    bc=f"<div class='wrap bc'><a href='{u('',p)}'>Home</a> › {e(h1 or title)}</div>" if slug else ""
    fq=f"<section><div class='wrap'><h2>Frequently asked questions</h2>{faqhtml(faq)}</div></section>" if faq and slug!='char-dham-yatra-faq' else ""
    src=("<section><div class='wrap'><h3>Official sources</h3><ul style='padding-left:20px'>"+"".join(f"<li><a href='{a}' rel='noopener'>{b}</a></li>" for a,b in sources)+"</ul></div></section>") if sources else ""
    body=body.replace('{p}',p)
    ldj=json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False).replace('<','\\u003c')
    PAGES[slug]=f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title if CFG['brand'] in title else title+' | '+CFG['brand'])}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:type" content="website"><meta name="theme-color" content="#0b2a20"><meta property="og:image" content="{commons(C['kedarnath'],1280)}"><link rel="icon" href="{p}assets/favicon.svg"><link rel="stylesheet" href="{p}assets/style.css"><script type="application/ld+json">{ldj}</script>{herocss}</head><body>
<header><div class="wrap bar"><a class="brand" href="{u('',p)}">Char Dham <b>Yatra</b></a>{wa(GEN,'WhatsApp',False,'hbtn')}{mail('Char Dham enquiry','Email','hbtn')}<input type="checkbox" id="mt" aria-label="Menu"><label class="hbtn" for="mt">☰ Menu</label><nav aria-label="Main">{nav}</nav></div></header>
<main>{herohtml}{bc}{body}{fq}{src}{cta(p,msg)}</main>
<footer><div class="wrap grid"><div><b>{CFG['brand']}</b><p>Independent private travel service based in Delhi NCR. Not a government, temple committee or official registration website.</p><p>Page updated {TODAY}. Written by the {CFG['brand']} editorial team.</p></div><div><a href="{u('yamunotri-yatra',p)}">Yamunotri</a><a href="{u('gangotri-yatra',p)}">Gangotri</a><a href="{u('kedarnath-yatra',p)}">Kedarnath</a><a href="{u('badrinath-yatra',p)}">Badrinath</a><a href="{u('char-dham-opening-dates',p)}">Opening dates</a></div><div><a href="{u('travel-blog',p)}">Travel blog</a><a href="{u('temple-guides',p)}">Temple guides</a><a href="{u('pilgrimage-guides',p)}">Pilgrimage guides</a><a href="{u('video-guides',p)}">Video guides</a><a href="{u('latest-updates',p)}">Latest updates</a><a href="{u('privacy-and-terms',p)}">Privacy and terms</a><a href="{u('photo-credits',p)}">Photo credits</a><a href="{u('how-booking-works',p)}">How booking works</a><a href="{u('cancellation-policy',p)}">Cancellation</a><a href="{u('refund-policy',p)}">Refunds</a><a href="{u('grievance-redressal',p)}">Grievance</a></div><div>{wa(GEN,'WhatsApp us')}<br><br>{mail('Char Dham enquiry','Email us')}<a data-tel href="tel:{CFG['phone']}">Call us</a></div></div></footer>
<div class="dock"><a data-tel href="tel:{CFG['phone']}">📞 Call</a>{wa(GEN,'💬 WhatsApp',False,'dwa')}<a href="{u('plan-your-yatra',p)}">📝 Plan trip</a></div><script src="{p}assets/config.js"></script><script src="{p}assets/site.js" defer></script></body></html>"""

def lk(s):
    k=s[:-5] if s.endswith('-yatra') else s
    if k in C or k in PHOTO: return k
    if s.startswith('stay-') and (s[5:] in C or s[5:] in PHOTO): return s[5:]
    return None
def sec(inner,cls=""): return f"<section class='{cls}'><div class='wrap'>{inner}</div></section>"
def links(items): return "<div class='grid'>"+"".join(f"<a class='card' href='{{p}}{s}/index.html'>{photo(lk(s),t) if lk(s) else ''}<div><h3>{e(t)}</h3><span class='meta'>{e(d)}</span></div></a>" for s,t,d in items)+"</div>"
def sel(n,opts): return f"<label>{n}<select name='{n}'>"+"".join(f"<option>{o}</option>" for o in opts)+"</select></label>"
def inp(n,t="text",extra=""): return f"<label>{n}<input type='{t}' name='{n}' {extra}></label>"
def planner(short=False,yatra=None,dest=None):
    yo=["Complete Char Dham","Do Dham","Ek Dham","Kedarnath Helicopter","Customised Yatra"]
    do=["All four","Kedarnath + Badrinath","Yamunotri + Gangotri","Yamunotri","Gangotri","Kedarnath","Badrinath","Not sure"]
    if yatra: yo.remove(yatra); yo.insert(0,yatra)
    if dest: do.remove(dest); do.insert(0,dest)
    f=inp("Your name",extra="required autocomplete='name'")+inp("Phone","tel","autocomplete='tel'")+inp("Email","email","autocomplete='email'")+inp("Starting city",extra="required")+sel("Yatra",yo)+sel("Destinations",do)+inp("Travel date","date")+inp("Total travellers","number","min='1' max='200' required")
    if not short: f+=inp("Number of days","number","min='1' max='40'")+inp("Adults","number","min='0'")+inp("Children","number","min='0'")+inp("Senior citizens","number","min='0'")+sel("Budget range",["Not sure yet","Under ₹20,000 per person","₹20,000 to ₹40,000","₹40,000 to ₹75,000","Above ₹75,000"])+sel("Transport preference",["No preference","Private car or SUV","Tempo traveller","Coach or bus","Helicopter where possible"])+sel("Accommodation preference",["No preference","Budget","Standard hotel","Premium","Dharamshala or ashram","Homestay","Camp"])
    hide='' if CFG['email'] else " style='display:none'"
    f+=f"<label class='full'>Special requirements<textarea name='Special requirements' rows='3'></textarea></label><div class='full btns'><button class='btn wa' value='wa'>Send on WhatsApp</button><button class='btn' value='mail' data-mail='1'{hide}>Prepare email</button></div><p class='full meta'>This site stores nothing. Press Send in WhatsApp or your email app to deliver the enquiry.</p><p class='status full' role='status'></p>"
    return f"<form class='planner'>{f}</form>"

FULL=["Haridwar to Barkot","Yamunotri darshan","Barkot to Uttarkashi","Gangotri darshan","Uttarkashi to Guptkashi","Trek to Kedarnath","Return from Kedarnath","Drive to Badrinath","Badrinath and Mana","To Rudraprayag","To Haridwar"]
PK=[ # slug,name,duration,destinations,mode,outline,who,planner yatra,planner destination
("char-dham-yatra-package","Complete Char Dham Yatra","10 to 12 days","All four Dhams","Road + trek",FULL,"Pilgrims who want the whole circuit in one trip.","Complete Char Dham","All four"),
("kedarnath-badrinath-package","Kedarnath Badrinath Do Dham","6 to 7 days","Kedarnath, Badrinath","Road + trek or helicopter",["Haridwar to Guptkashi","Trek to Kedarnath","Return to Guptkashi area","Drive to Badrinath","Darshan and Mana, then Rudraprayag","To Haridwar"],"Those short of a full fortnight who want the Shiva and Vishnu Dhams.","Do Dham","Kedarnath + Badrinath"),
("yamunotri-gangotri-package","Yamunotri Gangotri Do Dham","6 to 7 days","Yamunotri, Gangotri","Road + trek",["Haridwar to Barkot","Yamunotri darshan","To Uttarkashi","Gangotri via Harsil","Return to Uttarkashi","To Haridwar"],"A river-goddess pilgrimage with only one walk.","Do Dham","Yamunotri + Gangotri"),
("kedarnath-yatra-package","Kedarnath Ek Dham","4 to 5 days","Kedarnath","Road + trek",["Haridwar to Guptkashi","Trek to Kedarnath","Darshan and descend","To Haridwar"],"Devotees of Shiva with limited leave.","Ek Dham","Kedarnath"),
("badrinath-yatra-package","Badrinath Ek Dham","4 days","Badrinath","Road",["Haridwar to Joshimath","To Badrinath","Mana, then Rudraprayag","To Haridwar"],"Seniors and families wanting a road-only Dham.","Ek Dham","Badrinath"),
("gangotri-yatra-package","Gangotri Ek Dham","3 to 4 days","Gangotri","Road",["Haridwar to Uttarkashi","Gangotri darshan","To Haridwar"],"A short road pilgrimage to Ganga.","Ek Dham","Gangotri"),
("yamunotri-yatra-package","Yamunotri Ek Dham","3 days","Yamunotri","Road + trek",["Haridwar to Barkot","Yamunotri trek and darshan","To Haridwar"],"A short Dham trip for fit walkers.","Ek Dham","Yamunotri"),
("char-dham-helicopter-package","Char Dham by Helicopter","5 to 6 days","All four Dhams","Helicopter charter from Dehradun",["Dehradun to Yamunotri side","Gangotri","Kedarnath","Badrinath","Return to Dehradun"],"Travellers with little time. Only approved charter operators can fly this; availability and schedule depend on them.","Customised Yatra","All four"),
("kedarnath-helicopter-package","Kedarnath Helicopter Yatra","2 to 4 days","Kedarnath","Road + shuttle helicopter",["Drive to the helipad area","Shuttle flight and darshan","Buffer day and return"],"Road and stay planning around a ticket you book on IRCTC HeliYatra.","Kedarnath Helicopter","Kedarnath"),
("family-char-dham-package","Family Char Dham","12 to 13 days","All four Dhams","Private vehicle",["The full circuit at a gentler pace","An added buffer day","Shorter driving days where rooms allow"],"Families with children or mixed ages.","Complete Char Dham","All four"),
("senior-citizen-char-dham","Senior Citizen Yatra","12 to 14 days","All four or chosen Dhams","Private vehicle; pony, palki or helicopter",["Health check before travel","Rest after each walking day","Palki, pony or helicopter where suitable"],"Older pilgrims cleared by their doctor.","Customised Yatra","Not sure"),
("luxury-char-dham-package","Luxury Char Dham","10 to 12 days","All four Dhams","Private SUV",["The full circuit","Best rooms realistically available at each halt","Private vehicle throughout"],"Comfort-first travellers. Luxury is limited near the shrines.","Complete Char Dham","All four"),
("budget-char-dham-package","Budget Char Dham","10 to 12 days","All four Dhams","Shared coach or bus",["The full circuit","Shared transport","Simple rooms and dharamshalas"],"Cost-conscious pilgrims who can be flexible.","Complete Char Dham","All four"),
("private-char-dham-package","Private Char Dham","Your choice","Your choice","Private vehicle",["Built around your dates","Your own vehicle and pace"],"Couples and families wanting their own schedule.","Customised Yatra","Not sure"),
("group-char-dham-package","Group Char Dham","10 to 12 days","All four Dhams","Tempo traveller or coach",["The full circuit","Rooms and vehicle planned for the group","Agreed meeting points and timings"],"Societies, temple groups and large families.","Complete Char Dham","All four")]

A4="All four Dhams"
def add(s,n,d,dest,mode,it,who,ya="Customised Yatra",de="Not sure"): PK.append((s,n,d,dest,mode,it,who,ya,de))
add("char-dham-from-delhi-package","Char Dham from Delhi","12 to 13 days",A4,"Road + trek",["Delhi to Haridwar"]+FULL+["Haridwar to Delhi"],"Travellers starting and ending in Delhi NCR.","Complete Char Dham","All four")
add("do-dham-from-delhi-package","Kedarnath Badrinath from Delhi","8 days","Kedarnath, Badrinath","Road + trek",["Delhi to Haridwar","To Guptkashi","Trek to Kedarnath","Return to Guptkashi area","To Badrinath","To Rudraprayag","To Haridwar","To Delhi"],"Delhi travellers with about a week.","Do Dham","Kedarnath + Badrinath")
add("kedarnath-from-delhi-package","Kedarnath from Delhi","6 days","Kedarnath","Road + trek",["Delhi to Haridwar","To Guptkashi","Trek to Kedarnath","Darshan and descend","To Haridwar","To Delhi"],"A Kedarnath-only trip from Delhi.","Ek Dham","Kedarnath")
add("badrinath-from-delhi-package","Badrinath from Delhi","5 to 6 days","Badrinath","Road",["Delhi to Rishikesh","To Joshimath","To Badrinath","Mana, then Rudraprayag","To Delhi"],"Road-only pilgrimage from Delhi.","Ek Dham","Badrinath")
add("economy-char-dham-package","Economy Char Dham","10 to 12 days",A4,"Shared vehicle",FULL,"Pilgrims watching their budget who can share rooms and transport.","Complete Char Dham","All four")
add("comfort-char-dham-package","Comfort Char Dham","10 to 12 days",A4,"Shared or private vehicle",FULL,"Those wanting a private room and attached bath where available.","Complete Char Dham","All four")
add("premium-char-dham-package","Premium Char Dham","11 to 13 days",A4,"Private SUV",FULL+["One buffer day"],"Those wanting better rooms, a private vehicle and spare time.","Complete Char Dham","All four")
add("do-dham-helicopter-package","Do Dham by Helicopter","2 to 3 days","Kedarnath, Badrinath","Helicopter charter",["Fly from Dehradun to Kedarnath","Fly on to Badrinath","Return to Dehradun"],"Very short leave. Only approved charter operators fly this, weather permitting.","Customised Yatra","Kedarnath + Badrinath")
add("panch-kedar-yatra-package","Panch Kedar Yatra","14 to 16 days","Five Shiva temples","Road + long treks",["Haridwar to Guptkashi","Kedarnath","Madhyamaheshwar","Tungnath from Chopta","Rudranath","Kalpeshwar","Return to Haridwar"],"Fit, experienced walkers.")
add("hemkund-valley-of-flowers-package","Hemkund Sahib and Valley of Flowers","6 to 7 days","Hemkund Sahib, Valley of Flowers","Road + trek",["Haridwar to Govindghat area","Walk to Ghangaria","Valley of Flowers","Hemkund Sahib","Return to Govindghat","To Haridwar"],"Walkers visiting in the summer season.")
add("haridwar-rishikesh-yatra-package","Haridwar Rishikesh Yatra","2 to 3 days","Haridwar, Rishikesh","Road",["Har Ki Pauri and evening aarti","Rishikesh temples and ghats","Departure"],"A short Ganga trip, also when the high shrines are closed.")
INC="Stay for the nights quoted, the vehicle or transfers quoted, and meals as quoted."
EXC="Train or air tickets unless stated, helicopter tickets, pony, palki and porter charges, puja dakshina, entry fees, personal expenses and anything not written in the quotation."
def pfaq(n,d): return [(f"What is the price of {n}?","It depends on dates, group size and stay type. We send a written quotation; the enquiry is free."),("How long does it take?",f"Typically {d.lower()}. Weather and road closures can add days."),("Is this a confirmed booking?","No. It becomes one only after suppliers confirm in writing and you approve."),("Can the plan be changed?","Yes, we adjust it around your dates, age and pace.")]
STAY={"luxury-char-dham-package":"Premium where available","budget-char-dham-package":"Budget, dharamshala"}
def hk(s): return next((k for k in DHAMS if s.startswith(k)),'hills')
# ---- starting-city packages ----
def rename(slug,name):
    i=[x[0] for x in PK].index(slug); PK[i]=(slug,name)+PK[i][2:]
for sl,nm in [("char-dham-yatra-package","Haridwar to Char Dham Yatra"),("kedarnath-badrinath-package","Haridwar to Kedarnath Badrinath Yatra"),("yamunotri-gangotri-package","Haridwar to Yamunotri Gangotri Yatra"),("kedarnath-yatra-package","Haridwar to Kedarnath Yatra"),("badrinath-yatra-package","Haridwar to Badrinath Yatra"),("gangotri-yatra-package","Haridwar to Gangotri Yatra"),("yamunotri-yatra-package","Haridwar to Yamunotri Yatra"),
 ("char-dham-from-delhi-package","Delhi to Char Dham Yatra"),("do-dham-from-delhi-package","Delhi to Kedarnath Badrinath Yatra"),("kedarnath-from-delhi-package","Delhi to Kedarnath Yatra"),("badrinath-from-delhi-package","Delhi to Badrinath Yatra")]: rename(sl,nm)
def base(slug): return next(x for x in PK if x[0]==slug)
ROUTES={"char-dham":"char-dham-yatra-package","kedarnath-badrinath":"kedarnath-badrinath-package","yamunotri-gangotri":"yamunotri-gangotri-package","kedarnath":"kedarnath-yatra-package","badrinath":"badrinath-yatra-package","gangotri":"gangotri-yatra-package","yamunotri":"yamunotri-yatra-package"}
LABEL={"char-dham":"Char Dham","kedarnath-badrinath":"Kedarnath Badrinath","yamunotri-gangotri":"Yamunotri Gangotri","kedarnath":"Kedarnath","badrinath":"Badrinath","gangotri":"Gangotri","yamunotri":"Yamunotri"}
def longer(d,n): return re.sub(r"\d+",lambda m:str(int(m.group())+n),d)
def origin(city,key,first,last,extra,keys,who):
    for k in keys:
        sl=f"{key}-to-{k}-package"
        if k in("gangotri","yamunotri") and key=="delhi": sl=f"delhi-to-{k}-package"
        if any(x[0]==sl or x[1]==f"{city} to {LABEL[k]} Yatra" for x in PK): continue
        b=base(ROUTES[k]); it=list(b[5])
        it[0]=it[0].replace("Haridwar",first["from"])
        it[-1]=it[-1].replace("To Haridwar","To "+first["from"])
        it=first["pre"]+it+last
        add(sl,f"{city} to {LABEL[k]} Yatra",longer(b[2],extra),b[3],first["mode"]+b[4],it,who,b[7],b[8])
ALL=list(ROUTES)
origin("Delhi","delhi",{"from":"Haridwar","pre":["Delhi to Haridwar"],"mode":"Road or train to Haridwar, then "},["Haridwar to Delhi"],2,ALL,"Pilgrims starting from Delhi NCR, including Noida, Gurugram, Ghaziabad and Faridabad.")
origin("Rishikesh","rishikesh",{"from":"Rishikesh","pre":[],"mode":""},[],0,ALL,"Pilgrims who reach Rishikesh on their own.")
origin("Dehradun","dehradun",{"from":"Dehradun","pre":[],"mode":""},[],0,ALL,"Pilgrims landing at Jolly Grant airport or arriving in Dehradun.")
for city,hint in [("Mumbai","Fly"),("Pune","Fly"),("Ahmedabad","Fly or take a train"),("Bengaluru","Fly"),("Hyderabad","Fly"),("Chennai","Fly"),("Kolkata","Fly or take a train"),("Jaipur","Take a train or drive"),("Chandigarh","Drive"),("Lucknow","Take a train or fly"),("Indore","Fly or take a train")]:
    origin(city,city.lower(),{"from":"Haridwar","pre":[f"{city} to Haridwar ({hint.lower()}, via Delhi or Dehradun where needed)"],"mode":"Flight or train, then "},[f"Haridwar to {city}"],2,["char-dham","kedarnath-badrinath"],f"Pilgrims from {city}. {hint} to reach Uttarakhand; tickets are extra unless written in the quotation.")
CITIES=["Delhi","Haridwar","Rishikesh","Dehradun"]
TEEN=["Haridwar to Guptkashi","Trek to Kedarnath","Return from Kedarnath","Drive to Badrinath","Badrinath and Mana","To Uttarkashi","Gangotri darshan","To Haridwar"]
add("teen-dham-kedar-badri-gangotri-package","Teen Dham Yatra: Kedarnath, Badrinath, Gangotri","9 to 10 days","Kedarnath, Badrinath, Gangotri","Road + trek",TEEN,"Those who can do three Dhams but not four.")
add("teen-dham-kedar-badri-yamunotri-package","Teen Dham Yatra: Yamunotri, Kedarnath, Badrinath","9 to 10 days","Yamunotri, Kedarnath, Badrinath","Road + trek",["Haridwar to Barkot","Yamunotri darshan","Barkot to Guptkashi","Trek to Kedarnath","Return from Kedarnath","Drive to Badrinath","Badrinath and Mana","To Rudraprayag","To Haridwar"],"A three-Dham plan including Yamunotri.")
add("char-dham-with-auli-package","Char Dham with Auli","12 to 13 days","All four Dhams and Auli","Road + trek",FULL[:-2]+["Joshimath and Auli","To Rudraprayag","To Haridwar"],"Pilgrims who want a mountain break at the end.","Complete Char Dham","All four")
add("char-dham-with-valley-of-flowers-package","Char Dham with Valley of Flowers","14 to 16 days","All four Dhams, Valley of Flowers","Road + trek",FULL[:-2]+["To Govindghat area","Walk to Ghangaria","Valley of Flowers","Return to Govindghat","To Rudraprayag","To Haridwar"],"Strong walkers travelling in the summer flower season.")
add("do-dham-with-tungnath-package","Kedarnath Badrinath with Tungnath","7 to 8 days","Kedarnath, Tungnath, Badrinath","Road + trek",["Haridwar to Guptkashi","Trek to Kedarnath","Return to Guptkashi area","To Chopta and Tungnath","To Badrinath","Mana, then Rudraprayag","To Haridwar"],"Devotees adding the highest Panch Kedar temple.")
add("winter-char-dham-package","Winter Char Dham Yatra","6 to 7 days","Winter seats","Road",["Haridwar to Barkot","Kharsali, then Uttarkashi","Mukhba side if the road is open","To Guptkashi","Ukhimath, then Joshimath","Joshimath and Pandukeshwar","To Haridwar"],"Off-season pilgrims ready for cold and changes.")
add("group-char-dham-package","Group Char Dham Yatra","10 to 12 days","All four Dhams","Tempo Traveller or coach",FULL,"Societies, temple groups and large families.","Complete Char Dham","All four")
add("nri-char-dham-package","NRI Char Dham Yatra","13 to 14 days","All four Dhams","Private vehicle",["Arrive Delhi","Delhi to Haridwar"]+FULL[:-1]+["To Haridwar","To Delhi"],"Visitors flying in from abroad.","Complete Char Dham","All four")
FIND={}
for x in PK:
    if " to " in x[1] and x[1].endswith(" Yatra"):
        c,t=x[1][:-6].split(" to ",1); FIND.setdefault(c,{})[t]=[x[0],x[2]]
def finder():
    return ("<form id='finder' class='panel finder'><label>Starting city<select name='city'>"+"".join(f"<option>{c}</option>" for c in FIND)+"</select></label><label>Trip<select name='trip'></select></label><label>Stay style<select name='tier'><option>Economy</option><option selected>Comfort</option><option>Premium</option></select></label><label>Travellers<input type='number' name='n' min='1' value='2'></label><p class='fres' aria-live='polite'></p><div class='btns'><a class='btn fview' href='{p}yatra-packages/index.html'>View plan</a><a class='btn fwa' href='https://wa.me/919555009712' rel='noopener'>Get quote on WhatsApp</a></div></form><script type='application/json' id='fdata'>"+json.dumps(FIND)+"</script>")
def cats(x):
    c=[]
    if x[3] in('All four Dhams','All four or chosen Dhams'): c.append('four')
    if x[7]=='Do Dham' or 'do-dham' in x[0]: c.append('do')
    if x[7]=='Ek Dham': c.append('ek')
    if 'helicopter' in x[0]: c.append('heli')
    city=x[1].split(' to ')[0] if ' to ' in x[1] else ''
    if city: c.append(city.lower() if city in CITIES else 'cities')
    return ' '.join(c) or 'more'
def pkey(s):
    k=hk(s)
    if k!='hills': return k
    return ['kedarnath','badrinath','gangotri','yamunotri','haridwar','devprayag'][[x[0] for x in PK].index(s)%6]
def pcard(x):
    s,n,d,dest,mode=x[:5]
    return f"<div class='card'>{photo(pkey(s),n)}<div><h3>{n}</h3><span class='meta'>{d} (typical)<br>{dest}<br>{mode}<br>Stay: {STAY.get(s,'Chosen with you')}<br>Price: on request</span><div class='btns'><a class='btn ghost' href='{{p}}{s}/index.html'>Details</a>{wa(f'Namaste! I am interested in the {n} package ({SITE}/{s}/). Please share itinerary and pricing.','WhatsApp')}</div></div></div>"
page("find-your-package","Find Your Char Dham Package","Choose your starting city, Dhams and stay style to see the matching plan.",sec("<h2>Package finder</h2>"+finder()+"<p>No price is shown online; you receive a written quotation.</p>"),msg="Namaste! Please help me choose a Char Dham package.")
for s,n,d,dest,mode,it,who,ya,de in PK:
    msg={"kedarnath-yatra-package":"Namaste! I am interested in Kedarnath Yatra. Please share package details, itinerary and travel options.","char-dham-yatra-package":"Namaste! I want to plan the complete Char Dham Yatra. Please share available packages, duration and pricing."}.get(s,f"Namaste! I am interested in the {n} package. Please share details.")
    heli="<div class='note'>We do not sell helicopter tickets or promise seats. Shuttle tickets come only from IRCTC HeliYatra; charters only from approved operators.</div>" if 'helicopter' in s else ""
    days=table(["Day or stage","Plan"],[[f"{i}",t] for i,t in enumerate(it,1)])
    page(s,n+" Package",f"{n}: {d.lower()} (typical), {dest.lower()}. Itinerary outline and enquiry.",sec(f"<article>{heli}<p><b>Suited to:</b> {who}</p>{table(['',''],[['Duration',d+' (typical)'],['Destinations',dest],['Travel mode',mode],['Stay',STAY.get(s,'Chosen with you')],['Price','On request']])}<h2>Outline plan</h2>{days}<p class='meta'>An outline for planning. Your written quote confirms the route, stays, inclusions, exclusions and cancellation terms.</p><h2>Accommodation and transport</h2><p>Stay type and vehicle are chosen with you and named in the quotation. Rooms near the shrines are simple and limited.</p><h2>Usually included, once confirmed in writing</h2><p>{INC}</p><h2>Not included</h2><p>{EXC}</p><h2>Before you travel</h2>{ul("Register on the official portal","See a doctor if you have any heart, lung, BP or sugar condition","Keep a buffer day","Read our <a href='../cancellation-policy/index.html'>cancellation policy</a>")}<h2>Ask us to confirm</h2>{ul('Hotel category and room sharing','Meals','Vehicle type and parking','Pony, palki and local jeep costs','Road closure and refund terms')}</article>")+sec("<h2>Enquire about this trip</h2>"+planner(True,ya,de),'alt'),h1=n,msg=msg,hero=pkey(s),faq=pfaq(n,d))
page("yatra-packages","Char Dham Yatra Packages",f"{len(PK)} Char Dham, Do Dham, Ek Dham, helicopter and Himalayan trip plans. Prices quoted in writing.",sec("<div class='chips' role='group' aria-label='Filter packages'>"+"".join(f"<button type='button' data-f='{k}' aria-pressed='{str(not k).lower()}'>{v}</button>" for k,v in [("","All"),("four","Char Dham"),("do","Do Dham"),("ek","Ek Dham"),("heli","Helicopter"),("delhi","From Delhi"),("haridwar","From Haridwar"),("rishikesh","From Rishikesh"),("dehradun","From Dehradun"),("cities","Other cities"),("more","More trips")])+"</div><div class='grid'>"+"".join(f"<div class='pk' data-c='{cats(x)}'>{pcard(x)}</div>" for x in PK)+"</div>"))
page("do-dham-yatra","Do Dham Yatra","Choose Kedarnath with Badrinath, or Yamunotri with Gangotri.",sec("<article><p>Do Dham covers two shrines in about a week. Pick by deity, fitness and days available.</p>"+table(['','Kedarnath + Badrinath','Yamunotri + Gangotri'],[['Walking','16 to 18 km each way, or helicopter','About 6 km each way'],['Days','6 to 7','6 to 7']])+"</article><div class='grid'>"+"".join(pcard(x) for x in PK if x[7]=='Do Dham')+"</div>"))
page("ek-dham-yatra","Ek Dham Yatra","A single-shrine pilgrimage in three to five days.",sec("<div class='grid'>"+"".join(pcard(x) for x in PK if x[7]=='Ek Dham')+"</div>"))
HM="Namaste! I would like information about Kedarnath helicopter travel and authorised booking options."
page("helicopter-yatra","Char Dham Helicopter Yatra","Kedarnath shuttle and Char Dham charter information, with official booking channels.",sec(f"<div class='note'>Kedarnath shuttle tickets: <a href='{HELI}'>IRCTC HeliYatra</a> only. We cannot confirm seats.</div>"+links([("kedarnath-helicopter-booking-guide","Booking guide","Helipads, baggage, refunds"),("kedarnath-helicopter-package","Kedarnath by helicopter","Ground planning"),("char-dham-helicopter-package","Char Dham charter","Approved operators only")])),sources=[(HELI,"IRCTC HeliYatra")],msg=HM,hero='kedarnath')

for k,d in DHAMS.items():
    n=d['name']; note=("Traditionally Akshaya Tritiya (9 May 2027); official confirmation awaited" if k in('yamunotri','gangotri') else "Awaiting official announcement")
    msg="Namaste! I am interested in Kedarnath Yatra. Please share package details, itinerary and travel options." if k=='kedarnath' else f"Namaste! I am interested in {n} Yatra. Please share details and travel options."
    body=sec("<article>"+table(['',''],[['Deity',d['deity']],['District',d['district']],['Altitude',d['alt']],['2027 opening',note]])+f"<h2>Religious significance</h2><p>{d['sig']}</p>"+"".join(f"<h2>{h}</h2>{c}" for h,c in d['sec'])+f"<h2>Weather</h2><p>{d['weather']}</p><h2>Safety</h2><p>{d['safety']}</p><h2>Accommodation</h2><p>See the <a href='../hotels-stays/index.html'>stay guides</a> for hotels, dharamshalas, homestays and camps at each halt.</p></article>")
    body+=sec(f"<h2>{n} in pictures</h2><div class='gallery'>"+"".join(f"<figure>{photo(k,n+' Dham',url=commons(f,960))}</figure>" for f in GALLERY[k])+"</div><p class='meta'><a href='../photo-credits/index.html'>Photo credits</a></p>")
    body+=sec("<h2>Nearby places</h2>"+links([(s,PLACES[s][0],PLACES[s][1]) for s in d['near']]),'alt')
    body+=sec("<h2>Related packages</h2><div class='grid'>"+"".join(pcard(x) for x in PK if x[0] in(f'{k}-yatra-package','char-dham-yatra-package'))+"</div>")
    page(k+"-yatra",f"{n} Yatra Guide: Darshan, Route and Trip Tips",f"{n} Dham guide: history, darshan, how to reach, stay, weather, safety and FAQs.",body,h1=f"{n} Yatra",lead=d['intro'],hero=k,faq=d['faq'],msg=msg,kind="Article",ld=[{"@type":"TouristAttraction","name":f"{n} Temple","address":{"@type":"PostalAddress","addressRegion":"Uttarakhand","addressCountry":"IN"}}],sources=[(REG,"Uttarakhand Tourist Care registration")]+([("https://badrinath-kedarnath.gov.in/","Shri Badarinath Kedarnath Temple Committee")] if k in('kedarnath','badrinath') else []))

for s,(n,one,about,reach,tip) in PLACES.items():
    page(s,f"{n} Travel Guide",f"{n}: {one}",sec(f"<article><h2>About {n}</h2><p>{about}</p><h2>How to reach</h2><p>{reach}</p><h2>Trip tip</h2><div class='note'>{tip}</div><h2>Before you go</h2>"+ul("Check road and weather updates the same morning","Carry a warm layer, water and cash","Dress modestly at temples and follow local signs","Travel in daylight on hill roads")+"</article>")+(gallery(f"{n} in pictures",PG[s],n) if s in PG else ""),h1=n,lead=one,hero=s,kind="Article",msg=f"Namaste! I would like to include {n} in my yatra plan.",ld=[{"@type":"TouristDestination","name":n}])
page("destinations","Char Dham Destinations","Towns, temples and treks on the Char Dham circuit.",sec("<h2>The four Dhams</h2>"+links([(k+'-yatra',d['name'],d['deity']) for k,d in DHAMS.items()]))+sec("<h2>Towns and attractions</h2>"+links([(s,v[0],v[1]) for s,v in PLACES.items()]),'alt'))
STAYS={"haridwar":("Widest choice: hotels, dharamshalas, ashrams and guest houses.","Har Ki Pauri area for aarti; station area for early departures.","Festival dates and May weekends fill early."),
"rishikesh":("Hotels, riverside camps, ashrams and hostels.","Tapovan side for cafes; near the bus stand for early starts.","Ashrams may have timing and food rules."),
"barkot":("Hotels, guest houses, homestays and camps.","Valley-side stays give quiet nights.","The drive to Janki Chatti starts early."),
"janki-chatti":("Simple guest houses and budget rooms.","Near the trek start.","Do not expect premium rooms; carry a warm layer."),
"uttarkashi":("Hotels, ashrams, guest houses and riverside camps.","Town for supplies; outskirts for calm.","Check that riverside camps are well above the water."),
"harsil":("Homestays, guest houses, a few resorts and camps.","Village or riverside.","Limited rooms; confirm in advance."),
"guptkashi":("Hotels of several grades, homestays and camps.","Near your helipad or the Sonprayag road.","Peak season demand is very high."),
"sonprayag":("Basic hotels, dormitories and tents.","Close to the shuttle jeep point.","Noisy and early; bring earplugs."),
"gaurikund":("Very basic lodges and dharamshalas.","At the trek start.","Often full; Guptkashi or Sonprayag may be better."),
"kedarnath":("Dharamshalas, tents and simple rooms, including government-run options.","Within walking distance of the temple.","Book before trekking; nights are freezing."),
"phata":("Hotels, guest houses and camps.","Walkable to helipads if possible.","Keep a second night flexible for weather."),
"sersi":("Guest houses and homestays.","Near your helipad.","Small choice; confirm early."),
"rudraprayag":("Hotels, guest houses and homestays.","Highway stays for easy departures.","Good fallback when you cannot reach your next halt."),
"joshimath":("Hotels, guest houses and homestays.","Check local advisories for the area.","Road gate timings affect departure."),
"badrinath":("Dharamshalas, ashrams, hotels and guest houses.","Near the temple to walk for early darshan.","Heating is limited; confirm blankets and hot water.")}
def nm(s): return PLACES[s][0] if s in PLACES else s.title()
for s,(types,area,tip) in STAYS.items():
    page("stay-"+s,f"Where to Stay in {nm(s)}",f"Accommodation in {nm(s)} for Char Dham pilgrims: {types}",sec(f"<article><h2>Stay types</h2><p>{types}</p><h2>Which area</h2><p>{area}</p><h2>Before you book</h2><div class='note'>{tip}</div><p class='meta'>We do not show live availability or rates. Ask and we will check for your dates.</p></article>"),msg=f"Namaste! Please help me with accommodation in {nm(s)}. My dates are: ",hero=s)
page("hotels-stays","Char Dham Hotels and Stays","Where to sleep at each halt: hotels, dharamshalas, ashrams, homestays and camps.",sec("<h2>Choose a stay type</h2>"+table(['Type','What to expect'],[['Budget stay','Clean basics, shared or private bath'],['Hotel','Private room and bath'],['Premium hotel','Best comfort, mostly in lower towns'],['Dharamshala','Simple, rule-based, community run'],['Ashram','Quiet, spiritual discipline'],['Homestay','Family hospitality'],['Guest house','Small and practical, includes government tourist rest houses'],['Camp','Tents; check weather safety']])+"<br><h2>By halt</h2>"+links([("stay-"+s,nm(s),v[0]) for s,v in STAYS.items()])))

for s,g in G.items():
    body=sec("<article>"+"".join(f"<h2>{h}</h2>{c}" for h,c in g['secs'])+"</article>")
    if s=='char-dham-yatra-route':
        m="<svg class='map' viewBox='0 0 700 420' role='img' aria-label='Schematic route map'><path d='M150 370L90 80 250 60 420 150 600 110 150 370' fill='none' stroke='#e8cd97' stroke-width='3' stroke-dasharray='8 7'/>"+"".join(f"<a href='../{k}-yatra/index.html'><circle cx='{x}' cy='{y}' r='16'/><text x='{x}' y='{y+42}' text-anchor='middle'>{k.title()}</text></a>" for k,x,y in [("yamunotri",90,80),("gangotri",250,60),("kedarnath",420,150),("badrinath",600,110)])+"<a href='../haridwar/index.html'><circle cx='150' cy='370' r='16'/><text x='178' y='377'>Haridwar</text></a></svg><p class='meta'>Schematic, not to scale. Tap a point.</p>"
        body=sec("<h2>Route map</h2>"+m)+body
    src=[(HELI,"IRCTC HeliYatra")] if 'helicopter' in s else []
    if any(w in s for w in('registration','weather','helicopter','tips')): src.append((REG,"Uttarakhand Tourist Care"))
    page(s,g['title'],g['desc'],body,faq=g['faq'],kind="Article",sources=src)
caltable=table(["Dham","2027 opening","2027 closing","2026 season"],[["Yamunotri","Awaiting official announcement (tradition: 9 May)","Awaiting official announcement","19 Apr to 11 Nov"],["Gangotri","Awaiting official announcement (tradition: 9 May)","Awaiting official announcement","19 Apr to 10 Nov"],["Kedarnath","Awaiting official announcement","Awaiting official announcement","22 Apr to 11 Nov"],["Badrinath","Awaiting official announcement","Awaiting official announcement","23 Apr to 13 Nov"]])
fest=table(["Occasion","Why it matters"],[["Basant Panchami (11 Feb 2027)","Badrinath opening date is traditionally announced"],["Maha Shivratri (March 2027)","Kedarnath opening date is traditionally announced"],["Akshaya Tritiya (9 May 2027)","Gangotri and Yamunotri traditionally open"],["Ganga Saptami and Ganga Dussehra","Special worship of Ganga"],["Janmashtami","Celebrated at Badrinath"],["Vijayadashami","Badrinath closing date is traditionally announced"],["Diwali to Bhai Dooj","Closing ceremonies"]])
OCC={"yamunotri":("Akshaya Tritiya (9 May 2027)","Bhai Dooj","Kharsali","Walk, pony or palki from Janki Chatti, about 6 km"),
"gangotri":("Akshaya Tritiya (9 May 2027)","Annakut, the day after Diwali","Mukhba","By road to Gangotri town"),
"kedarnath":("Date fixed on Maha Shivratri","Bhai Dooj","Ukhimath","Trek of about 16 to 18 km from Gaurikund, or helicopter"),
"badrinath":("Date fixed on Basant Panchami","Date fixed on Vijayadashami","Joshimath and Pandukeshwar","By road to Badrinath town")}
calcards="<div class='grid cal'>"+"".join(f"<a class='card' href='{{p}}{k}-yatra/index.html'>{photo(k,DHAMS[k]['name']+' temple')}<div><h3>{DHAMS[k]['name']}</h3><dl class='facts'><dt>Opens (tradition)</dt><dd>{o}</dd><dt>Closes (tradition)</dt><dd>{c}</dd><dt>Winter seat</dt><dd>{w}</dd><dt>Altitude</dt><dd>{DHAMS[k]['alt']}</dd><dt>Reach</dt><dd>{r}</dd></dl></div></a>" for k,(o,c,w,r) in OCC.items())+"</div>"
months=table(["Months","What to expect","Good for"],[["April to May","Opening weeks, cold nights, snow near Kedarnath","Devotees wanting the opening period"],["June","Peak crowds and highest demand for rooms","School-holiday travel, booked early"],["July to August","Monsoon, landslides and road closures","Only with spare days"],["September to October","Clearer skies and thinner crowds","Families and elders"],["November","Closing ceremonies and cold","Short, well-prepared trips"],["December to March","High shrines closed","Winter seats and Haridwar Rishikesh"]])
page("char-dham-opening-dates","Char Dham Opening and Closing Dates 2027","2027 temple calendar showing what is tradition and what is still awaited.",sec("<div class='note'>Checked on 31 December 2026: official 2027 dates have not been announced.</div>"+caltable+"<br><h2>Each Dham at a glance</h2>"+calcards+"<br><h2>Month by month</h2>"+months+"<br><h2>Festivals and occasions</h2>"+fest+"<p>Morning and evening aarti are held in season at all four shrines. Confirm timings at the temple or committee site.</p>"),faq=FAQS["Dates and season"],sources=[("https://badrinath-kedarnath.gov.in/","Temple Committee"),(REG,"Uttarakhand Tourist Care")])
page("char-dham-yatra-faq","Char Dham Yatra FAQs","Answers on dates, registration, cost, stays, transport, helicopter, trekking, seniors, safety and darshan.",sec("".join(f"<h2>{h}</h2>{faqhtml(f)}<br>" for h,f in FAQS.items())),faq=[q for v in FAQS.values() for q in v])

def dcard(k,d):
    n=d['name']
    return f"<div class='card'>{photo(k,n+' temple')}<div><h3>{n} Dham</h3><span class='meta'>{d['district']}, Uttarakhand · {d['deity']}</span><p>{d['intro']}</p><p class='meta'>{d['sig']}</p><div class='btns'><a class='btn' href='{{p}}{k}-yatra/index.html'>Explore</a>{wa(f'Namaste! I want to plan my visit to {n} Dham.','Plan your visit')}</div></div></div>"
dcards="<div class='grid'>"+"".join(dcard(k,d) for k,d in DHAMS.items())+"</div>"
def gl(slugs): return [(s,G[s]['title'],G[s]['desc']) for s in slugs.split()]
page("char-dham","The Char Dham","Yamunotri, Gangotri, Kedarnath and Badrinath: significance and guides.",sec(dcards))
page("travel-guide","Char Dham Travel Guide","Routes, transport, costs, weather, packing and safety.",sec(links(gl(" ".join(G))+[("char-dham-opening-dates","Opening dates","2027 calendar")])))
page("temple-guides","Temple Guides","Guides to the four Dhams and the wider temple circuits.",sec(links([(k+'-yatra',d['name'],d['deity']) for k,d in DHAMS.items()]+gl('panch-kedar panch-badri panch-prayag'))))
page("pilgrimage-guides","Pilgrimage Guides","Religious circuits and preparation for Uttarakhand pilgrims.",sec(links(gl('uttarakhand-pilgrimage-circuits char-dham-yatra-route char-dham-yatra-for-senior-citizens')+[("triyuginarayan","Triyuginarayan","Shiva-Parvati wedding temple")])))
page("travel-blog","Char Dham Travel Blog","Planning articles and the content calendar for 2027.",sec("<h2>Read now</h2>"+links(gl('travel-tips char-dham-packing-list best-time-to-visit-char-dham kedarnath-trek-guide'))+"<br><h2>Coming up</h2>"+table(["Month (2027)","Topic"],[["January","How to compare tour quotes"],["February","Badrinath date announcement explained"],["March","Kedarnath date and booking early"],["April","Registration walkthrough and packing"],["May","Opening week crowd advice"],["June","Peak-season pacing"],["July and August","Monsoon travel decisions"],["September","Post-monsoon yatra"],["October","Closing ceremonies"]])))
VID=[("Kedarnath","Kedarnath temple documentary","kedarnath-yatra"),("Badrinath","Badrinath documentary","badrinath-yatra"),("Yamunotri","Yamunotri travel guide","yamunotri-yatra"),("Gangotri","Gangotri travel guide","gangotri-yatra"),("Complete journey","Char Dham yatra complete guide","char-dham"),("Helicopter","Kedarnath helicopter yatra IRCTC","helicopter-yatra"),("Himalayan places","Uttarakhand tourism Himalayas","destinations"),("Preparation","Char Dham preparation tips","travel-tips")]
page("video-guides","Char Dham Video Guides","Find travel videos for each Dham, with matching written guides.",sec("<p>These links open YouTube searches. The videos belong to their creators and we have not verified them.</p><br><div class='grid'>"+"".join(f"<div class='card'><div><h3>{t}</h3><a href='https://www.youtube.com/results?search_query={q.replace(' ','+')}' rel='noopener'>Search videos ↗</a><a href='{{p}}{s}/index.html'>Read the guide</a>{wa(f'Namaste! I watched videos about {t} and want to plan a trip.','WhatsApp')}</div></div>" for t,q,s in VID)+"</div>"))
page("latest-updates","Char Dham Latest Updates","Dated updates on the 2027 season.",sec("<article><h2>31 December 2026</h2><p>Official 2027 opening dates, registration start and helicopter booking dates are not yet announced. The 2026 season has closed.</p></article>"),sources=[(REG,"Uttarakhand Tourist Care")])
page("plan-your-yatra","Plan Your Char Dham Yatra","Tell us your dates and group, then send the enquiry on WhatsApp.",sec(planner(),'dark'))
page("contact-us","Contact Us","Reach us for Char Dham planning.",sec(f"<div class='btns'>{wa(GEN,'WhatsApp')}<a class='btn' data-tel href='tel:{CFG['phone']}'>Call {CFG['phone']}</a>{mail('Char Dham enquiry','Email us',show=True)}</div><br><div id='extra'></div>")+sec("<h2>Send an enquiry</h2>"+planner(True),'alt'),faq=[("How do I enquire?","WhatsApp, call or use the enquiry form."),("Is my enquiry a booking?","No. A booking needs a written quote and your confirmation."),("Do you need payment to quote?","No.")])
page("about-us","About Us","Who we are and how we handle your plans.",sec("<article><p>Char Dham Yatra is a private pilgrimage travel service based in Delhi NCR. We help you plan routes, stays and transport.</p><h2>How we work</h2>"+ul("We ask about health, age and pace before suggesting a route","We quote inclusions and exclusions in writing","We say when something is not confirmed","We send you to official portals for registration and helicopter tickets")+"</article>"))
page("privacy-and-terms","Privacy and Terms","What this site collects and what an enquiry means.",sec("<article><h2>Privacy</h2><p>This site has no accounts and stores no enquiry. What you type is passed to WhatsApp or your email app, which send it to us under their own terms. We use it to reply to you. To have it deleted, message us on the same channel. Photos load from Wikimedia Commons.</p><h2>Terms</h2><p>Information is general guidance and can change. An enquiry is not a booking. Booking terms are given in writing before payment.</p></article>"))

for slug,(t,dsc,secs) in HI.items():
    nav_hi=links([(k,v[0],v[1]) for k,v in HI.items() if k!=slug])
    page(slug,t,dsc,sec("<article>"+"".join(f"<h2>{h}</h2>{c}" for h,c in secs)+"</article>")+sec("<h2>और पढ़ें</h2>"+nav_hi,'alt'),lang="hi",msg="नमस्ते! मुझे चार धाम यात्रा की जानकारी चाहिए।")
def grp(title,slugs): return sec(f"<h2>{title}</h2>"+links([(x,G[x]['title'],G[x]['desc']) if x in G else (x,PLACES[x][0],PLACES[x][1]) for x in slugs.split()]))
page("information-centre","Char Dham Information Centre","Every guide in one place: planning, temples, travel, safety and booking.",
 grp("Plan your yatra","first-time-char-dham-guide why-visit-char-dham char-dham-itineraries char-dham-for-families char-dham-guide-for-foreigners")
 +grp("Faith and temples","winter-char-dham-yatra char-dham-puja-booking sapt-badri char-dham-history temple-rules-and-etiquette rituals-and-puja what-to-carry-for-darshan")
 +grp("More temples and places","ukhimath tungnath rudranath madhyamaheshwar kalpeshwar gopeshwar dhari-devi neelkanth-mahadev hemkund-sahib valley-of-flowers")
 +grp("Getting there","route-and-distance char-dham-car-rental char-dham-train-guide char-dham-airport-guide parking-and-local-transport road-travel")
 +grp("Safety","char-dham-safety-guide char-dham-crowd-guide monsoon-travel-guide avoid-scams-and-emergency-numbers")
 +grp("Booking and policies","how-booking-works cancellation-policy refund-policy payment-policy disclaimer grievance-redressal supplier-disclosure"))
why=links([("plan-your-yatra","Personalised planning","Around your dates, budget and pace"),("travel-guide","Travel assistance","Routes, road and weather guidance"),("char-dham-yatra-route","Planned itineraries","With buffer time"),("char-dham-yatra-cost","Transparent information","Written inclusions before payment"),("hotels-stays","Accommodation guidance","Halt by halt"),("contact-us","Enquiry support","WhatsApp or call"),("char-dham-yatra-for-senior-citizens","Family and senior care","Gentler plans")])
tl="<div class='tl'>"+"".join(f"<div><h3>{i}. <a href='{{p}}{k}-yatra/index.html'>{DHAMS[k]['name']}</a></h3><p>{DHAMS[k]['sig']}</p><p class='meta'>{r}</p></div>" for i,(k,r) in enumerate([("yamunotri","Via Barkot and Janki Chatti, 6 km walk. Suggested stay: 2 nights at Barkot."),("gangotri","Via Uttarkashi by road. Suggested stay: 2 nights at Uttarkashi or Harsil."),("kedarnath","Via Guptkashi and Gaurikund; trek or helicopter. Suggested stay: 2 to 3 nights."),("badrinath","Via Joshimath by road. Suggested stay: 1 to 2 nights.")],1))+"</div>"
home=(sec("<h2>Explore the Four Sacred Dhams</h2>"+dcards.replace("class='grid'","class='grid swipe'"))+sec("<h2>Discover Yatra Packages</h2><p class='hint'>Swipe to see more →</p><div class='grid swipe'>"+"".join(map(pcard,[x for x in PK if x[1] in ("Delhi to Char Dham Yatra","Haridwar to Char Dham Yatra","Delhi to Kedarnath Badrinath Yatra","Haridwar to Kedarnath Badrinath Yatra","Delhi to Kedarnath Yatra","Haridwar to Badrinath Yatra","Senior Citizen Yatra","Char Dham by Helicopter")]))+"</div><p><a class='btn' href='{p}yatra-packages/index.html'>All packages</a></p>",'alt')+sec("<h2>Why travel with us</h2>"+why)+sec("<h2>How the Char Dham Yatra works</h2>"+tl,'alt')+sec("<h2>Plan your yatra</h2>"+planner(),'dark')
 +sec("<h2>Find your package</h2>"+finder(),'alt')+sec("<div class='note'><b>Book helicopter tickets only on the official IRCTC HeliYatra portal.</b> Ignore calls, ads or pages offering tickets elsewhere. <a href='{p}avoid-scams-and-emergency-numbers/index.html'>Scams to avoid</a></div>")+gallery("Scenes from the yatra",["Kedarnath_temple_view.jpg","Badrinath_Temple_Aesthetic_View.jpg","Gangotri_temple.jpg","Yamunotri_temple_and_ashram.jpg","Lakshman_Jhula_Hanging_Bridge,_Rishikesh,_India.jpg","Valley_of_flowers_National_Park_04.JPG"],"Char Dham region")+sec("<h2>Temple calendar 2027</h2>"+caltable+"<p><a href='{p}char-dham-opening-dates/index.html'>Festivals, darshan and aarti</a></p>")+sec(f"<h2>Registration</h2><p>Every pilgrim registers on the official portal and carries the QR letter. Our enquiry does not replace it.</p><br><div class='btns'><a class='btn' href='{REG}' rel='noopener'>Official portal</a><a class='btn ghost' href='{{p}}char-dham-yatra-registration/index.html'>Read the guide</a></div>",'alt')
 +sec("<h2>Helicopter Yatra</h2><p>Shuttle to Kedarnath from Guptkashi, Phata and Sersi, booked only on IRCTC HeliYatra.</p><br><div class='btns'><a class='btn' href='{p}helicopter-yatra/index.html'>Helicopter guide</a>"+wa(HM)+"</div>",'dark')
 +sec("<h2>Popular destinations</h2>"+links([(s,PLACES[s][0],PLACES[s][1]) for s in "rishikesh haridwar devprayag rudraprayag guptkashi sonprayag gaurikund uttarkashi barkot harsil joshimath mana-village chopta auli triyuginarayan".split()]))
 +sec("<h2>Travel information</h2>"+links(gl("how-to-reach-char-dham char-dham-yatra-from-delhi char-dham-yatra-from-haridwar char-dham-yatra-from-rishikesh char-dham-yatra-from-dehradun best-time-to-visit-char-dham char-dham-yatra-cost char-dham-yatra-route road-travel bus-travel private-taxi kedarnath-helicopter-booking-guide trekking-information")),'alt')
 +sec("<h2>Stays at every halt</h2>"+links([("stay-"+s,nm(s),v[0]) for s,v in list(STAYS.items())[:8]])+"<br><p><a href='{p}hotels-stays/index.html'>All stay guides</a></p>")
 +sec("<h2>Trip tips and preparation</h2>"+links(gl("travel-tips char-dham-packing-list char-dham-yatra-weather char-dham-yatra-for-senior-citizens")),'alt')
 +sec("<h2>Next dates to watch</h2>"+table(["Date","What happens"],[["11 February 2027","Basant Panchami: Badrinath opening date is traditionally announced"],["March 2027","Maha Shivratri: Kedarnath opening date is traditionally announced"],["9 May 2027","Akshaya Tritiya: Gangotri and Yamunotri traditionally open"]])+"<p><a href='{p}latest-updates/index.html'>Latest updates</a></p>")
 +sec("<h2>Plan in five steps</h2><article><ol><li>Choose your Dhams and days.</li><li>Check your health with a doctor.</li><li>Register on the official portal.</li><li>Fix transport and stays.</li><li>Pack layers and rain gear.</li></ol></article><a class='btn' href='{p}information-centre/index.html'>All information and guides</a>",'alt')
 +sec("<h2>Common questions</h2>"+faqhtml([v[0] for v in FAQS.values()])+"<p><a href='{p}char-dham-yatra-faq/index.html'>All FAQs</a></p>")
 +sec("<h2>Videos and inspiration</h2>"+links([("video-guides","Video guides","Dhams, helicopter and preparation")]),'alt'))
page("","Char Dham Yatra 2027: Packages, Dates and Travel Guide","Plan Char Dham Yatra 2027: Yamunotri, Gangotri, Kedarnath, Badrinath. Guides, registration, dates, trip tips and enquiry.",home,h1="Begin Your Sacred Journey to Char Dham",lead="Explore Yamunotri, Gangotri, Kedarnath and Badrinath with thoughtfully planned pilgrimage journeys, travel guidance and personalised assistance.",hero="home",ld=[{"@type":"TravelAgency","name":CFG['brand'],"telephone":CFG['phone'],"areaServed":"IN","url":SITE+'/'}])

allph=sorted(set(C.values())|{f for v in list(GALLERY.values())+list(PG.values()) for f in v})
page("photo-credits","Photo Credits","Authors and licences for the photographs on this site.",sec("<article><p>Photographs come from Wikimedia Commons. Open a photo's page for its author and licence. Photos may be cropped to fit. The Rishikesh riverside scene is an AI-generated illustration, and drawn mountain artwork is our own.</p><ul>"+"".join(f"<li><a href='https://commons.wikimedia.org/wiki/File:{quote(f)}' rel='noopener'>{e(f.replace('_',' '))}</a></li>" for f in allph)+"</ul></article>"))
for s,h in PAGES.items():
    d=f"{OUT}/{s}" if s else OUT; os.makedirs(d,exist_ok=True); open(d+'/index.html','w').write(h)
shutil.copy('style.css',OUT+'/assets/')
for f in ('inter-latin-400-normal-BOOGhInR','inter-latin-600-normal-D273HNI0','playfair-display-latin-700-normal-CtHl6EpB','noto-sans-devanagari-devanagari-400-normal-5KtGBK2g','noto-sans-devanagari-devanagari-700-normal-WxPJyIFC'): shutil.copy(f'{REPO}/assets/{f}.woff2',f'{OUT}/assets/{f}.woff2')
open(OUT+'/assets/favicon.svg','w').write("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='14' fill='#0b2a20'/><path fill='#d99135' d='M10 50L26 22l8 12 6-9 14 25z'/><circle cx='46' cy='16' r='6' fill='#e8cd97'/></svg>"); shutil.copy('site.js',OUT+'/assets/')
open(OUT+'/assets/config.js','w').write("// Contact details. Type your email between the quotes to switch on the email buttons.\nwindow.CONFIG="+json.dumps(CFG,indent=1)+";\n")
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{SITE}/{s+'/' if s else ''}</loc><lastmod>{TODAY}</lastmod></url>" for s in PAGES)+'</urlset>')
print(len(PAGES),"pages")
