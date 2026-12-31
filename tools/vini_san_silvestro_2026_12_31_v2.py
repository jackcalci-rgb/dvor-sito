"""Carta vini, San Silvestro v2: due o tre vini a scelta per ogni portata (sostituisce la sezione #evidenza creata da vini_san_silvestro_2026_12_31.py).
Nomi e prezzi presi dalle righe della carta. Uso: python3 tools/vini_san_silvestro_2026_12_31_v2.py"""
import re
P = 'site/vini.html'
h = open(P, encoding='utf-8').read()
L = ['it', 'en', 'de', 'sl', 'nl']
def sp(t): return ''.join(f'<span class="{l}" lang="{l}">{x}</span>' for l, x in zip(L, t))

# (portata, piatto, [data-w dei vini])
SCELTA = [
 (('Aperitivo', 'Aperitif', 'Aperitif', 'Aperitiv', 'Aperitief'),
  ('Bollicine e polpettine', 'Sparkling wine and small meatballs', 'Schaumwein und Fleischbällchen', 'Peneče vino in mesne kroglice', 'Bubbels en gehaktballetjes'), ['68', '67']),
 (('Antipasto', 'Starter', 'Vorspeise', 'Predjed', 'Voorgerecht'),
  ('Millefoglie con spuma di formaggi e speck', 'Millefeuille with cheese mousse and speck', 'Millefeuille mit Käseschaum und Speck', 'Listnato testo s sirno peno in špehom', 'Millefeuille met kaasmousse en speck'), ['35', '32', '1']),
 (('Primo', 'First course', 'Erster Gang', 'Prvi hod', 'Eerste gang'),
  ('Mezze lune ai funghi con tartufo nero istriano', 'Mushroom half-moon pasta with Istrian black truffle', 'Halbmond-Teigtaschen mit Pilzen und schwarzem Istrien-Trüffel', 'Polmeseci z gobami in istrskim črnim tartufom', 'Halvemaantjes met paddenstoelen en zwarte Istrische truffel'), ['93', '34', '88']),
 (('Risotto', 'Risotto', 'Risotto', 'Rižota', 'Risotto'),
  ('Risotto al radicchio tardivo con Formadi Frant', 'Late radicchio risotto with Formadi Frant cheese', 'Risotto mit spätem Radicchio und Formadi Frant', 'Rižota s poznim radičem in sirom Formadi Frant', 'Risotto met late radicchio en Formadi Frant'), ['23', '3', '10']),
 (('Secondo', 'Main course', 'Hauptgang', 'Glavna jed', 'Hoofdgerecht'),
  ('Brasato al vino rosso con purè', 'Red wine braise with mashed potatoes', 'Schmorbraten in Rotwein mit Kartoffelpüree', 'Dušena pečenka v rdečem vinu s pirejem', 'Stoofvlees in rode wijn met puree'), ['49', '48', '50', '112']),
 (('Dolce', 'Dessert', 'Dessert', 'Sladica', 'Dessert'),
  ('Panna cotta al Pelinkovac con crumble', 'Pelinkovac panna cotta with crumble', 'Panna cotta mit Pelinkovac und Crumble', 'Panna cotta s pelinkovcem in krušnimi drobtinami', 'Panna cotta met Pelinkovac en crumble'), ['59', '83']),
 (('Mezzanotte', 'Midnight', 'Mitternacht', 'Polnoč', 'Middernacht'),
  ('Cotechino e lenticchie', 'Cotechino sausage with lentils', 'Cotechino mit Linsen', 'Cotechino z lečo', 'Cotechino met linzen'), ['55', '78']),
]

def vino(w):
    if isinstance(w, tuple):
        return f'<li><img class="ssb" src="{w[3]}" alt="" loading="lazy"><span class="ssn"><b>{w[0]}</b><small>{w[1]}</small></span><span class="ssp">{w[2]}</span></li>'
    li = re.search(r'<li class="wine[^"]*" data-w="%s".*?</li>' % w, h, re.S).group(0)
    prod = re.search(r'<span class="wn"><b>(.*?)</b>\s*(.*?)</span><span class="wf"', li, re.S)
    price = re.search(r'<span class="wp">(.*?)</span>', li).group(1)
    desc = re.search(r'<p class="wdesc">(.*?)</p>', li, re.S).group(1)
    im = re.search(r'<img class="wph" src="([^"]+)"', li)
    src = im.group(1) if im else f'images/vino-ss-{w}.png'
    return f'<li data-w="{w}"><img class="ssb" src="{src}" alt="" loading="lazy"><span class="ssn"><b>{prod.group(1)}</b><small>{prod.group(2)}</small><span class="ssd">{desc}</span></span><span class="ssp">{price}</span></li>'

