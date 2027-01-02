# Prezzi dei piatti dal 2 gennaio 2027 in site/menu.html (listino approvato il 23/12/2026).
# Idempotente: se il prezzo e' gia' quello nuovo non cambia nulla.
import re
P = 'site/menu.html'
h = open(P, encoding='utf8', newline='').read()
PREZZI = [
    ('Tartar di manzo', 20, 21), ('Gnocchi alla goriziana', 15, 16),
    ('Tagliolini con cervo', 20, 21), ('Canederli', 18, 19),
    ('Tagliata di manzo', 28, 29), ('Cervo ai frutti rossi', 30, 32),
    ('Filetto di scottona di Bretagna', 34, 35), ('Tiramisù', 6, 7),
    ('Strudel di mele', 6, 7), ('Rocher di Sal De Riso', 7, 8),
]
for nome, old, new in PREZZI:
    r = re.compile(r'(<h3 lang="it">' + re.escape(nome) + r'(?:<svg.*?</svg>)?</h3><span class="pr">€&nbsp;)(\d+)(</span>)', re.S)
    m = r.findall(h)
    if len(m) != 1 or int(m[0][1]) not in (old, new):
        raise SystemExit('ERRORE: %s: %s' % (nome, [x[1] for x in m]))
    h = r.sub(lambda k: k.group(1) + str(new) + k.group(3), h)
open(P, 'w', encoding='utf8', newline='').write(h)
