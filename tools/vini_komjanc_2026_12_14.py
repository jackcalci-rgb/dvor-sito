# Aggiunge 4 vini Komjanc nuovi (da Odoo, 14/12/2026) alla carta fissa di site/vini.html (idempotente).
# Prezzi di carta = prezzo di vendita Odoo (senza IVA) + 10%: si passano da riga di comando.
# Uso: python3 tools/vini_komjanc_2026_12_14.py <bratje> <cabernet franc> <merlot> <pinot nero>
import re, json, sys
P = 'site/vini.html'
h = open(P, encoding='utf8').read()
if 'Bianco Bratje Collio DOC 2025 - Komjanc' in h: raise SystemExit('gia presenti')
PR = [int(x) for x in sys.argv[1:5]]; assert len(PR) == 4, 'servono 4 prezzi'
L = ['it', 'en', 'de', 'sl', 'nl']
def S(t): return ''.join('<span class="%s" lang="%s">%s</span>' % (l, l, x) for l, x in zip(L, t))
AB = S(('Abbinamenti', 'Pairings', 'Passende Speisen', 'Primerne jedi', 'Past bij'))
W = [
 ('Collio Bianco e cuvée', 'bia', 'bia', '[KOMJANC] Bianco Bratje Collio DOC 2025 - Komjanc', 'Bratje · Collio Bianco DOC 2025',
  ('Il bianco di casa Komjanc, Collio: uvaggio di vitigni bianchi del Collio, ampio e armonico, con frutta gialla e finale sapido.',
   'Komjanc\'s house white, Collio: a blend of Collio white grapes, broad and harmonious, with yellow fruit and a savoury finish.',
   'Der Hauswein von Komjanc, Collio: Cuvée aus weißen Collio-Rebsorten, voll und harmonisch, mit gelben Früchten und würzigem Abgang.',
   'Belo vino družine Komjanc, Collio: zvrst belih sort iz Brd, polno in harmonično, z rumenim sadjem in slanim zaključkom.',
   'De huiswitte wijn van Komjanc, Collio: blend van witte Collio-druiven, vol en harmonieus, met geel fruit en een hartige afdronk.'),
  ('Antipasti misti, primi con verdure o pesce, carni bianche.',
   'Mixed starters, pasta with vegetables or fish, white meats.',
   'Gemischte Vorspeisen, Primi mit Gemüse oder Fisch, helles Fleisch.',
   'Mešane predjedi, prve jedi z zelenjavo ali ribami, belo meso.',
   'Gemengde voorgerechten, pasta met groenten of vis, wit vlees.')),
 ('Cabernet Franc e Cabernet Sauvignon', 'ros', 'ros', '[KOMJANC] Cabernet Franc Collio DOC 2024 - Komjanc', 'Cabernet Franc Collio DOC 2024',
  ('Cabernet Franc di Komjanc, Collio: fruttato ed erbaceo, con note di peperone e piccoli frutti rossi.',
   'Cabernet Franc from Komjanc, Collio: fruity and herbaceous, with notes of bell pepper and small red fruits.',
   'Cabernet Franc von Komjanc, Collio: fruchtig und kräuterig, mit Noten von Paprika und roten Beeren.',
   'Cabernet Franc Komjanc, Collio: sadno in zeliščno, z notami paprike in drobnega rdečega sadja.',
   'Cabernet Franc van Komjanc, Collio: fruitig en kruidig, met tonen van paprika en rood klein fruit.'),
  ('Salumi, carni alla griglia, formaggi di media stagionatura.',
   'Cured meats, grilled meats, medium-aged cheeses.',
   'Wurstwaren, gegrilltes Fleisch, mittelalter Käse.',
   'Suhomesnati izdelki, meso na žaru, srednje zoreni siri.',
   'Vleeswaren, gegrild vlees, halfbelegen kaas.')),
 ('Merlot', 'ros', 'ros', '[KOMJANC] Merlot Collio DOC 2023 - Komjanc', 'Merlot Collio DOC 2023',
  ('Merlot di Komjanc, Collio: morbido e rotondo, con note di ciliegia e prugna.',
   'Merlot from Komjanc, Collio: soft and round, with notes of cherry and plum.',
   'Merlot von Komjanc, Collio: weich und rund, mit Noten von Kirsche und Pflaume.',
   'Merlot Komjanc, Collio: mehak in okrogel, z notami češnje in slive.',
   'Merlot van Komjanc, Collio: zacht en rond, met tonen van kers en pruim.'),
  ('Carni rosse, arrosti, piatti di selvaggina leggera.',
   'Red meats, roasts, light game dishes.',
   'Rotes Fleisch, Braten, leichte Wildgerichte.',
   'Rdeče meso, pečenke, lažje jedi iz divjačine.',
   'Rood vlees, gebraad, lichte wildgerechten.')),
 ('Pinot Nero', 'ros', 'ros', '[KOMJANC] Pinot Nero Collio DOC 2023 - Komjanc', 'Pinot Nero Collio DOC 2023',
  ('Pinot Nero di Komjanc, Collio: elegante e leggero, con note di fragola e lampone.',
   'Pinot Noir from Komjanc, Collio: elegant and light, with notes of strawberry and raspberry.',
   'Pinot Noir von Komjanc, Collio: elegant und leicht, mit Noten von Erdbeere und Himbeere.',
   'Modri pinot Komjanc, Collio: eleganten in lahek, z notami jagode in maline.',
   'Pinot Noir van Komjanc, Collio: elegant en licht, met tonen van aardbei en framboos.'),
  ('Carni bianche, funghi, formaggi freschi, anche con il pesce.',
   'White meats, mushrooms, fresh cheeses, also with fish.',
   'Helles Fleisch, Pilze, Frischkäse, auch zu Fisch.',
   'Belo meso, gobe, sveži siri, tudi k ribam.',
   'Wit vlees, paddenstoelen, verse kaas, ook bij vis.')),
]
m = re.search(r'window\.DVOR_WMAP=(\{.*?\});', h, re.S); WM = json.loads(m.group(1)); nxt = max(map(int, WM)) + 1
add = {}
for k, ((grp, sec, typ, odoo, nome, d, ab), pr) in enumerate(zip(W, PR)):
    w = nxt + k; WM[str(w)] = odoo
    li = ('<li class="wine" data-w="%d" data-o="ci" data-t="%s" data-c="Komjanc"><div class="wamb"><div class="wrow"><span class="wn"><b>Komjanc</b> %s</span>'
          '<span class="wf" aria-hidden="true"></span><span class="wp">€&nbsp;%d</span></div><p class="wdesc">%s</p><p class="wpair"><b>%s</b> %s</p></div></li>'
          % (w, typ, nome, pr, S(d), AB, S(ab)))
    add.setdefault((sec, grp), []).append(li)
for (sec, grp), lis in add.items():
    s0 = h.find('<section class="course" id="%s"' % sec); assert s0 > 0, sec
    g0 = h.find('<h3><span class="it" lang="it">%s</span>' % grp, s0); assert g0 > 0, grp
    u1 = h.find('</ul>', g0); h = h[:u1] + ''.join(lis) + h[u1:]
m = re.search(r'window\.DVOR_WMAP=(\{.*?\});', h, re.S)
h = h[:m.start(1)] + json.dumps(WM, ensure_ascii=False) + h[m.end(1):]
def bump(pat, n):
    global h
    mm = re.search(pat, h, re.S); assert mm, pat
    h = h[:mm.start(2)] + str(int(mm.group(2)) + n) + h[mm.end(2):]
bump(r'(data-n="wines">)(\d+)', 4); bump(r'(<li data-t="bia"><b>)(\d+)', 1); bump(r'(<li data-t="ros"><b>)(\d+)', 3); bump(r'(<li data-o="ci">.*?<b>)(\d+)', 4)
open(P, 'w', encoding='utf8').write(h); print('aggiunti', len(W))
