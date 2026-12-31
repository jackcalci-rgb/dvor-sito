"""Carta vini: toglie il banner Gambero Rosso e mette in evidenza i vini scelti per il menù di San Silvestro (31/12/2026).
Riusa nomi, prezzi e descrizioni (5 lingue) dalle righe della carta. Uso: python3 tools/vini_san_silvestro_2026_12_31.py"""
import re
P = 'site/vini.html'
h = open(P, encoding='utf-8').read()
L = ['it', 'en', 'de', 'sl', 'nl']
def sp(t): return ''.join(f'<span class="{l}" lang="{l}">{x}</span>' for l, x in zip(L, t))

# (data-w, portata, piatto)
SCELTA = [
 ('68', ('Aperitivo', 'Aperitif', 'Aperitif', 'Aperitiv', 'Aperitief'),
        ('Polpettine', 'Small meatballs', 'Fleischbällchen', 'Mesne kroglice', 'Gehaktballetjes')),
 ('35', ('Antipasto', 'Starter', 'Vorspeise', 'Predjed', 'Voorgerecht'),
        ('Millefoglie con spuma di formaggi e speck', 'Millefeuille with cheese mousse and speck', 'Millefeuille mit Käseschaum und Speck', 'Listnato testo s sirno peno in špehom', 'Millefeuille met kaasmousse en speck')),
 ('93', ('Primo', 'First course', 'Erster Gang', 'Prvi hod', 'Eerste gang'),
        ('Mezze lune ai funghi con tartufo nero istriano', 'Mushroom half-moon pasta with Istrian black truffle', 'Halbmond-Teigtaschen mit Pilzen und schwarzem Istrien-Trüffel', 'Polmeseci z gobami in istrskim črnim tartufom', 'Halvemaantjes met paddenstoelen en zwarte Istrische truffel')),
 ('23', ('Risotto', 'Risotto', 'Risotto', 'Rižota', 'Risotto'),
        ('Risotto al radicchio tardivo con Formadi Frant', 'Late radicchio risotto with Formadi Frant cheese', 'Risotto mit spätem Radicchio und Formadi Frant', 'Rižota s poznim radičem in sirom Formadi Frant', 'Risotto met late radicchio en Formadi Frant')),
 ('49', ('Secondo', 'Main course', 'Hauptgang', 'Glavna jed', 'Hoofdgerecht'),
        ('Brasato al vino rosso con purè', 'Red wine braise with mashed potatoes', 'Schmorbraten in Rotwein mit Kartoffelpüree', 'Dušena pečenka v rdečem vinu s pirejem', 'Stoofvlees in rode wijn met puree')),
 ('59', ('Dolce', 'Dessert', 'Dessert', 'Sladica', 'Dessert'),
        ('Panna cotta al Pelinkovac con crumble', 'Pelinkovac panna cotta with crumble', 'Panna cotta mit Pelinkovac und Crumble', 'Panna cotta s pelinkovcem in krušnimi drobtinami', 'Panna cotta met Pelinkovac en crumble')),
 ('55', ('Mezzanotte', 'Midnight', 'Mitternacht', 'Polnoč', 'Middernacht'),
        ('Cotechino e lenticchie', 'Cotechino sausage with lentils', 'Cotechino mit Linsen', 'Cotechino z lečo', 'Cotechino met linzen')),
]

def card(w, portata, piatto):
    li = re.search(r'<li class="wine[^"]*" data-w="%s".*?</li>' % w, h, re.S).group(0)
    prod = re.search(r'<span class="wn"><b>(.*?)</b>\s*(.*?)</span><span class="wf"', li, re.S)
    price = re.search(r'<span class="wp">(.*?)</span>', li).group(1)
    desc = re.search(r'<p class="wdesc">(.*?)</p>', li, re.S).group(1)
    return (f'<article class="wx" data-w="{w}"><div class="wx-top"><span class="wx-type">{sp(portata)}</span>'
            f'<span class="wx-price">{price}</span></div><h3 class="wx-name"><b>{prod.group(1)}</b><span>{prod.group(2)}</span></h3>'
            f'<p class="wx-desc">{desc}</p><div class="wx-pair"><span class="wx-lbl">{sp(("In tavola", "At the table", "Am Tisch", "Za mizo", "Aan tafel"))}</span>'
            f'<ul><li>{sp(piatto)}</li></ul></div></article>')

sez = ('<section class="featured ss" id="evidenza"><div class="wrap"><h2>'
  + sp(('La nostra scelta per la notte di San Silvestro', 'Our pick for New Year’s Eve', 'Unsere Auswahl für die Silvesternacht', 'Naš izbor za silvestrovo', 'Onze keuze voor oudejaarsavond'))
  + '</h2><p class="fsub">'
  + sp(('Un vino per ogni portata del menù del 31 dicembre, dall’aperitivo al brindisi di mezzanotte.',
        'One wine for each course of the 31 December menu, from the aperitif to the midnight toast.',
        'Ein Wein zu jedem Gang des Menüs vom 31. Dezember, vom Aperitif bis zum Anstoßen um Mitternacht.',
        'Eno vino za vsak hod menija 31. decembra, od aperitiva do polnočne zdravice.',
        'Eén wijn bij elke gang van het menu van 31 december, van het aperitief tot de toost om middernacht.'))
  + '</p><div class="fgrid wxg">' + ''.join(card(*c) for c in SCELTA) + '</div><p class="wx-note">'
  + sp(('Abbinamenti pensati per il menù di San Silvestro. Annate e disponibilità su richiesta.',
        'Pairings chosen for the New Year’s Eve menu. Vintages and availability on request.',
        'Abgestimmt auf das Silvestermenü. Jahrgänge und Verfügbarkeit auf Anfrage.',
        'Izbor za silvestrski meni. Letniki in razpoložljivost na zahtevo.',
        'Combinaties gekozen voor het oudejaarsmenu. Jaargangen en beschikbaarheid op aanvraag.'))
  + '</p></div></section>')

h, n1 = re.subn(r'<!--grb-->.*?<!--/grb-->\s*', '', h, count=1, flags=re.S)
h, n2 = re.subn(r'<section class="featured" id="evidenza">.*?</section>', lambda m: sez, h, count=1, flags=re.S)
h, n3 = re.subn(r'(<style id="grb">)', r'<style id="ss">.ss .wx-pair li{white-space:normal}</style>\1', h, count=1)
assert n1 == n2 == n3 == 1
open(P, 'w', encoding='utf-8').write(h)
print('ok')
