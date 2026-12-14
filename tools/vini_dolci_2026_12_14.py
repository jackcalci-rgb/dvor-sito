# Riapre la sezione "Vini dolci e passiti" in site/vini.html con 2 vini Komjanc (idempotente).
# Prezzi = prezzo di vendita Odoo (pv in vini-stock.php), come per gli altri vini.
import re, json
P = 'site/vini.html'
h = open(P, encoding='utf8').read()
if '<section class="course" id="dol"' in h: raise SystemExit('sezione dolci gia presente')
L = ['it', 'en', 'de', 'sl', 'nl']
def S(t): return ''.join('<span class="%s" lang="%s">%s</span>' % (l, l, x) for l, x in zip(L, t))
AB = S(('Abbinamenti', 'Pairings', 'Passende Speisen', 'Primerne jedi', 'Past bij'))
TIT = ('Vini dolci', 'Sweet wines', 'Süßweine', 'Sladka vina', 'Zoete wijnen')
GRP = ('Vini dolci e passiti', 'Sweet and passito wines', 'Süß- und Passito-Weine', 'Sladka vina in passito', 'Zoete wijnen en passito')
INFO = ('Da fine pasto o da meditazione: dolci, avvolgenti, con note di miele e frutta matura.',
        'For the end of a meal or for sipping: sweet and enveloping, with notes of honey and ripe fruit.',
        'Zum Abschluss des Essens oder zum Genießen: süß und umhüllend, mit Noten von Honig und reifen Früchten.',
        'Za konec obroka ali za sproščeno srkanje: sladka in polna, z notami medu in zrelega sadja.',
        'Voor na de maaltijd of om van te genieten: zoet en omhullend, met tonen van honing en rijp fruit.')
W = [
 ('[KOMJANC] Picolit Collio DOC 2022 0,375 L - Komjanc', 'Picolit Collio DOC 2022 · 0,375 l', 75,
  ('Picolit di Komjanc, Collio: il grande vino dolce friulano, da uve appassite, con note di miele, albicocca secca e fiori.',
   'Picolit from Komjanc, Collio: Friuli\'s great sweet wine, from dried grapes, with notes of honey, dried apricot and flowers.',
   'Picolit von Komjanc, Collio: der große Süßwein des Friaul, aus getrockneten Trauben, mit Noten von Honig, getrockneter Aprikose und Blüten.',
   'Pikolit Komjanc, Collio: veliko sladko vino Furlanije iz sušenega grozdja, z notami medu, suhe marelice in cvetja.',
   'Picolit van Komjanc, Collio: de grote zoete wijn van Friuli, van gedroogde druiven, met tonen van honing, gedroogde abrikoos en bloemen.'),
  ('Formaggi erborinati e stagionati, crostate, biscotti secchi, oppure da solo.',
   'Blue and aged cheeses, tarts, dry biscuits, or on its own.',
   'Blau- und gereifter Käse, Mürbeteigkuchen, trockenes Gebäck oder pur.',
   'Plesnivi in zoreni siri, pite, suhi piškoti ali kar samo.',
   'Blauwe en oude kazen, taarten, droge koekjes, of gewoon puur.')),
 ('[KOMJANC] Bianco Dolce 2022 - Komjanc', 'Bianco Dolce 2022', 26,
  ('Bianco dolce di Komjanc, Collio: morbido e profumato, con note di frutta matura e miele.',
   'Sweet white from Komjanc, Collio: soft and fragrant, with notes of ripe fruit and honey.',
   'Süßer Weißwein von Komjanc, Collio: weich und duftig, mit Noten von reifen Früchten und Honig.',
   'Sladko belo vino Komjanc, Collio: mehko in dišeče, z notami zrelega sadja in medu.',
   'Zoete witte wijn van Komjanc, Collio: zacht en geurig, met tonen van rijp fruit en honing.'),
  ('Dolci secchi, strudel, formaggi di media stagionatura.',
   'Dry pastries, strudel, medium-aged cheeses.',
   'Trockenes Gebäck, Strudel, mittelalter Käse.',
   'Suho pecivo, štrudelj, srednje zoreni siri.',
   'Droog gebak, strudel, halfbelegen kaas.')),
]
m = re.search(r'window\.DVOR_WMAP=(\{.*?\});', h, re.S); WM = json.loads(m.group(1)); nxt = max(map(int, WM)) + 1
lis = ''
for k, (odoo, nome, pr, d, ab) in enumerate(W):
    w = nxt + k; WM[str(w)] = odoo
    lis += ('<li class="wine" data-w="%d" data-o="ci" data-t="dol" data-c="Komjanc"><div class="wamb"><div class="wrow"><span class="wn"><b>Komjanc</b> %s</span>'
            '<span class="wf" aria-hidden="true"></span><span class="wp">€&nbsp;%d</span></div><p class="wdesc">%s</p><p class="wpair"><b>%s</b> %s</p></div></li>'
            % (w, nome, pr, S(d), AB, S(ab)))
sec = ('<section class="course" id="dol"><h2>%s</h2><div class="wgroups"><div class="wg"><h3>%s</h3><p class="winfo">%s</p><ul class="wlist">%s</ul></div></div></section>\n'
       % (S(TIT), S(GRP), S(INFO), lis))
a = h.find('<section class="course" id="amari"'); assert a > 0
h = h[:a] + sec + h[a:]
# link nel menu delle sezioni, dopo i Rossi
r = h.find('<a href="#ros">'); r = h.find('</a>', r) + 4
h = h[:r] + '<a href="#dol">%s</a>' % S(TIT) + h[r:]
# riga nei numeri "per tipo"
c = h.find('<li data-t="ros"><b>'); c = h.find('</li>', c) + 5
h = h[:c] + '<li data-t="dol"><b>2</b><span>%s</span></li>' % S(TIT) + h[c:]
m = re.search(r'window\.DVOR_WMAP=(\{.*?\});', h, re.S)
h = h[:m.start(1)] + json.dumps(WM, ensure_ascii=False) + h[m.end(1):]
def bump(pat, n):
    global h
    mm = re.search(pat, h, re.S); assert mm, pat
    h = h[:mm.start(2)] + str(int(mm.group(2)) + n) + h[mm.end(2):]
bump(r'(data-n="wines">)(\d+)', 2); bump(r'(<li data-o="ci">.*?<b>)(\d+)', 2)
open(P, 'w', encoding='utf8').write(h); print('sezione dolci aggiunta con', len(W), 'vini')