def card(portata, piatto, vini):
    return (f'<article class="wx"><div class="wx-top"><span class="wx-type">{sp(portata)}</span></div>'
            f'<h3 class="wx-name"><b>{sp(piatto)}</b></h3><ul class="ssl">{"".join(vino(w) for w in vini)}</ul></article>')

import math, random
random.seed(31)
def burst(cx, cy, r, col, n=18):
    o = f'<g class="fw" style="transform-origin:{cx}px {cy}px">'
    for k in range(n):
        a = 2 * math.pi * k / n; r1 = r * 0.28; r2 = r * (0.8 + 0.2 * random.random())
        x1, y1, x2, y2 = cx + r1 * math.cos(a), cy + r1 * math.sin(a), cx + r2 * math.cos(a), cy + r2 * math.sin(a)
        o += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="2" stroke-linecap="round"/>'
        o += f'<circle cx="{cx + (r2 + 7) * math.cos(a):.1f}" cy="{cy + (r2 + 7) * math.sin(a):.1f}" r="2.2" fill="{col}"/>'
    return o + '</g>'
stars = ''.join(f'<circle cx="{random.uniform(0,1200):.0f}" cy="{random.uniform(0,300):.0f}" r="{random.choice([0.8,1.1,1.5])}" fill="#F3E6C8" opacity="{random.uniform(.3,.9):.2f}"/>' for _ in range(70))
svg = ('<svg class="ssfw" viewBox="0 0 1200 420" preserveAspectRatio="xMidYMid slice" aria-hidden="true">' + stars
       + burst(170, 120, 95, '#E2C27A') + burst(420, 70, 55, '#C46A5A', 14) + burst(800, 105, 80, '#F3E6C8', 16)
       + burst(1040, 150, 105, '#E2C27A', 20) + burst(610, 190, 45, '#E2C27A', 12) + burst(300, 260, 40, '#F3E6C8', 12) + '</svg>')
BOTTIGLIE = ['67', '68', '59', '55', '83', '32', '10']
def foto(w):
    li = re.search(r'<li class="wine[^"]*" data-w="%s".*?</li>' % w, h, re.S).group(0)
    return re.search(r'<img class="wph" src="([^"]+)"', li).group(1)
bott = ''.join(f'<img src="{foto(w)}" alt="" loading="lazy">' for w in BOTTIGLIE)
banner = ('<div class="ssban">' + svg + '<div class="ssban-t"><span class="ssdate">31·12</span><span class="sscap">'
          + sp(('Cenone di San Silvestro', 'New Year’s Eve dinner', 'Silvester-Dinner', 'Silvestrska večerja', 'Oudejaarsdiner'))
          + '</span></div><div class="ssbot">' + bott + '</div></div>')
sez = ('<section class="featured ss" id="evidenza"><div class="wrap">' + banner + '<h2>'
  + sp(('La nostra scelta per la notte di San Silvestro', 'Our pick for New Year’s Eve', 'Unsere Auswahl für die Silvesternacht', 'Naš izbor za silvestrovo', 'Onze keuze voor oudejaarsavond'))
  + '</h2><p class="fsub">'
  + sp(('Per ogni portata del menù del 31 dicembre, due o tre vini a scelta: dall’aperitivo al brindisi di mezzanotte.',
        'For each course of the 31 December menu, two or three wines to choose from, from the aperitif to the midnight toast.',
        'Zu jedem Gang des Menüs vom 31. Dezember zwei oder drei Weine zur Auswahl, vom Aperitif bis zum Anstoßen um Mitternacht.',
        'Za vsak hod menija 31. decembra dve ali tri vina po izbiri, od aperitiva do polnočne zdravice.',
        'Bij elke gang van het menu van 31 december twee of drie wijnen naar keuze, van het aperitief tot de toost om middernacht.'))
  + '</p><div class="fgrid wxg">' + ''.join(card(*c) for c in SCELTA) + '</div><p class="wx-note">'
  + sp(('Abbinamenti pensati per il menù di San Silvestro. Annate e disponibilità su richiesta.',
        'Pairings chosen for the New Year’s Eve menu. Vintages and availability on request.',
        'Abgestimmt auf das Silvestermenü. Jahrgänge und Verfügbarkeit auf Anfrage.',
        'Izbor za silvestrski meni. Letniki in razpoložljivost na zahtevo.',
        'Combinaties gekozen voor het oudejaarsmenu. Jaargangen en beschikbaarheid op aanvraag.'))
  + '</p></div></section>')

