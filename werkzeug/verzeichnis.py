# verzeichnis.json fuer die App schreiben: verzeichnis.py ordner stand karte.pmtiles
import json, os, sys
ordner, stand, karte = sys.argv[1:4]
teile = [stand + '/' + f for f in sorted(os.listdir(os.path.join(ordner, stand)))]
json.dump({'format': 'pmtiles-v3', 'schema': 'openmaptiles', 'stand': stand, 'groesse': os.path.getsize(karte), 'teilGroesse': 95000000,
           'teile': teile, 'box': [float(v) for v in os.environ['BOX'].split(',')], 'maxzoom': 14,
           'quelle': '© OpenStreetMap-Mitwirkende (ODbL), Schema © OpenMapTiles, erzeugt mit Planetiler'},
          open(os.path.join(ordner, 'verzeichnis.json'), 'w'), ensure_ascii=False, indent=1)
print(open(os.path.join(ordner, 'verzeichnis.json')).read()[:400])
