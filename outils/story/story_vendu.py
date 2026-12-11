"""Story Instagram « Vendu » dans la DA air2frip (1080x1920 JPG), sans navigateur.
Usage : python3 story_vendu.py <photo.jpg> "<Nom de la pièce>" "<Couleur · Taille · parti le 11 décembre>" <sortie.jpg>
"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
H = os.path.dirname(os.path.abspath(__file__))
CREAM=(243,234,223); INK=(23,34,77); COB=(39,71,166); SEC=(62,68,98)
def F(name, size, w=None):
    f = ImageFont.truetype(os.path.join(H,'fonts',name), size)
    if w:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f
def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur+' '+w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines
def make(photo, piece, details, out):
    im = Image.new('RGB', (1080,1920), CREAM); d = ImageDraw.Draw(im)
    logo = Image.open(os.path.join(H,'logo.png')).convert('RGBA'); logo = logo.resize((int(logo.width*50/logo.height),50), Image.LANCZOS)
    im.paste(logo, (120, 236), logo)
    ft = F('Outfit.ttf', 24, 400); lab = 'V E N D U'
    d.text((960-d.textlength(lab,font=ft), 248), lab, font=ft, fill=SEC)
    d.line([(120,308),(960,308)], fill=(208,202,200), width=1)
    ph = Image.open(photo).convert('RGB'); W,Hh = 840,1050
    r = max(W/ph.width, Hh/ph.height); ph = ph.resize((int(ph.width*r)+1, int(ph.height*r)+1), Image.LANCZOS)
    x0 = (ph.width-W)//2; y0 = (ph.height-Hh)//2; im.paste(ph.crop((x0,y0,x0+W,y0+Hh)), (120,330))
    # pastille Vendu
    sh = Image.new('L', (1080,1920), 0); ImageDraw.Draw(sh).ellipse((700,1220,1000,1520), fill=70)
    sh = sh.filter(ImageFilter.GaussianBlur(18)); im.paste(Image.new('RGB',(1080,1920),INK), (0,0), sh)
    d = ImageDraw.Draw(im); d.ellipse((700,1210,1000,1510), fill=CREAM, outline=COB, width=3)
    fv = F('Cormorant-Italic.ttf', 104, 500); tw = d.textlength('Vendu', font=fv)
    d.text((850, 1360), 'Vendu', font=fv, fill=COB, anchor='mm')
    fp = F('Cormorant.ttf', 60, 600); y = 1420
    for ln in wrap(d, piece, fp, 540)[:2]:
        d.text((120, y), ln, font=fp, fill=INK); y += 64
    fd = F('Outfit.ttf', 30, 400)
    d.text((120, y+14), details, font=fd, fill=SEC)
    d.text((120, 1600), 'Chaque pièce est unique : une fois partie, elle ne revient pas.', font=fd, fill=SEC)
    fb = F('Outfit.ttf', 26, 500); b = 'VIZ2FRIP.BE  ·  TOUTES NOS PIÈCES'
    d.text((540 - d.textlength(b, font=fb)/2, 1760), b, font=fb, fill=SEC)
    im.save(out, quality=93)
if __name__ == '__main__':
    make(*sys.argv[1:5])
