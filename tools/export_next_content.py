#!/usr/bin/env python3
"""Export theme/demo recipes (defaults + overrides) to web/src/content/<slug>.json for the Next.js app.
Usage: python3 tools/export_next_content.py themes/dawn-ridge-01 demos/saas-premium ..."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
IMAGE_MAP = {'azure-horizon-01': {'hero': 'hero-hills', 'clouds': 'cloud-border', 'plate1': 'plate-1', 'plate2': 'plate-2', 'plate3': 'plate-3', 'case': 'case-site'}, 'architectural-surfaces-ceragres': {'hero': 'hero-cotto-bathroom', 'project1': 'project-residence-terracotta', 'project2': 'project-aquatic-complex', 'project3': 'project-transport-centre', 'project4': 'project-royalmount-mall', 'category1': 'category-carreaux-tile', 'category2': 'category-comptoirs-countertops', 'category3': 'category-plomberie-fixtures', 'category4': 'category-installation-tools', 'category5': 'category-facade-cladding', 'category6': 'category-piscine-pools'}}
def readable_on(color):
    """Black or white, whichever is easier to read on `color` (WCAG contrast)."""
    channels = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4 for c in channels]
    luminance = .2126 * linear[0] + .7152 * linear[1] + .0722 * linear[2]
    return '#FFFFFF' if 1.05 / (luminance + .05) >= (luminance + .05) / .05 else '#111111'
for a in sys.argv[1:]:
    d = ROOT / a
    r = json.loads(re.search(r'```json\s*(.*?)```', (d / 'recipe.md').read_text(), re.S).group(1))
    secs = []
    for it in r['sections']:
        sd = next(ROOT.glob(f"sections/*/{it['id']}"))
        c = json.loads((sd / 'content.json').read_text()); c.update(it.get('content', {})); c.update(r.get('global', {}))
        secs.append({'id': it['id'], **({'ref': str(it['ref'])} if it.get('ref') else {}), 'content': c})
    src = r.get('images_from')
    imgs = {k: f'/img/{src}/{v}.webp' for k, v in IMAGE_MAP.get(src, {}).items()} if src else {}
    out = {'slug': d.name, 'title': r['title'], 'description': r.get('description', r['title']), 'tokens': r['tokens'], 'images': imgs, 'sections': secs}
    if r.get('brand'):  # the business's own colour replaces the accent
        if not re.fullmatch(r'#[0-9a-fA-F]{6}', r['brand']): sys.exit(f"{a}: brand must look like #1A2B3C")
        out['brand'] = {'accent': r['brand'], 'onAccent': readable_on(r['brand'])}
    (ROOT / 'web/src/content' / f'{d.name}.json').write_text(json.dumps(out, indent=2, ensure_ascii=False))
    print('exported', d.name)
