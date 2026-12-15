"""Visuel des posts groupes Facebook (DA crème, 4 pièces entières, 1080x1350).
Usage : python3 visuel.py [--vinted] <dossier_viz2frip> <sortie.jpg> ID1 ID2 ID3 ID4
  IDn = id de products.js (RA… pour Romain, numéros/V… pour Malo), ou ID=Libellé, ou ID=Libellé=Prix.
  --vinted : version groupes Vinted (pièces de Romain seulement, PRIX VINTED à donner en 3e champ, bas = dressing @air2frip).
Refuse une pièce vendue ou retirée. Nécessite playwright (chromium)."""
import asyncio, json, os, sys
from playwright.async_api import async_playwright
H = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(H, '..', 'story', 'fonts')
A = sys.argv[1:]
VINTED = A[0] == '--vinted'
if VINTED: A = A[1:]
viz, out, args = A[0], A[1], A[2:6]
s = open(os.path.join(viz, 'products.js')).read()
P = {p['id']: p for p in json.loads(s[s.index('['):s.rindex(']') + 1])}
items = []
for a in args:
    pid, _, rest = a.partition('=')
    lab, _, vprice = rest.partition('=')
    p = P[pid]
    if p.get('available') is False or p.get('sold'):
        sys.exit(f'{pid} n\'est plus disponible : choisis une autre pièce')
    lab = lab or f"{p.get('brand','')} · {p.get('category','')} · {p.get('size','')}"
    if VINTED and not vprice: sys.exit(f'{pid} : donne le prix Vinted (ID=Libellé=Prix)')
    price = float(vprice.replace(',', '.')) if vprice else p['price']; price = f"{int(price)} €" if float(price) == int(float(price)) else f"{price:.2f} €".replace('.', ',')
    img = 'file://' + os.path.abspath(os.path.join(viz, (p.get('cover') or f'img/{pid}.jpg').split('?')[0]))
    items.append((img, lab, price))
F = f"""<style>@font-face{{font-family:'Outfit';src:url('file://{FONTS}/Outfit.ttf');font-weight:100 900}}
@font-face{{font-family:'Cormorant';src:url('file://{FONTS}/Cormorant-Italic.ttf');font-weight:300 700;font-style:italic}}
*{{box-sizing:border-box}}body{{margin:0}}
.s{{width:1080px;height:1350px;position:relative;overflow:hidden;background:#F3EADF;font-family:'Outfit';color:#17224D}}
.tr{{font-size:20px;letter-spacing:.22em;text-transform:uppercase;color:#3E4462}}
.it{{font-family:'Cormorant';font-style:italic}}
.g{{position:absolute;left:0;right:0;top:290px;display:grid;grid-template-columns:332px 332px;gap:14px 20px;justify-content:center}}
.c img{{width:332px;height:443px;object-fit:contain;border-radius:8px;display:block;box-shadow:0 6px 18px rgba(23,34,77,.10);background:#e9e4dc}}
.c .l{{display:flex;justify-content:space-between;align-items:baseline;margin-top:9px;font-size:19px;color:#3E4462}}
.c .p{{font-weight:600;color:#2747A6;font-size:22px}}</style>"""
SUB = 'Vêtements de marque en seconde main · sur Vinted' if VINTED else 'Vêtements de marque en seconde main · by Malo &amp; Romain'
FOOT_L = 'Pièces uniques · envoi sous 48 h · lots dès 2 pièces' if VINTED else 'Pièces uniques · −10 % dès 3 pièces · retrait gratuit'
FOOT_R = 'Vinted : air2frip' if VINTED else 'viz2frip.be'
cards = ''.join(f'<div class="c"><img src="{i}"><div class="l"><span>{t}</span><span class="p">{p}</span></div></div>' for i, t, p in items)
html = f'''{F}<div class="s">
<div style="position:absolute;left:90px;right:90px;top:52px;display:flex;justify-content:space-between;align-items:center;padding-bottom:18px;border-bottom:1px solid rgba(23,34,77,.22)"><img src="file://{H}/logo-air2frip.svg" style="height:42px"><span class="tr">Liège · Seraing</span></div>
<div style="position:absolute;left:0;right:0;top:138px;text-align:center"><div class="it" style="font-size:82px;font-weight:500;line-height:1">Le style, sans le prix du neuf.</div>
<div class="tr" style="margin-top:20px">{SUB}</div></div>
<div class="g">{cards}</div>
<div style="position:absolute;left:90px;right:90px;top:1290px;display:flex;justify-content:space-between;align-items:center">
<span style="font-size:20px;color:#3E4462">{FOOT_L}</span>
<span style="font-size:32px;font-weight:600;color:#2747A6">{FOOT_R}</span></div></div>'''
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        tmp = os.path.abspath(out) + '.html'; open(tmp, 'w').write(html)
        await pg.goto('file://' + tmp); await pg.wait_for_timeout(1200)
        await pg.screenshot(path=out, type='jpeg', quality=93); await b.close(); os.remove(tmp)
asyncio.run(main())
print('ok', out)
