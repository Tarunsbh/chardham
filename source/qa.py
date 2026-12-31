import os,re,json,glob
R='dist/chardham'; bad=[]; T={}; D={}; n=wa=0
pages=glob.glob(R+'/**/index.html',recursive=True)
for f in pages:
    h=open(f).read(); base=os.path.dirname(f)
    for u in re.findall(r'''(?:href|src)=['"]([^'"]+)['"]''',h)+re.findall(r"url\('([^']+)'\)",h):
        if re.match(r'(https?:|mailto:|tel:)',u):
            if 'wa.me' in u:
                wa+=1
                if 'wa.me/919555009712' not in u: bad.append((f,'wrong number'))
            continue
        n+=1
        if u.startswith('#'): continue
        if not os.path.isfile(os.path.normpath(os.path.join(base,u.split('?')[0]))): bad.append((f,'broken',u))
    T.setdefault(re.search(r'<title>(.*?)</title>',h).group(1),[]).append(f)
    D.setdefault(re.search(r'name="description" content="(.*?)"',h).group(1),[]).append(f)
    for j in re.findall(r'ld\+json">(.*?)</script>',h,re.S): json.loads(j)
    if re.search(r'\{p\}|lorem|TODO|>None<',h): bad.append((f,'placeholder'))
    if h.count('<h1')!=1 or h.count('rel="canonical"')!=1: bad.append((f,'h1/canonical'))
dup=[v for d in (T,D) for v in d.values() if len(v)>1]
print(f"pages={len(pages)} internal_refs={n} wa_links={wa} duplicates={len(dup)} problems={len(bad)}")
print(bad[:10],dup[:3])
