/* Lit un journal, ligne par ligne. Tout se passe sur l'appareil. */
export const MAX_LIGNES = 20000, MAX_CAR = 3e6;
/* Découpage en mots : identique à outils/entrainer.py */
const MOT = /[a-z_]{2,}/g;
const propre = (l) => l.slice(0, 600).toLowerCase().replace(/" ([1-5])\d\d /g, (_, c) => `" code${c}xx `).replaceAll('code2xx', 'codeok').replaceAll('code3xx', 'codeok').replaceAll('code4xx', 'codeabsent').replaceAll('code5xx', 'codeerreur').replaceAll('code1xx', 'codeok').replace(/\b\d{1,3}(?:\.\d{1,3}){3}\b/g, ' adresse_ip ').replace(/\b0x[0-9a-f]+\b/g, ' ').replace(/\d+/g, ' ');
const mots = (l) => { const m = propre(l).match(MOT) ?? []; return m.concat(m.slice(1).map((b, i) => `${m[i]} ${b}`)); };

export function creerIA(modele) {
  const dico = new Map(Object.entries(modele.mots)), K = modele.classes, NORMAL = K.indexOf('normal');
  /* Chaque mot connu vote pour un type d'incident. On additionne, le plus gros total gagne. */
  function juger(ligne) {
    const tf = new Map(); for (const m of mots(ligne)) if (dico.has(m)) tf.set(m, (tf.get(m) ?? 0) + 1);
    if (!tf.size) return { type: 'normal', surete: 0, votes: [] };
    let norme = 0; const x = [...tf].map(([m, n]) => { const v = (1 + Math.log(n)) * dico.get(m)[0]; norme += v * v; return [m, v]; }); norme = Math.sqrt(norme);
    const s = [...modele.biais]; for (const [m, v] of x) { const w = dico.get(m); for (let c = 0; c < K.length; c++) s[c] += v / norme * w[c + 1] / 100; }
    const max = Math.max(...s), i = s.indexOf(max); let z = 0; for (const a of s) z += Math.exp(a - max);
    return { type: K[i], surete: 1 / z, votes: i === NORMAL ? [] : x.map(([m, v]) => [m, v / norme * dico.get(m)[i + 1] / 100]).filter((a) => a[1] > 0.12).sort((a, b) => b[1] - a[1]) };
  }
  return { juger };
}

const HEURE = /\b(\d{2}:\d{2}:\d{2})\b/, IP = /\b(?:\d{1,3}\.){3}\d{1,3}\b/, ENTREE = /\bAccepted (?:password|keyboard-interactive\/pam) for (\S{1,64}) from (\d{1,3}(?:\.\d{1,3}){3})\b/;
export const GRAVITE = { entree: 5, disque_panne: 4, disque_plein: 4, memoire: 4, reseau: 4, base: 3, service: 3, web: 3, dns: 3, certificat: 2, intrusion: 2, droits: 1 };
/* Ce qui peut provoquer quoi. */
export const CAUSES = { web: ['base', 'service', 'memoire', 'disque_plein', 'disque_panne', 'reseau', 'dns', 'droits'], base: ['disque_plein', 'disque_panne', 'memoire', 'reseau'], service: ['disque_plein', 'disque_panne', 'memoire', 'droits'], dns: ['reseau'], certificat: ['dns', 'reseau'], disque_plein: [], droits: [] };
export function analyser(texte, ia) {
  const lignes = texte.slice(0, MAX_CAR).split(/\r?\n/).slice(0, MAX_LIGNES), types = new Map(), echecs = new Map(); let lues = 0, normales = 0, doutes = 0;
  const noter = (type, i, ligne, r) => { let e = types.get(type); if (!e) types.set(type, e = { type, nombre: 0, debut: i, heure: null, fin: null, preuves: [], ips: new Map() }); e.nombre++; const h = HEURE.exec(ligne)?.[1] ?? null; e.heure ??= h; e.fin = h ?? e.fin; const p = IP.exec(ligne)?.[0]; if (p) e.ips.set(p, (e.ips.get(p) ?? 0) + 1); if (e.preuves.length < 40) e.preuves.push({ numero: i + 1, ligne, votes: r.votes, surete: r.surete }); };
  lignes.forEach((l, i) => {
    if (!l.trim()) return; lues++;
    const a = ENTREE.exec(l); if (a && (echecs.get(a[2]) ?? 0) >= 5) { noter('entree', i, l, { surete: 1, votes: [] }); types.get('entree').compte = a[1]; return; }
    const r = ia.juger(l);
    if (r.type === 'normal') { normales++; return; } if (r.surete < 0.45) { doutes++; return; }
    if (r.type === 'intrusion') { const p = IP.exec(l)?.[0]; if (p) echecs.set(p, (echecs.get(p) ?? 0) + 1); }
    noter(r.type, i, l, r);
  });
  // Un ou deux mots de passe refusés, c'est la vie normale d'un serveur.
  const it = types.get('intrusion'); if (it && it.nombre < 5) { normales += it.nombre; types.delete('intrusion'); }
  const incidents = [...types.values()];
  for (const e of incidents) { e.gravite = GRAVITE[e.type]; e.cause = (CAUSES[e.type] ?? []).map((c) => types.get(c)).filter((c) => c && c.debut <= e.debut + 2 && GRAVITE[c.type] >= GRAVITE[e.type]).sort((a, b) => b.gravite - a.gravite || a.debut - b.debut)[0]?.type ?? null; e.preuves.sort((a, b) => b.surete - a.surete); e.preuves = e.preuves.slice(0, 3).sort((a, b) => a.numero - b.numero); e.ips = [...e.ips].sort((a, b) => b[1] - a[1]).slice(0, 3); }
  const racine = (t) => { const e = types.get(t); return e.cause ? racine(e.cause) : t; };
  incidents.forEach((e) => { e.racine = racine(e.type); });
  incidents.sort((a, b) => (a.cause ? 1 : 0) - (b.cause ? 1 : 0) || b.gravite - a.gravite || a.debut - b.debut);
  return { incidents, lues, normales, doutes, coupe: texte.length > MAX_CAR || texte.split('\n', MAX_LIGNES + 2).length > MAX_LIGNES + 1 };
}
export const masquer = (s) => s.replace(/\b(\d{1,3})\.\d{1,3}\.\d{1,3}\.\d{1,3}\b/g, '$1.x.x.x');
