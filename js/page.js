import { creerIA, analyser, masquer } from './analyse.js';
import { SAVOIR, STATIONS } from './savoir.js';
import { EN, outils } from './textes.js';
const $ = (s) => document.querySelector(s), $$ = (s) => [...document.querySelectorAll(s)];
const el = (n, c, t) => { const e = document.createElement(n); if (c) e.className = c; if (t !== undefined) e.textContent = t; return e; };
if (window.top !== window.self) document.body.textContent = ''; // jamais dans le cadre d'un autre site
else demarrer().catch(() => { $('#annonce').textContent = document.documentElement.lang === 'en' ? 'The page could not load. Check your connection, then reload.' : "La page n'a pas pu se charger. Vérifiez votre connexion, puis rechargez."; $('#info').setAttribute('aria-busy', 'false'); });

async function demarrer() {
  const lit = (k) => { try { return localStorage.getItem(k); } catch { return null; } }, l = lit('langue'); let en = l ? l === 'en' : !navigator.language.startsWith('fr'), T = outils(en), dernier = null;
  const FR = Object.fromEntries($$('[data-t]').map((e) => [e.dataset.t, e.textContent])), modele = await fetch('donnees/modele.json').then((r) => { if (!r.ok) throw new Error('modele'); return r.json(); }), ia = creerIA(modele);
  const d = (p) => p[en ? 1 : 0], dire = (t) => { $('#dit').textContent = ''; setTimeout(() => { $('#dit').textContent = t; }, 50); };
  function parler() { T = outils(en); document.documentElement.lang = en ? 'en' : 'fr'; document.title = en ? EN.titre : FR.titre; $$('[data-t]').forEach((e) => { e.textContent = en ? EN[e.dataset.t] : T.v(FR[e.dataset.t]); }); $('#langue').textContent = en ? 'Français' : 'English'; $('#langue').lang = en ? 'fr' : 'en'; $('#ligne').setAttribute('aria-label', en ? 'State of the server' : 'État du serveur'); $('#c4').textContent = T.score(modele); if (dernier) montrer(dernier); }
  async function copier(texte, b) { const avant = b.textContent; let ok = true; try { await navigator.clipboard.writeText(texte); } catch { ok = false; } b.textContent = ok ? T.copiee : T.copie; dire(ok ? T.copiee : T.rate); setTimeout(() => { b.textContent = avant; }, 1600); }

  const annonce = (r) => { const [un] = r.incidents; if (!un) return [T.calme, '']; const s = SAVOIR[un.type], suites = r.incidents.filter((e) => e.racine === un.type && e !== un), autres = r.incidents.filter((e) => !e.cause && e !== un);
    return [`${T.maj(d(s.court))}${un.type === 'entree' ? '' : T.depuis(un.heure)}.`, [suites.length && T.suite(suites.map((e) => d(SAVOIR[e.type].court))), autres.length && T.aussi(autres.map((e) => d(SAVOIR[e.type].court)))].filter(Boolean).join(' ')]; };
  const commande = (c, e) => c.replace('{ip}', e.ips[0]?.[0] ?? 'ADRESSE').replace('{compte}', /^[a-z_][a-z0-9_-]{0,31}$/i.test(e.compte ?? '') ? e.compte : 'COMPTE');
  /* Surligne les mots qui ont fait pencher l'IA. */
  function surligner(li, p) {
    const forts = new Map(); for (const [m, v] of p.votes) for (const x of m.split(' ')) forts.set(x, (forts.get(x) ?? 0) + v); const max = Math.max(...forts.values(), 0.001), texte = p.ligne.length > 320 ? p.ligne.slice(0, 320) + '…' : p.ligne; let i = 0;
    for (const m of texte.matchAll(/[A-Za-z_]{2,}/g)) { const f = (forts.get(m[0].toLowerCase()) ?? 0) / max; if (f < 0.3) continue; li.append(texte.slice(i, m.index), el('mark', f < 0.55 ? 'peu' : '', m[0])); i = m.index + m[0].length; } li.append(texte.slice(i));
  }
  function montrer(r) {
    dernier = r; const [a, s] = annonce(r); $('#annonce').textContent = a; $('#suite').textContent = s; const n = r.incidents.reduce((x, e) => x + e.nombre, 0); $('#compte').textContent = T.lues(r.lues, n, r.doutes) + (r.coupe ? T.coupe : '');
    $('#ligne').replaceChildren(...STATIONS.map(([k, fr, an]) => { const g = Math.max(0, ...r.incidents.filter((e) => SAVOIR[e.type].st === k).map((e) => e.gravite)), li = el('li', '', en ? an : fr), etat = g >= 3 ? 2 : g ? 1 : 0; li.dataset.etat = etat; li.append(' ', el('span', '', T.ETAT[g === 5 ? 3 : etat])); return li; }));
    $('#incidents').replaceChildren(...r.incidents.map((e, i) => { const s2 = SAVOIR[e.type], b = el('details'), t = el('summary'), c = el('div', 'corps'), g = el('span', e.gravite >= 3 ? 'badge fort' : 'badge', e.gravite >= 3 ? '' : '!'); g.ariaHidden = 'true'; b.open = i === 0; t.append(g, el('span', '', d(s2.titre))); c.append(el('p', '', d(s2.quoi)));
      if (e.cause) c.append(el('p', '', T.cause(d(SAVOIR[e.cause].court)))); c.append(el('p', 'vu', T.vu(e.nombre, e.heure, e.fin) + (['intrusion', 'entree'].includes(e.type) && e.ips.length ? `. ${T.adresse(e.ips)}.` : '.')));
      const o = el('ol', 'etapes'); for (const [p, cmd] of s2.faire) { const li = el('li', '', T.v(p[0], p[1])), z = el('div', 'cmd'), x = commande(cmd, e), k = el('button', 'copie', T.copie), code = el('code', '', x); k.type = 'button'; code.tabIndex = 0; k.setAttribute('aria-label', `${T.copie} ${x}`); k.addEventListener('click', () => copier(x, k)); z.append(code, k); li.append(z); o.append(li); }
      const u = el('ul', 'preuves'); for (const p of e.preuves) { const li = el('li'); li.append(el('b', '', T.ligne(p.numero))); surligner(li, p); u.append(li); } c.append(el('h3', '', T.faire), o, el('h3', '', T.preuves), u); b.append(t, c); return b; }));
    $('#rapport').hidden = !r.incidents.length; $('#info').setAttribute('aria-busy', 'false');
  }
  function lire(foyer) { const t = $('#journal').value; if (!t.trim()) { dernier = null; $('#annonce').textContent = T.vide; $('#suite').textContent = $('#compte').textContent = ''; $('#incidents').replaceChildren(); $('#rapport').hidden = true; if (foyer) $('#annonce').focus(); return; } montrer(analyser(t, ia)); if (foyer) { $('#annonce').focus({ preventScroll: true }); if (innerWidth < 900) $('#ligne').scrollIntoView({ block: 'start', behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' }); } }
  let demande = 0; const presse = (n) => $$('[data-ex]').forEach((b) => b.setAttribute('aria-pressed', b.dataset.ex === n));
  async function exemple(n, foyer) { const moi = ++demande, t = await fetch(`donnees/exemples/${n}.log`).then((r) => r.text()); if (moi !== demande) return; $('#journal').value = t; $('#journal').scrollTop = 0; presse(n); lire(foyer); }
  $$('[data-ex]').forEach((b) => b.addEventListener('click', () => exemple(b.dataset.ex, true).catch(() => dire(T.vide))));
  $('#journal').addEventListener('input', () => { demande++; presse(''); }); $('#lire').addEventListener('click', () => lire(true)); $('#ouvrir').addEventListener('click', () => $('#fichier').click());
  async function fichier(f) { if (!f) return; demande++; const refus = (m) => { $('#annonce').textContent = m; $('#annonce').focus(); }; if (f.size > 3e6) return refus(T.lourd); const t = await f.text(); if (t.includes('\0')) return refus(T.binaire); $('#journal').value = t; presse(''); lire(true); }
  $('#fichier').addEventListener('change', (e) => { fichier(e.target.files[0]); e.target.value = ''; });
  $('#journal').addEventListener('dragover', (e) => e.preventDefault()); $('#journal').addEventListener('drop', (e) => { if (e.dataTransfer.files[0]) { e.preventDefault(); fichier(e.dataTransfer.files[0]); } });
  $('#copier').addEventListener('click', (e) => { const [a, s] = annonce(dernier), L = [`${T.rapport} : ${a}`, s, '']; for (const i of dernier.incidents) { const s2 = SAVOIR[i.type]; L.push(d(s2.titre), `  ${T.vu(i.nombre, i.heure, i.fin)}. ${d(s2.quoi)}`, ...s2.faire.map(([p, c], k) => `  ${k + 1}. ${d(p)}  ${commande(c, i)}`), ''); } const t = L.join('\n'); copier($('#masquer').checked ? masquer(t) : t, e.currentTarget); });
  $('#langue').addEventListener('click', () => { en = !en; try { localStorage.setItem('langue', en ? 'en' : 'fr'); } catch { /* stockage refusé */ } parler(); });
  parler(); await exemple('disque', false); document.documentElement.dataset.pret = '1';
  if ('serviceWorker' in navigator && isSecureContext) { const r = window.trustedTypes?.createPolicy('horsligne', { createScriptURL: () => 'sw.js' }); navigator.serviceWorker.register(r ? r.createScriptURL('') : 'sw.js').catch(() => {}); }
}
