# Fertige Karte fuer die Ausgabe vorbereiten: ausgabe.py aus/de umriss.poly ziel/
# Aufruf im Ablauf deutschland.yml, Auftrag "herausgeben"
# Legt alle Teile mit Pruefsumme in einen Ordner und schreibt verzeichnis.json. "voll": Kacheln der Stufe 10, die ganz im Kartengebiet liegen --
# nur dort nimmt der Server die eigene Karte; am Rand und in der Uebersicht kaeme sonst leeres Ausland.
import hashlib, json, math, os, shutil, sys
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from shapely.prepared import prep
quelle, poly, ziel = sys.argv[1:4]
v = json.load(open(os.path.join(quelle, 'verzeichnis.json'))); os.makedirs(ziel, exist_ok=True)
v['teile'] = sorted(v['teile']); summen = []; n = 0
for t in v['teile']:
    p = os.path.join(quelle, t); d = open(p, 'rb').read(); summen.append(hashlib.sha256(d).hexdigest()); n += len(d); shutil.move(p, os.path.join(ziel, os.path.basename(t)))
assert n == v['groesse'], 'Teile unvollstaendig'
v['teile'] = [os.path.basename(t) for t in v['teile']]; v['summen'] = summen
ringe, r = [], None
for z in open(poly).read().splitlines()[1:]:
    w = z.split()
    if r is None:
        if z.strip() and z.strip() != 'END': r = []
    elif z.strip() == 'END': ringe.append(Polygon(r).buffer(0)); r = None
    elif len(w) == 2: r.append((float(w[0]), float(w[1])))
g = unary_union(ringe); gp = prep(g); N = 1024; w0, s0, o0, n0 = g.bounds
lon = lambda x: x / N * 360 - 180
lat = lambda y: math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * y / N))))
tx = lambda l: int((l + 180) / 360 * N)
ty = lambda b: int((1 - math.log(math.tan(math.radians(b)) + 1 / math.cos(math.radians(b))) / math.pi) / 2 * N)
v['voll'] = ['%d/%d' % (x, y) for x in range(tx(w0), tx(o0) + 1) for y in range(ty(n0), ty(s0) + 1) if gp.contains(box(lon(x), lat(y + 1), lon(x + 1), lat(y)))]
assert 300 < len(v['voll']) < 3000, len(v['voll'])
json.dump(v, open(os.path.join(ziel, 'verzeichnis.json'), 'w'), ensure_ascii=False)
print(v['stand'], len(summen), 'Teile', n, 'Bytes', len(v['voll']), 'volle Kacheln')
