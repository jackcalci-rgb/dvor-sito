/* Menù vivo. Legge piatti, prezzi e allergeni dalla pagina del menù e gli abbinamenti dalla carta dei vini:
   quando si aggiorna il menù non c'è niente da cambiare qui. Se qualcosa non torna, resta il menù normale. */
(function () {
  var R = document.querySelector('.lg-menu'), L = ['it', 'en', 'de', 'sl', 'nl'], li = Math.max(0, L.indexOf(document.documentElement.lang)), lang = L[li];
  if (!R || R.classList.contains('mv')) return;
  var T = {
    filtri: ['Filtri', 'Filters', 'Filter', 'Filtri', 'Filters'], cerca: ['Cerca un piatto o un ingrediente', 'Search a dish or an ingredient', 'Gericht oder Zutat suchen', 'Poišči jed ali sestavino', 'Zoek een gerecht of ingrediënt'],
    veg: ['Solo vegetariani', 'Vegetarian only', 'Nur vegetarisch', 'Samo vegetarijansko', 'Alleen vegetarisch'], evita: ['Nascondi i piatti che contengono', 'Hide dishes that contain', 'Gerichte ausblenden, die enthalten', 'Skrij jedi, ki vsebujejo', 'Verberg gerechten met'],
    nota: ['Per allergie e intolleranze parla sempre con il personale prima di ordinare.', 'For allergies and intolerances, always speak to the staff before ordering.', 'Bei Allergien und Unverträglichkeiten sprich bitte immer vor der Bestellung mit dem Personal.', 'Ob alergijah in intolerancah se pred naročilom vedno pogovorite z osebjem.', 'Overleg bij allergieën en intoleranties altijd met het personeel voordat je bestelt.'],
    niente: ['Nessun piatto con questi filtri. Togline uno, oppure chiedici: troviamo una soluzione.', 'No dish matches these filters. Remove one, or ask us and we will find a solution.', 'Kein Gericht passt zu diesen Filtern. Entferne einen oder frag uns, wir finden eine Lösung.', 'Nobena jed ne ustreza filtrom. Odstrani enega ali nas vprašaj, našli bomo rešitev.', 'Geen gerecht past bij deze filters. Verwijder er een of vraag het ons, we vinden een oplossing.'],
    all: ['Allergeni', 'Allergens', 'Allergene', 'Alergeni', 'Allergenen'], noall: ['Nessuno dei 14 allergeni indicato in tabella.', 'None of the 14 allergens listed in the table.', 'Keines der 14 Allergene in der Tabelle angegeben.', 'V tabeli ni naveden noben od 14 alergenov.', 'Geen van de 14 allergenen vermeld in de tabel.'], forse: ['possibile presenza, da verificare', 'possibly present, please check', 'möglicherweise enthalten, bitte nachfragen', 'možna prisotnost, preveri pri osebju', 'mogelijk aanwezig, vraag het na'],
    vino: ['Il vino che consigliamo', 'The wine we suggest', 'Unsere Weinempfehlung', 'Vino, ki ga priporočamo', 'De wijn die we aanraden'], agg: ['Aggiungi', 'Add', 'Hinzufügen', 'Dodaj', 'Toevoegen'], togli: ['Togli', 'Remove', 'Entfernen', 'Odstrani', 'Verwijderen'],
    tua: ['La tua scelta', 'Your choice', 'Deine Auswahl', 'Tvoj izbor', 'Jouw keuze'], pers: ['Persone', 'Guests', 'Personen', 'Osebe', 'Personen'], cop: ['Coperto', 'Cover charge', 'Gedeck', 'Pogrinjek', 'Couvert'], tot: ['Totale indicativo', 'Estimated total', 'Ungefähre Summe', 'Okvirni znesek', 'Geschat totaal'],
    solo: ['Bevande e aggiunte di tartufo escluse. Non è un ordine: lo fai al tavolo.', 'Drinks and extra truffle not included. This is not an order: you order at the table.', 'Ohne Getränke und Trüffelzugaben. Keine Bestellung: bestellt wird am Tisch.', 'Brez pijač in dodatka tartufov. To ni naročilo: naročiš pri mizi.', 'Zonder drankjes en extra truffel. Dit is geen bestelling: bestellen doe je aan tafel.'],
    pren: ['Prenota un tavolo', 'Reserve a table', 'Tisch reservieren', 'Rezerviraj mizo', 'Tafel reserveren'], mostra: ['Mostra al cameriere', 'Show to the waiter', 'Dem Kellner zeigen', 'Pokaži natakarju', 'Aan de ober tonen'], invia: ['Invia a chi viene con te', 'Send to your companions', 'An deine Begleitung senden', 'Pošlji sopotnikom', 'Stuur naar je gezelschap'], chiudi: ['Chiudi', 'Close', 'Schließen', 'Zapri', 'Sluiten'], piatti: ['piatti', 'dishes', 'Gerichte', 'jedi', 'gerechten'], piatto: ['piatto', 'dish', 'Gericht', 'jed', 'gerecht']
  }, t = function (k) { return T[k][li]; };
  /* foto vere dei piatti, già sul sito */
  var FOTO = { 'toc in braide': 'piatto-funghi-polenta', 'canederli': 'piatto-gnocchi-spinaci', 'tagliolini tartufo bianco': 'piatto-tagliatelle-tartufo', 'cervo ai frutti rossi': 'piatto-carne-frutti-di-bosco', 'filetto di scottona di bretagna': 'piatto-filetto-tartufo', 'tartar di manzo': 'piatti/tartar' };
  var norm = function (s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]+/g, ' ').trim(); };
  var el = function (tag, cl, tx) { var e = document.createElement(tag); if (cl) e.className = cl; if (tx != null) e.textContent = tx; return e; };
  var mio = function (n) { if (!n) return ''; var s = n.querySelector('span.' + lang); return (s || n).textContent.trim(); };
  var eur = function (n) { return '€ ' + (n % 1 ? n.toFixed(2).replace('.', ',') : n); };

  /* allergeni dalla tabella */
  var tab = R.querySelector('table.at'); if (!tab) return;
  var AL = [].map.call(tab.querySelectorAll('thead th'), function (h) { return mio(h.querySelector('.al')); }), righe = {};
  tab.querySelectorAll('tbody tr:not(.grp)').forEach(function (r) { righe[norm(r.querySelector('th').textContent)] = [].map.call(r.querySelectorAll('td'), function (c) { var i = c.querySelector('i'); return !i ? 0 : i.className.trim() === 'dt' ? 1 : 2; }); });
  /* l'avviso sulle tracce è quello scritto sotto la tabella */
  var avviso = ([].map.call(R.querySelectorAll('.anote p'), mio)[1] || '') + ' ' + t('nota');
  var P = [].map.call(R.querySelectorAll('.course .dish'), function (d) {
    var h = d.querySelector('h3'), nome = [].filter.call(h.childNodes, function (n) { return n.nodeType === 3; }).map(function (n) { return n.data; }).join('').trim(), k = norm(nome);
    return { d: d, nome: nome, k: k, veg: !!h.querySelector('svg'), pr: parseFloat(d.querySelector('.pr').textContent.replace(/[^\d,]/g, '').replace(',', '.')), desc: mio(d.querySelector('p:not(.tn)')), tn: mio(d.querySelector('.tn')), al: righe[k] || null, foto: FOTO[k], q: 0, cat: d.closest('.course').id, testo: norm(nome + ' ' + d.textContent) };
  });
  if (!P.length || P.some(function (p) { return !p.al || !(p.pr > 0); })) return; // piatto senza riga in tabella: meglio il menù normale che un filtro sbagliato

  R.classList.add('mv');
  var calmo = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var cambia = function (f) { if (document.startViewTransition && !calmo) { P.forEach(function (p, i) { var r = p.d.getBoundingClientRect(); p.d.style.viewTransitionName = r.bottom > -200 && r.top < innerHeight + 200 ? 'pi' + i : 'none'; }); var v = document.startViewTransition(f); v.finished.finally(function () { P.forEach(function (p) { p.d.style.viewTransitionName = ''; }); }); } else f(); };

  /* righe dei piatti */
  P.forEach(function (p) {
    var c = el('div', 'dish-c'), h = p.d.querySelector('h3'), nb = el('button', 'dish-n'); nb.type = 'button'; nb.setAttribute('aria-haspopup', 'dialog'); while (p.d.firstChild) c.appendChild(p.d.firstChild);
    while (h.firstChild) nb.appendChild(h.firstChild); h.appendChild(nb); c.appendChild(c.querySelector('.pr')); nb.onclick = function () { scheda(p); };
    var lato = el('div', 'dish-d'); if (p.foto) { var im = el('img', 'dish-f'); im.src = '/images/' + p.foto + '.jpg'; im.alt = ''; im.loading = 'lazy'; im.width = im.height = 104; lato.appendChild(im); }
    p.b = el('button', 'piu'); p.b.type = 'button'; lato.appendChild(p.b);
    p.d.append(c, lato);
    p.b.onclick = function () { metti(p, p.q ? 0 : 1); };
  });

  /* barra */
  var barra = el('div', 'mv-barra'), bi = el('div', 'mv-barra-in'), cat = el('nav', 'mv-cat'), segno = el('i'), bf = el('button', 'mv-t'), nf = el('b');
  cat.setAttribute('aria-label', 'Menù'); cat.appendChild(segno); bf.type = 'button'; bf.append(t('filtri'), nf); bf.setAttribute('aria-expanded', 'false');
  var CO = [].slice.call(R.querySelectorAll('.course')), V = CO.map(function (s) { var a = el('a', '', mio(s.querySelector('h2'))); a.href = location.pathname + '#' + s.id; a.onclick = function (e) { e.preventDefault(); s.scrollIntoView({ behavior: calmo ? 'auto' : 'smooth' }); history.replaceState(null, '', location.pathname + '#' + s.id); }; cat.appendChild(a); s.conta = el('small'); s.querySelector('h2').appendChild(s.conta); return a; });
  var FL = el('div', 'mv-filtri'), fi = el('div'), ce = el('input', 'mv-cerca'); ce.type = 'search'; ce.placeholder = t('cerca'); ce.setAttribute('aria-label', t('cerca'));
  var F = { veg: false, no: {} }, chip = function (box, tx, f) { var b = el('button', '', tx); b.type = 'button'; b.setAttribute('aria-pressed', 'false'); b.onclick = function () { var on = b.getAttribute('aria-pressed') !== 'true'; b.setAttribute('aria-pressed', on); f(on); cambia(filtra); }; box.appendChild(b); };
  var g1 = el('div', 'mv-chips'), g2 = el('div', 'mv-chips'); chip(g1, t('veg'), function (o) { F.veg = o; });
  AL.forEach(function (n, i) { if (P.some(function (p) { return p.al[i]; })) chip(g2, n, function (o) { F.no[i] = o; }); });
  fi.append(ce, g1, el('p', 'mv-gr', t('evita')), g2, el('p', 'mv-nota', avviso)); FL.appendChild(fi);
  bf.onclick = function () { var o = FL.classList.toggle('su'); bf.setAttribute('aria-expanded', o); if (o && matchMedia('(pointer:fine)').matches) ce.focus({ preventScroll: true }); };
  ce.oninput = function () { filtra(); };
  bi.append(cat, bf); barra.append(bi, FL); var main = R.querySelector('main'); main.insertBefore(barra, main.firstChild);
  var vuoto = el('p', 'mv-niente', t('niente')); vuoto.hidden = true; vuoto.setAttribute('role', 'status'); barra.after(vuoto);
  function filtra() {
    var q = norm(ce.value), n = 0, att = (F.veg ? 1 : 0) + Object.keys(F.no).filter(function (i) { return F.no[i]; }).length + (q ? 1 : 0);
    P.forEach(function (p) { var ok = (!F.veg || p.veg) && !p.al.some(function (a, i) { return a && F.no[i]; }) && (!q || q.split(' ').every(function (w) { return p.testo.indexOf(w) >= 0; })); p.d.classList.toggle('via', !ok); if (ok) n++; });
    CO.forEach(function (s, i) { var k = P.filter(function (p) { return p.cat === s.id && !p.d.classList.contains('via'); }).length; s.classList.toggle('vuota', !k); V[i].style.opacity = k ? '' : .35; s.conta.textContent = k + ' ' + t(k === 1 ? 'piatto' : 'piatti'); });
    nf.textContent = att || ''; vuoto.hidden = n > 0; if (window.ScrollTrigger) ScrollTrigger.refresh();
  }
  var qui = -1, raf = 0, segna = function () { raf = 0; var k = 0; CO.forEach(function (s, i) { if (!s.classList.contains('vuota') && s.getBoundingClientRect().top < innerHeight * .42) k = i; }); if (k === qui) return; qui = k; V.forEach(function (a, i) { if (i === k) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); }); var a = V[k]; segno.style.width = a.offsetWidth + 'px'; segno.style.transform = 'translateX(' + a.offsetLeft + 'px)'; cat.scrollTo({ left: a.offsetLeft - (cat.clientWidth - a.offsetWidth) / 2, behavior: calmo ? 'auto' : 'smooth' }); };
  addEventListener('scroll', function () { raf = raf || requestAnimationFrame(segna); }, { passive: true }); addEventListener('resize', function () { qui = -1; segna(); });

  /* finestre */
  function finestra(cl) { var d = el('dialog', 'mv-s ' + (cl || '')), x = el('button', 'mv-x'); x.type = 'button'; x.setAttribute('aria-label', t('chiudi')); x.onclick = function () { d.close(); }; d.onclick = function (e) { if (e.target === d) { var r = d.getBoundingClientRect(); if (e.clientX < r.left || e.clientY < r.top) d.close(); } }; d.onclose = function () { d.remove(); document.documentElement.style.overflow = ''; }; d.appendChild(x); R.appendChild(d); d.apri = function () { document.documentElement.style.overflow = 'hidden'; d.showModal(); }; return d; }
  /* vini: dalla carta, con la disponibilità della cantina */
  var vini; function carta() {
    return vini = vini || Promise.all([fetch((lang === 'it' ? '' : '/' + lang) + '/vini.html').then(function (r) { return r.ok ? r.text() : ''; }), fetch('/vini-stock.php', { cache: 'no-cache' }).then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; })]).then(function (z) {
      var D = new DOMParser().parseFromString(z[0], 'text/html'), MAP = {}; try { JSON.parse(D.getElementById('lg-js').textContent).forEach(function (x) { var i = (x.code || '').indexOf('DVOR_WMAP'); if (i < 0) return; var a = x.code.indexOf('{', i), b = a, n = 0, s = 0; for (; b < x.code.length; b++) { var h = x.code[b]; if (s) { if (h === '\\') b++; else if (h === '"') s = 0; } else if (h === '"') s = 1; else if (h === '{') n++; else if (h === '}' && !--n) break; } MAP = JSON.parse(x.code.slice(a, b + 1)); }); } catch (e) {}
      var nn = function (s) { return norm(String(s || '').replace(/^\s*\[[^\]]*\]\s*/, '')); }, q = {}, nord = {}; ((z[1] && z[1].ok && z[1].items) || []).forEach(function (x) { var k = nn(x.name); q[k] = (q[k] || 0) + (+x.qty || 0); if (x.ord === 0) nord[k] = 1; });
      return [].map.call(D.querySelectorAll('.wx[data-w]'), function (a) { var w = a.getAttribute('data-w'), k = nn(MAP[w]), img = D.querySelector('li.wine[data-w="' + w + '"] img.wph'), s = a.querySelector('.wx-name>span'); return { w: w, via: MAP[w] && k in q && (q[k] <= 0 || nord[k]), casa: a.querySelector('.wx-name b').textContent, nome: mio(s), pr: a.querySelector('.wx-price').textContent, img: img && img.getAttribute('src'), con: [].map.call(a.querySelectorAll('.wx-pair li'), function (l) { return norm(l.textContent); }) }; }).filter(function (v) { return !v.via; });
    });
  }
  function scheda(p) {
    var d = finestra(), b = el('div', 'mv-in'); d.setAttribute('aria-label', p.nome);
    if (p.foto) { var im = el('img', 'mv-foto'); im.src = '/images/' + p.foto + '.jpg'; im.alt = p.nome; d.appendChild(im); }
    b.append(el('h2', '', p.nome), el('p', '', p.desc)); if (p.tn) b.appendChild(el('p', '', p.tn));
    b.appendChild(el('h3', '', t('all'))); var u = el('ul', 'mv-al'); p.al.forEach(function (a, i) { if (a) u.appendChild(el('li', '', AL[i] + (a === 2 ? ' (' + t('forse') + ')' : ''))); }); b.appendChild(u.children.length ? u : el('p', '', t('noall'))); b.appendChild(el('p', 'mv-nota', avviso));
    var v = el('div'); b.appendChild(v); d.appendChild(b);
    var az = el('div', 'mv-az'), bt = el('button', 'mv-p', t(p.q ? 'togli' : 'agg')); bt.type = 'button'; bt.onclick = function () { metti(p, p.q ? 0 : 1); d.close(); }; az.append(el('span', '', eur(p.pr)), bt); d.appendChild(az); d.apri();
    carta().then(function (W) { W = W.filter(function (w) { return w.con.indexOf(p.k) >= 0; }).sort(function (a, b) { return parseFloat(a.pr.replace(/[^\d]/g, '')) - parseFloat(b.pr.replace(/[^\d]/g, '')); }).slice(0, 3); if (!W.length || !d.open) return; v.appendChild(el('h3', '', t('vino'))); var g = el('div', 'mv-vini'); W.forEach(function (w) { var a = el('a'), s = el('span'); a.href = (lang === 'it' ? '' : '/' + lang) + '/vini.html#evidenza'; if (w.img) { var i = el('img'); i.src = '/' + w.img.replace(/^\//, ''); i.alt = ''; a.appendChild(i); } else a.appendChild(el('i')); s.append(el('b', '', w.casa), el('small', '', w.nome)); a.append(s, el('span', '', w.pr)); g.appendChild(a); }); v.appendChild(g); }).catch(function () {});
  }

  /* la tua scelta: resta sul telefono di chi guarda, non parte nessun ordine */
  var persone = 2, vas = el('button', 'mv-vas'), vn = el('span'), vt = el('b'); vas.type = 'button'; vas.append(vn, vt); R.appendChild(vas); vas.onclick = scelta;
  var cop = 0, mc = /€\s*(\d+)/.exec((R.querySelector('.mnote p:last-child') || {}).textContent || ''); if (mc) cop = +mc[1];
  var tot = function () { return P.reduce(function (s, p) { return s + p.q * p.pr; }, 0); }, quanti = function () { return P.reduce(function (s, p) { return s + p.q; }, 0); };
  function salva() { try { localStorage.setItem('dvor-scelta', JSON.stringify({ n: persone, p: P.filter(function (p) { return p.q; }).map(function (p) { return [p.k, p.q]; }), d: Date.now() })); } catch (e) {} }
  function aggiorna() { P.forEach(function (p) { p.d.classList.toggle('scelto', p.q > 0); p.b.setAttribute('aria-pressed', p.q > 0); p.b.setAttribute('aria-label', t(p.q ? 'togli' : 'agg') + ': ' + p.nome); }); var n = quanti(); vn.textContent = t('tua') + ', ' + n + ' ' + t(n === 1 ? 'piatto' : 'piatti'); vt.textContent = eur(tot()); vas.classList.toggle('su', n > 0); vas.tabIndex = n ? 0 : -1; vas.setAttribute('aria-hidden', n ? 'false' : 'true'); }
  function metti(p, q) { p.q = Math.max(0, Math.min(20, q)); aggiorna(); salva(); }
  function conta(v, f, nome) { var b = el('div', 'mv-n'), m = el('button', '', '−'), s = el('span', '', v), g = el('button', '', '+'); m.type = g.type = 'button'; m.setAttribute('aria-label', '− ' + nome); g.setAttribute('aria-label', '+ ' + nome); m.onclick = function () { f(-1); }; g.onclick = function () { f(1); }; b.append(m, s, g); return b; }
  function scelta() {
    var d = finestra(), b = el('div', 'mv-in'); d.setAttribute('aria-label', t('tua')); d.appendChild(b);
    var dis = function () {
      b.replaceChildren(el('h2', '', t('tua'))); var u = el('ul', 'mv-l'), K = P.filter(function (p) { return p.q; }); if (!K.length) { d.close(); return; }
      K.forEach(function (p) { var l = el('li'); l.append(el('b', '', p.nome), conta(p.q, function (x) { metti(p, p.q + x); dis(); }, p.nome), el('span', '', eur(p.pr * p.q))); u.appendChild(l); }); b.appendChild(u);
      var r = el('div', 'mv-r'); r.append(el('span', '', t('pers')), conta(persone, function (x) { persone = Math.max(1, Math.min(30, persone + x)); salva(); dis(); }, t('pers'))); b.appendChild(r);
      if (cop) { var c = el('div', 'mv-r'); c.append(el('span', '', t('cop') + ' ' + persone + ' × ' + eur(cop)), el('span', '', eur(cop * persone))); b.appendChild(c); }
      var to = el('div', 'mv-r tot'); to.append(el('span', '', t('tot')), el('span', '', eur(tot() + cop * persone))); b.append(to, el('p', '', t('solo')));
      var z = el('div', 'mv-b'), a = el('a', 'mv-p', t('pren')); a.href = 'https://prenota.osteriadvor.com/'; a.setAttribute('data-track', 'prenota'); a.addEventListener('click', function () { d.close(); });
      var mo = el('button', 'mv-p v', t('mostra')); mo.type = 'button'; mo.onclick = function () { d.close(); tavolo(K); }; z.append(a, mo);
      if (navigator.share) { var s = el('button', 'mv-p v', t('invia')); s.type = 'button'; s.onclick = function () { navigator.share({ title: 'Dvor', text: t('tua') + ':\n' + K.map(function (p) { return p.q + ' × ' + p.nome; }).join('\n') + '\n' + t('tot') + ': ' + eur(tot() + cop * persone), url: location.origin + location.pathname }).catch(function () {}); }; z.appendChild(s); }
      b.appendChild(z);
    }; dis(); if (quanti()) d.apri();
  }
  /* per il cameriere: sempre in italiano, grande, anche se chi sceglie legge in un'altra lingua */
  function tavolo(K) { var d = finestra('mv-tav'), b = el('div', 'mv-in'); b.lang = 'it'; b.appendChild(el('h2', '', persone === 1 ? '1 persona' : persone + ' persone')); var u = el('ul', 'mv-l'); K.forEach(function (p) { var l = el('li'); l.append(el('span', '', p.q + ' ×'), el('b', '', p.nome)); u.appendChild(l); }); b.appendChild(u); d.appendChild(b); d.setAttribute('aria-label', t('mostra')); d.apri(); }
  try { var S = JSON.parse(localStorage.getItem('dvor-scelta') || 'null'); if (S && Date.now() - S.d < 864e5) { persone = S.n || 2; S.p.forEach(function (x) { var p = P.filter(function (p) { return p.k === x[0]; })[0]; if (p) p.q = x[1]; }); } } catch (e) {}
  filtra(); aggiorna(); segna(); if (document.fonts) document.fonts.ready.then(function () { qui = -1; segna(); });
  if (location.hash === '#allergeni') bf.click();
})();
