# Umriss (.poly von Geofabrik) um einen Rand in km erweitern: umriss.py ein.poly aus.poly km  -> gibt BOX=w,s,o,n aus
import sys, math
from shapely.geometry import Polygon
from shapely.affinity import scale
from shapely.ops import unary_union
ein, aus, km = sys.argv[1], sys.argv[2], float(sys.argv[3])
ringe, r = [], None
for z in open(ein).read().splitlines()[1:]:
    t = z.split()
    if r is None:
        if z.strip() and z.strip() != 'END': r = (z.startswith('!'), [])
    elif z.strip() == 'END': ringe.append(r); r = None
    elif len(t) == 2: r[1].append((float(t[0]), float(t[1])))
land = unary_union([Polygon(p).buffer(0) for loch, p in ringe if not loch])
f = math.cos(math.radians((land.bounds[1] + land.bounds[3]) / 2))      # Laengengrade auf gleiche km bringen
g = scale(scale(land, f, 1, origin=(0, 0)).buffer(km / 111.32).simplify(0.01), 1 / f, 1, origin=(0, 0))
teile = list(g.geoms) if g.geom_type == 'MultiPolygon' else [g]
with open(aus, 'w') as d:
    d.write('umriss\n')
    for i, p in enumerate(teile, 1):
        d.write('%d\n' % i + ''.join('   %.6f   %.6f\n' % c[:2] for c in p.exterior.coords) + 'END\n')
    d.write('END\n')
print('BOX=' + ','.join('%.4f' % v for v in g.bounds))
