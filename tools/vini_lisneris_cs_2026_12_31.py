"""Aggiunge Lis Neris Cabernet Sauvignon (46 €) ai rossi della carta vini, dopo il Fiegl Cabernet Sauvignon.
Collegato a Mescita (DVOR_WMAP "112"): se in Mescita non è ordinabile la carta lo mostra esaurito."""
import re
P = 'site/vini.html'
h = open(P, encoding='utf-8').read()
L = ['it', 'en', 'de', 'sl', 'nl']
def sp(t): return ''.join(f'<span class="{l}" lang="{l}">{x}</span>' for l, x in zip(L, t))
assert 'data-w="112"' not in h
li = ('<li class="wine wam" data-w="112" data-o="fr" data-t="ros" data-c="Lis Neris"><img class="wph" src="images/vino-ss-lisneris-cs.png" alt="Lis Neris Cabernet Sauvignon" loading="lazy"><div class="wamb"><div class="wrow"><span class="wn"><b>Lis Neris</b> Cabernet Sauvignon · Friuli Isonzo</span><span class="wf" aria-hidden="true"></span><span class="wp">€&nbsp;46</span></div>'
  '<p class="wdesc">' + sp((
    'Cabernet Sauvignon di Lis Neris, San Lorenzo Isontino: rosso pieno ed elegante, con note di ribes nero, peperone dolce e spezie.',
    'Cabernet Sauvignon by Lis Neris, San Lorenzo Isontino: a full, elegant red with notes of blackcurrant, sweet pepper and spice.',
    'Cabernet Sauvignon von Lis Neris, San Lorenzo Isontino: ein voller, eleganter Rotwein mit Noten von schwarzer Johannisbeere, süßer Paprika und Gewürzen.',
    'Cabernet sauvignon Lis Neris, San Lorenzo Isontino: polno in elegantno rdeče vino z notami črnega ribeza, sladke paprike in začimb.',
    'Cabernet sauvignon van Lis Neris, San Lorenzo Isontino: een volle, elegante rode wijn met tonen van zwarte bes, zoete paprika en specerijen.')) + '</p>'
  '<p class="wpair"><b>' + sp(('Abbinamenti', 'Pairings', 'Passende Speisen', 'Primerne jedi', 'Past bij')) + '</b> ' + sp((
    'Carni rosse, brasati, selvaggina e formaggi stagionati.',
    'Red meats, braised dishes, game and aged cheeses.',
    'Rotes Fleisch, Schmorgerichte, Wild und gereifter Käse.',
    'Rdeče meso, dušene jedi, divjačina in zorjeni siri.',
    'Rood vlees, stoofgerechten, wild en oude kazen.')) + '</p></div></li>')
h, n1 = re.subn(r'(<li class="wine[^"]*" data-w="53".*?</li>)', lambda m: m.group(1) + li, h, count=1, flags=re.S)
h, n2 = re.subn(r'(<li data-o="fr">.*?<i style="width:)38\.1%(.*?<b>)16(</b>)', r'\g<1>40.5%\g<2>17\g<3>', h, count=1, flags=re.S)
assert n1 == 1 and n2 == 1, (n1, n2)
open(P, 'w', encoding='utf-8').write(h)
print('ok')