CSS = ('<style id="ss">'
       '.ssban{position:relative;overflow:hidden;max-width:1100px;height:420px;margin:0 auto 3rem;border:1px solid #3a2f22;background:radial-gradient(ellipse at 50% 0%,#2a2238 0%,#16121c 55%,#0d0b0a 100%);color:#F3E6C8}'
       '.ssfw{position:absolute;inset:0;width:100%;height:100%}'
       '.fw{animation:ssfw 4.5s ease-out infinite;opacity:0}.fw:nth-of-type(2){animation-delay:1.1s}.fw:nth-of-type(3){animation-delay:2.2s}.fw:nth-of-type(4){animation-delay:.6s}.fw:nth-of-type(5){animation-delay:3s}.fw:nth-of-type(6){animation-delay:1.7s}'
       '@keyframes ssfw{0%{opacity:0;transform:scale(.3)}12%{opacity:1}60%{opacity:.85;transform:scale(1)}100%{opacity:0;transform:scale(1.05)}}'
       '@media (prefers-reduced-motion:reduce){.fw{animation:none;opacity:.8}}'
       '.ssban-t{position:absolute;top:1.6rem;left:0;right:0;text-align:center;z-index:2}'
       '.ssdate{display:block;font-family:var(--serif);font-size:4.2rem;line-height:1;letter-spacing:.06em;color:#E2C27A;text-shadow:0 0 24px rgba(226,194,122,.45)}'
       '.sscap{display:block;margin-top:.4rem;font-size:.72rem;letter-spacing:.32em;text-transform:uppercase;color:#F3E6C8}'
       '.ssbot{position:absolute;left:0;right:0;bottom:0;height:62%;display:flex;justify-content:center;align-items:flex-end;gap:.4rem;padding-bottom:18px;background:linear-gradient(transparent 55%,rgba(0,0,0,.55));z-index:1}'
       '.ssbot::after{content:"";position:absolute;left:8%;right:8%;bottom:16px;height:1px;background:linear-gradient(90deg,transparent,#E2C27A,transparent);opacity:.6}'
       '.ssbot img{height:88%;width:auto;filter:drop-shadow(0 10px 14px rgba(0,0,0,.7)) drop-shadow(0 0 18px rgba(226,194,122,.18))}'
       '.ssbot img:nth-child(4){height:100%}.ssbot img:nth-child(3),.ssbot img:nth-child(5){height:94%}'
       '@media (max-width:700px){.ssban{height:330px;margin:0 -0.5rem 2.2rem}.ssdate{font-size:3rem}.ssbot{gap:0}.ssbot img{height:70%}.ssbot img:nth-child(4){height:80%}.ssbot img:nth-child(3),.ssbot img:nth-child(5){height:75%}.ssbot img:nth-child(1),.ssbot img:nth-child(7){display:none}}'
       '.ssb{width:34px;height:96px;object-fit:contain;flex:none;filter:drop-shadow(0 4px 6px rgba(0,0,0,.35))}.ssn{flex:1;line-height:1.35}.ssd{display:block;margin-top:.3rem;color:var(--muted);font-size:.86rem;line-height:1.5}'
       '.ss .wx-name b{font-size:1.45rem}.ss .wx-name b span{color:inherit;font-size:inherit}.ssl{list-style:none;margin:1rem 0 0;padding:0}'
       '.ssl li{display:flex;align-items:center;gap:.9rem;padding:.6rem 0;border-top:1px solid var(--line)}'
       '.ssl li b{font-family:var(--serif);font-weight:500;font-size:1.15rem;margin-right:.4rem}.ssl small{color:var(--muted);font-size:.88rem}'
       '.ssp{font-family:var(--serif);font-size:1.15rem;white-space:nowrap}</style>')
h, n1 = re.subn(r'<section class="featured ss" id="evidenza">.*?</section>', lambda m: sez, h, count=1, flags=re.S)
h, n2 = re.subn(r'<style id="ss">.*?</style>', lambda m: CSS, h, count=1, flags=re.S)
assert n1 == n2 == 1
open(P, 'w', encoding='utf-8').write(h)
print('ok')
