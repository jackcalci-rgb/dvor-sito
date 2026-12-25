"""Allinea i prezzi della carta vini (site/vini.html) al prezzo di vendita Odoo (pv di vini-stock.php).
Uso: python3 tools/vini_prezzi_odoo_2026_12_25.py stock.json [data-w da saltare...]"""
import re, json, sys
P = 'site/vini.html'
h = open(P, encoding='utf-8').read()
s = json.load(open(sys.argv[1]))
skip = set(sys.argv[2:])
wmap = json.loads(re.search(r'window\.DVOR_WMAP=(\{.*?\});', h).group(1))
norm = lambda n: re.sub(r'^\[[^\]]*\]\s*', '', n or '').strip()
od = {norm(i['name']): i['pv'] for i in s['items'] if i.get('pv') is not None}
fmt = lambda v: str(int(v)) if float(v).is_integer() else f"{v:.2f}".replace('.', ',')
n = 0
def li(m):
    global n
    w = m.group(1); pv = od.get(norm(wmap.get(w)))
    if pv is None or w in skip: return m.group(0)
    new = re.sub(r'(<span class="wp">€&nbsp;)([\d.,]+)(</span>)', lambda x: x.group(1) + fmt(pv) + x.group(3), m.group(0))
    if new != m.group(0): n += 1
    return new
h = re.sub(r'<li class="wine[^"]*" data-w="(\d+)".*?</li>', li, h, flags=re.S)
open(P, 'w', encoding='utf-8').write(h)
print('prezzi cambiati:', n)
