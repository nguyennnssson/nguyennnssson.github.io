"""Redraw everything and pack it for the page: python3 build.py          (all drawings, a few minutes)
                                             python3 build.py store    (one script)
                                             python3 build.py --pack   (only pack what is in art/)
Every script puts its drawings in art/ as pen strokes; this file joins them into ../assets/js/drawings.js."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = 'store things more scenes intern table work quiet'.split()
ON_THE_PAGE = 'store gym wires table road rider shelfa shelfb shelfc shelfd medal bars cert github linkedin gmail bee watch drawers bench machine'.split()
if '--pack' not in sys.argv:
    for s in sys.argv[1:] or SCRIPTS: subprocess.run([sys.executable, s + '.py'], cwd=HERE, check=True)
art = {n: json.load(open(f'{HERE}/art/{n}.json')) for n in ON_THE_PAGE}
with open(f'{HERE}/../assets/js/drawings.js', 'w') as f: f.write('// Made by drawings/build.py. Do not edit by hand.\nexport const ART = ' + json.dumps(art, separators=(',', ':')) + ';\n')
print(sum(len(json.dumps(a)) for a in art.values()) // 1024, 'KB of drawings')
