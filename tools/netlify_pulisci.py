#!/usr/bin/env python3
"""Solo per il sito di prova su Netlify.
Netlify inserisce nell'<head> un commento HTML ("This site is hosted on Netlify...").
React non se lo aspetta, l'hydration fallisce (errore 418) e le pagine interne perdono il contenuto.
Questo script mette subito dopo <meta charSet> un piccolo script che toglie quel commento (e gli a capo che lo accompagnano)
mentre la pagina viene letta, e poi toglie se stesso, così React trova l'HTML che si aspetta.
Uso: python3 tools/netlify_pulisci.py build"""
import sys, glob, os
JS = ('<script>(function(s){function c(){var h=document.head;if(!h)return;'
      'for(var n=h.firstChild;n;){var x=n.nextSibling;if((n.nodeType===8&&/Netlify/.test(n.data))||(n.nodeType===3&&!/\S/.test(n.data)))h.removeChild(n);n=x}}'
      'var o=new MutationObserver(c);o.observe(document.documentElement,{childList:true,subtree:true});'
      'document.addEventListener("DOMContentLoaded",function(){c();o.disconnect()});s.remove()})(document.currentScript)</script>')
dst = sys.argv[1]
n = 0
for f in glob.glob(os.path.join(dst, '**', '*.html'), recursive=True):
    s = open(f, encoding='utf-8').read()
    for tag in ('<meta charSet="utf-8"/>', '<meta charset="utf-8">', '<meta charset="UTF-8">'):
        if tag in s and JS not in s:
            s = s.replace(tag, tag + JS, 1); n += 1
            open(f, 'w', encoding='utf-8').write(s)
            break
print('Pulizia Netlify aggiunta a', n, 'pagine')
