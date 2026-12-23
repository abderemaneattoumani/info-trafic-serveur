"""Entraîne le classeur de lignes. Usage : python entrainer.py <dossier LogHub> ../donnees/modele.json"""
import sys, re, json, random
from pathlib import Path
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold
from sklearn.metrics import accuracy_score
from exemples import M, ESSAI
random.seed(5)
# Découpage en mots : identique, à la lettre près, à js/analyse.js
RIP, RHEX, RCODE, RNUM = re.compile(r'\b\d{1,3}(?:\.\d{1,3}){3}\b'), re.compile(r'\b0x[0-9a-f]+\b'), re.compile(r'" ([1-5])\d\d '), re.compile(r'\d+')
RMOT = re.compile(r'[a-z_]{2,}')
def mots(l):
    l = RCODE.sub(r'" code\1xx ', l.lower()[:600]).replace('code2xx', 'codeok').replace('code3xx', 'codeok').replace('code4xx', 'codeabsent').replace('code5xx', 'codeerreur').replace('code1xx', 'codeok')
    l = RNUM.sub(' ', RHEX.sub(' ', RIP.sub(' adresse_ip ', l))); m = RMOT.findall(l)
    return m + [a + ' ' + b for a, b in zip(m, m[1:])]
V = dict(svc=['nginx', 'mysql', 'apache2', 'postgresql', 'docker', 'php-fpm', 'redis', 'cron', 'postfix', 'app', 'grafana', 'node', 'samba', 'bind9'], dev=['sda1', 'sdb', '/dev/sda', 'nvme0n1p2', 'dm-0'], chemin=['/var/log/syslog', '/var/lib/mysql/ibdata1', '/', '/var/www/html/index.php', '/home/alice/data', '/etc/nginx/nginx.conf', '/var/lib/postgresql/14/main', '/tmp/upload', '/srv/backup.tar'], u=['admin', 'test', 'alice', 'oracle', 'deploy', 'www-data', 'guest', 'bob', 'ubuntu'], dom=['exemple.fr', 'api.exemple.fr', 'deb.debian.org', 'mail.exemple.org'])
V['if'] = ['eth0', 'ens18', 'enp3s0', 'wlan0', 'eth1']
def remplir(t): return re.sub(r'\{(\w+)\}', lambda m: f"{random.randint(1,223)}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,254)}" if m[1] == 'ip' else str(random.randint(1, 65000)) if m[1] == 'n' else random.choice(V[m[1]]), t)
T = {k: [l for l in v.split('\n')] for k, v in M.items()}; X, y, g = [], [], []; j = 0
PRE = ['', '', 'kernel: ', 'systemd[1]: ', 'sshd[{n}]: ', '[error] {n}#{n}: *{n} ', 'ERROR ', 'warning: ', '{svc}[{n}]: ', '[notice] ', 'INFO ']
for k, l in T.items():
    for t in l:
        for _ in range(14): X.append(remplir(random.choice(PRE) + t)); y.append(k); g.append(j)
        j += 1
d = Path(sys.argv[1])
def ajouter(f, classe):
    global j
    vus = set()
    for l in (d / f).read_text(encoding='utf8', errors='replace').splitlines():
        c = classe(l)
        if c is None: continue
        s = ' '.join(mots(l)[:40])
        if s in vus: continue
        vus.add(s); X.append(l); y.append(c); g.append(j); j += 1
ajouter('OpenSSH_2k.log', lambda l: 'intrusion' if re.search(r'Failed|Invalid|failure|BREAK-IN|invalid|preauth|more auth|user unknown', l) else None)
ajouter('Linux_2k.log', lambda l: 'intrusion' if re.search(r'authentication failure|user unknown|Authentication failed', l) else 'service' if 'abnormally' in l else None if re.search(r'error|fail|warning|kill|alert', l, re.I) else 'normal')
ajouter('Apache_2k.log', lambda l: 'normal' if '[notice]' in l else 'droits' if 'forbidden' in l else 'service' if 'error state' in l else None)
y = np.array(y); g = np.array(g); print(len(X), 'lignes', j, 'messages différents')
vec = lambda: TfidfVectorizer(analyzer=mots, min_df=2, sublinear_tf=True); reg = lambda: LogisticRegression(C=12, max_iter=3000, class_weight='balanced')
ok = []
for a, b in GroupKFold(5).split(X, y, g):
    v = vec(); A = v.fit_transform([X[i] for i in a]); m = reg().fit(A, y[a]); ok.append(accuracy_score(y[b], m.predict(v.transform([X[i] for i in b]))))
print('messages cachés, 5 tours', np.round(ok, 3), np.mean(ok))
v = vec(); m = reg().fit(v.fit_transform(X), y); E = [(l, k) for k, ls in ESSAI.items() for l in ls]; p = m.predict(v.transform([l for l, _ in E])); juste = sum(a == b for a, (_, b) in zip(p, E))
print('essai écrit à part', juste, '/', len(E)); [print('  raté', b, '->', a, '|', l[:80]) for a, (l, b) in zip(p, E) if a != b]
noms = v.get_feature_names_out(); C = m.coef_; garde = np.where(np.abs(C).max(0) > 0)[0]
o = dict(classes=m.classes_.tolist(), biais=np.round(m.intercept_, 3).tolist(), mots={noms[i]: [round(float(v.idf_[i]), 2)] + [int(c) for c in np.round(C[:, i] * 100)] for i in garde}, lignes=len(X), messages=int(j), justesse=round(float(np.mean(ok)), 3), essai=[int(juste), len(E)])
Path(sys.argv[2]).write_text(json.dumps(o, separators=(',', ':'), ensure_ascii=False), encoding='utf8'); print('taille', Path(sys.argv[2]).stat().st_size // 1024, 'Ko', len(garde), 'mots')
Path(sys.argv[2]).with_name('verif.json').write_text(json.dumps([[l, k, a, round(float(q), 4)] for (l, k), a, q in zip(E, p, m.predict_proba(v.transform([l for l, _ in E])).max(1))], ensure_ascii=False), encoding='utf8')
