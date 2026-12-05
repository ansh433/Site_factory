#!/usr/bin/env python3
"""Export theme/demo recipes (defaults + overrides) to web/src/content/<slug>.json for the Next.js app.
Usage: python3 tools/export_next_content.py themes/dawn-ridge-01 demos/saas-premium ..."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
IMAGE_MAP = {'hero': 'hero-hills', 'clouds': 'cloud-border', 'plate1': 'plate-1', 'plate2': 'plate-2', 'plate3': 'plate-3', 'case': 'case-site'}
for a in sys.argv[1:]:
    d = ROOT / a
    r = json.loads(re.search(r'```json\s*(.*?)```', (d / 'recipe.md').read_text(), re.S).group(1))
    secs = []
    for it in r['sections']:
        sd = next(ROOT.glob(f"sections/*/{it['id']}"))
        c = json.loads((sd / 'content.json').read_text()); c.update(it.get('content', {})); c.update(r.get('global', {}))
        secs.append({'id': it['id'], 'content': c})
    src = r.get('images_from')
    imgs = {k: f'/img/{src}/{v}.webp' for k, v in IMAGE_MAP.items()} if src else {}
    out = {'slug': d.name, 'title': r['title'], 'description': r.get('description', r['title']), 'tokens': r['tokens'], 'images': imgs, 'sections': secs}
    (ROOT / 'web/src/content' / f'{d.name}.json').write_text(json.dumps(out, indent=2, ensure_ascii=False))
    print('exported', d.name)
