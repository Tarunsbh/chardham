"""Make every logo size from logo-source.png."""
from PIL import Image, ImageDraw, ImageFilter
def make(out):
    im=Image.open('logo-source.png').convert('RGB'); W,H=im.size; k=W/1536
    # cut away the dark glow around the oval artwork
    m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
    d.ellipse([72*k,14*k,1466*k,1004*k],fill=255)
    m=m.filter(ImageFilter.GaussianBlur(3*k))
    cut=im.convert('RGBA'); cut.putalpha(m); cut=cut.crop(m.getbbox())
    def fit(w): return cut.resize((w,round(cut.height*w/cut.width)),Image.LANCZOS)
    fit(900).save(out+'/logo.webp',quality=86,method=6)
    fit(240).save(out+'/logo-sm.webp',quality=90,method=6)
    # square icon: the Om sunburst, which stays readable when tiny
    om=im.crop([int(v*k) for v in (648,28,888,268)])
    for n,s in (('icon-512.png',512),('apple-touch-icon.png',180),('favicon-48.png',48)): om.resize((s,s),Image.LANCZOS).save(out+'/'+n,optimize=True)
    # link preview card
    card=Image.new('RGB',(1200,630),(10,22,48)); l=cut.copy(); l.thumbnail((1160,610),Image.LANCZOS)
    card.paste(l,((1200-l.width)//2,(630-l.height)//2),l); card.save(out+'/og-logo.jpg',quality=88,optimize=True,progressive=True)
