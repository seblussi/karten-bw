# Fertige Karte fuer die Ausgabe vorbereiten: ausgabe.py aus/de ziel/
# Legt alle Teile mit Pruefsumme in einen Ordner und schreibt verzeichnis.json (Ablauf deutschland.yml, Auftrag "herausgeben")
import hashlib, json, os, shutil, sys
quelle, ziel = sys.argv[1:3]
v = json.load(open(os.path.join(quelle, 'verzeichnis.json'))); os.makedirs(ziel, exist_ok=True)
v['teile'] = sorted(v['teile']); summen = []; n = 0
for t in v['teile']:
    p = os.path.join(quelle, t); d = open(p, 'rb').read(); summen.append(hashlib.sha256(d).hexdigest()); n += len(d); shutil.move(p, os.path.join(ziel, os.path.basename(t)))
assert n == v['groesse'], 'Teile unvollstaendig'
v['teile'] = [os.path.basename(t) for t in v['teile']]; v['summen'] = summen
json.dump(v, open(os.path.join(ziel, 'verzeichnis.json'), 'w'), ensure_ascii=False)
print(v['stand'], len(summen), 'Teile', n, 'Bytes')
