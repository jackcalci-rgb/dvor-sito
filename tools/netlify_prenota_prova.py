#!/usr/bin/env python3
"""Solo per il sito di prova su Netlify.
Copia la versione di prova della nuova pagina di prenotazione (netlify-prova/prenota-prova, con la scelta del tavolo in 3D)
in build/prenota-prova e fa puntare lì i bottoni «Prenota» e il riquadro di prenota.html, al posto di prenota.osteriadvor.com.
La versione di prova non parla con nessun server: non salva prenotazioni e non manda email.
I dati letti dal server vero (evento.php?json=1) e l'iscrizione alla newsletter (m.php) restano come sono.
Uso: python3 tools/netlify_prenota_prova.py build"""
import sys, glob, os, re, shutil
dst = sys.argv[1]
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'netlify-prova', 'prenota-prova')
shutil.copytree(src, os.path.join(dst, 'prenota-prova'), dirs_exist_ok=True)
LINK = re.compile(r'https://prenota\.osteriadvor\.com/(?=[?"\'\\])')   # /, /?embed=1, ma non /evento.php o /m.php
ORIG = re.compile(r'\\"https://prenota\.osteriadvor\.com\\"|"https://prenota\.osteriadvor\.com"')  # controllo dei messaggi del riquadro
n = 0
files = glob.glob(os.path.join(dst, '**', '*.html'), recursive=True) + glob.glob(os.path.join(dst, '**', '*.js'), recursive=True)
for f in files:
    if os.sep + 'prenota-prova' + os.sep in f:
        continue
    s = open(f, encoding='utf-8').read()
    t = ORIG.sub('location.origin', LINK.sub('/prenota-prova/', s))
    if t != s:
        open(f, 'w', encoding='utf-8').write(t); n += 1
print('Prenotazione di prova collegata in', n, 'file')
