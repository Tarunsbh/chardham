"""SEO/AEO/GEO pass over the generated pages, run just before they are written."""
import re,json,html
e=html.escape
def run(PAGES,SITE,TODAY,OUT,DHAMS,PLACES,PK,G,CFG,STAYS):
    pk={x[0]:x for x in PK}
    # city variants that differ only by the first and last leg: keep for visitors, keep out of search
    other=re.compile(r'^(mumbai|pune|ahmedabad|bengaluru|hyderabad|chennai|kolkata|jaipur|chandigarh|lucknow|indore|rishikesh|dehradun)-to-')
    noindex={s for s in PAGES if other.match(s)}|{'photo-credits'}
    ANS={
    "":"Char Dham Yatra is a pilgrimage to Yamunotri, Gangotri, Kedarnath and Badrinath in Uttarakhand. It usually takes 10 to 12 days from Haridwar and runs from about April or May to November. Registration on the Uttarakhand government portal is compulsory. Official 2027 opening dates were not announced as of 31 December 2026.",
    "char-dham":"The four Dhams are Yamunotri (Goddess Yamuna), Gangotri (Goddess Ganga), Kedarnath (Lord Shiva) and Badrinath (Lord Vishnu), traditionally visited in that order, west to east.",
    "yatra-packages":f"There are {len(PK)} plans covering all four Dhams, two shrines, one shrine, helicopter travel and walking routes. Prices are given only as written quotations.",
    "yamunotri-yatra":"Yamunotri is the shrine of Goddess Yamuna in Uttarkashi district, reached by road to Janki Chatti and then about 6 km on foot, pony or palki.",
    "gangotri-yatra":"Gangotri is the shrine of Goddess Ganga in Uttarkashi district and is reached by road. The Gaumukh glacier trek is a separate, permit-based journey of several days.",
    "kedarnath-yatra":"Kedarnath is a Jyotirlinga of Lord Shiva in Rudraprayag district. Pilgrims walk about 16 to 18 km from Gaurikund, or fly by shuttle booked only on IRCTC HeliYatra.",
    "badrinath-yatra":"Badrinath is the shrine of Lord Vishnu as Badri Narayan in Chamoli district. It is reached by road, and pilgrims traditionally bathe in Tapt Kund before darshan.",
    "helicopter-yatra":"Kedarnath shuttle tickets are booked only on the official IRCTC HeliYatra portal (heliyatra.irctc.co.in), from helipads in the Guptkashi, Phata and Sersi areas. A Char Dham helicopter charter is a separate service.",
    "char-dham-yatra-registration":"Every pilgrim must register for the Char Dham Yatra on the Uttarakhand Tourist Care portal, registrationandtouristcare.uk.gov.in. A travel company enquiry is not a registration.",
    "char-dham-opening-dates":"Official 2027 Char Dham opening dates were not announced as of 31 December 2026. By tradition Yamunotri and Gangotri open on Akshaya Tritiya (9 May 2027); Kedarnath's date is fixed on Maha Shivratri and Badrinath's on Basant Panchami.",
    "char-dham-closing-dates":"No 2027 closing date is announced. By tradition Yamunotri and Kedarnath close on Bhai Dooj, Gangotri the day after Diwali, and Badrinath on a date set on Vijayadashami.",
    "best-time-to-visit-char-dham":"September to early October usually offers clearer weather and thinner crowds. May and June are the busiest, and July and August carry monsoon landslide risk.",
    "do-dham-yatra":"", "ek-dham-yatra":"",
    }
    def answer(s):
        if s in ANS: return ANS[s]
        if s in pk:
            _,n,d,dest,mode,it=pk[s][:6]
            return f"{n} is a typical {d.lower()} plan covering {dest if dest.startswith('All') is False else 'all four Dhams'}, travelling by {mode.lower()}. The price is quoted in writing for your dates and group."
        if s in PLACES:
            n,one,about,reach,tip=PLACES[s]; return f"{n}: {one} {reach}"
        return ""
    DESC_TAIL=[" Routes, tips and WhatsApp enquiry."," Planning guidance for Char Dham pilgrims in Uttarakhand."," Written quotation on request."]
    def fit_desc(d,s):
        d=html.unescape(d)
        for t in (answer(s),*DESC_TAIL):
            if len(d)>=115: break
            if not t: continue
            add=" "+t.strip()
            if len(d+add)<=158: d+=add
            elif len(d)<90: d=(d+add)[:155].rsplit(' ',1)[0].rstrip(' ,.;:')+'.'
        return d
    def fit_title(t):
        t=html.unescape(t); b=" | "+CFG['brand']
        if len(t)>60 and t.endswith(b): t=t[:-len(b)]
        if len(t)>60: t=t.replace(" Guide: Darshan, Route and Trip Tips"," Guide").replace(": Packages, Dates and Travel Guide",": Packages and Guide")
        return t
    org={"@type":"TravelAgency","@id":SITE+"/#org","name":CFG['brand'],"url":SITE+"/","telephone":CFG['phone'],"logo":SITE+"/assets/icon-512.png","areaServed":"IN"}
    def parent(s):
        if s in pk: return ("yatra-packages","Yatra Packages")
        if s in PLACES: return ("destinations","Destinations")
        if s.startswith('stay-'): return ("hotels-stays","Hotels & Stays")
        if s in G: return ("travel-guide","Travel Guide")
        if s.startswith('hi-'): return ("hi","हिन्दी")
    titles=set()
    for s,h in list(PAGES.items()):
        t=fit_title(re.search(r'<title>(.*?)</title>',h).group(1)); titles.add(t)
        d=fit_desc(re.search(r'name="description" content="(.*?)"',h).group(1),s)
        h=re.sub(r'<title>.*?</title>',lambda m:f"<title>{e(t)}</title>",h,1)
        h=re.sub(r'(name="description" content=")(.*?)(")',lambda m:m[1]+e(d)+m[3],h,1)
        h=re.sub(r'(property="og:description" content=")(.*?)(")',lambda m:m[1]+e(d)+m[3],h,1)
        if s in noindex: h=h.replace('<link rel="canonical"','<meta name="robots" content="noindex,follow"><link rel="canonical"',1)
        else: h=h.replace('<link rel="canonical"','<meta name="robots" content="index,follow,max-image-preview:large"><link rel="canonical"',1)
        h=h.replace('<meta property="og:type"','<meta property="og:locale" content="'+('hi_IN' if s=='hi' or s.startswith('hi-') else 'en_IN')+'"><meta property="og:type"',1)
        def ld(m):
            data=json.loads(m[1]); g=[x for x in data["@graph"] if x.get("@type") not in("TravelAgency","Organization")]
            main=g[0]; url=SITE+'/'+(s+'/' if s else '')
            main.update({"@id":url+"#page","name":t,"description":d,"inLanguage":"hi" if s=='hi' or s.startswith('hi-') else "en-IN","isPartOf":{"@id":SITE+"/#website"},"publisher":{"@id":org["@id"]}})
            if main.get("@type")=="Article": main.update({"datePublished":TODAY,"author":{"@id":org["@id"]},"mainEntityOfPage":url})
            for x in g:
                if x.get("@type")=="BreadcrumbList" and parent(s):
                    ps,pn=parent(s); first,last=x["itemListElement"][0],x["itemListElement"][-1]
                    last["position"]=3; x["itemListElement"]=[first,{"@type":"ListItem","position":2,"name":pn,"item":SITE+'/'+ps+'/'},last]
                if x.get("@type")=="TouristTrip" and s in pk:
                    x["itinerary"]={"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i,"name":n} for i,n in enumerate(pk[s][5],1)]}
                    x["url"]=url; x["provider"]={"@id":org["@id"]}
            if s in("yatra-packages","do-dham-yatra","ek-dham-yatra","destinations"):
                links=list(dict.fromkeys(re.findall(r"href='\.\./([a-z0-9-]+)/index\.html'>(?:Details|<img)",h)))
                if links: g.append({"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i,"url":SITE+'/'+a+'/'} for i,a in enumerate(links,1)]})
            g+=[org,{"@type":"WebSite","@id":SITE+"/#website","name":CFG['brand'],"url":SITE+"/","publisher":{"@id":org["@id"]}}]
            data["@graph"]=g
            return '<script type="application/ld+json">'+json.dumps(data,ensure_ascii=False).replace('<','\\u003c')+'</script>'
        h=re.sub(r'<script type="application/ld\+json">(.*?)</script>',ld,h,1,flags=re.S)
        # parent breadcrumb visible on the page
        if parent(s):
            ps,pn=parent(s)
            h=re.sub(r"(<div class='wrap bc'><a href='[^']*'>Home</a> › )",lambda m:m[1]+f"<a href='../{ps}/index.html'>{e(pn)}</a> › ",h,1)
        # direct answer right after the breadcrumb (or hero on the home page)
        a=answer(s)
        if a:
            box=f"<section class='answerbox'><div class='wrap'><p class='answer'><b>In short:</b> {e(a)}</p></div></section>"
            if s and "class='answer'" not in h: h=re.sub(r"(<div class='wrap bc'>.*?</div>)",lambda m:m[1]+box,h,1)
            elif not s: h=h.replace("<section class='alt'><div class='wrap'><span class='kicker'>Begin here",box+"<section class='alt'><div class='wrap'><span class='kicker'>Begin here",1)
        if not (s=='hi' or s.startswith('hi-')):
            about='about-us/index.html' if not s else '../about-us/index.html'
            h=h.replace("</main>",f"<div class='wrap upd'>Reviewed by the <a href='{about}'>{CFG['brand']} editorial team</a> · Last updated <time datetime='{TODAY}'>31 December 2026</time></div></main>",1)
        PAGES[s]=h
    urls=[s for s in PAGES if s not in noindex]
    open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{SITE}/{s+'/' if s else ''}</loc><lastmod>{TODAY}</lastmod></url>" for s in urls)+'</urlset>')
    def line(s,label=None):
        h=PAGES[s]; t=html.unescape(re.search(r'<title>(.*?)</title>',h).group(1)).replace(" | "+CFG['brand'],'')
        d=html.unescape(re.search(r'name="description" content="(.*?)"',h).group(1))
        return f"- [{label or t}]({SITE}/{s+'/' if s else ''}): {d}"
    sec=lambda title,slugs: f"\n## {title}\n"+"\n".join(line(s) for s in slugs if s in PAGES)
    txt=(f"# {CFG['brand']}\n\n> Independent private pilgrimage travel planning service based in Delhi NCR, India, for the Char Dham Yatra in Uttarakhand. Not a government body, temple committee or official registration or helicopter booking website.\n\n"
      f"Contact: WhatsApp and phone {CFG['phone']}. Prices are quoted in writing on request. Facts below were last reviewed on {TODAY}.\n\n## Key facts\n- "+ANS[""]+"\n- "+ANS["helicopter-yatra"]+"\n- "+ANS["char-dham-opening-dates"]+
      sec("The four Dhams",[k+'-yatra' for k in DHAMS])+sec("Plan and register",["char-dham-yatra-2027-guide","char-dham-yatra-registration","char-dham-opening-dates","best-time-to-visit-char-dham","char-dham-route-maps","helicopter-yatra","official-information","char-dham-yatra-faq"])
      +sec("Journeys",["yatra-packages","do-dham-yatra","ek-dham-yatra","char-dham-yatra-package","char-dham-from-delhi-package","kedarnath-badrinath-package"])
      +"\n\n## Official sources\n- https://registrationandtouristcare.uk.gov.in/\n- https://heliyatra.irctc.co.in/\n- https://badrinath-kedarnath.gov.in/\n- https://uttarakhandtourism.gov.in/\n- https://ucada.in/\n")
    open(OUT+'/llms.txt','w').write(txt)
    return len(urls),len(noindex)
