#!/usr/bin/env python3
"""Compose a page from primitives + a token set + content.

Usage:
  python3 tools/compose.py themes/<theme>          # builds <dir>/index.html from <dir>/recipe.md
  python3 tools/compose.py demos/<vertical>-<tone>
  python3 tools/compose.py --previews              # builds sections/*/*/index.html (one per primitive)

recipe.md must contain one ```json block:
  {"title": "...", "tokens": "dawn-ridge", "images_from": "<site name>" | null,
   "images": {"hero": "hero-hills.png", ...},          # optional override of IMAGE_MAP
   "sections": [{"id": "<primitive id>", "content": {...overrides...}}, ...]}
"""
import json, re, sys, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEC = ROOT / 'sections'
IMAGE_MAP = {'hero': 'hero-hills.png', 'clouds': 'cloud-border.png', 'plate1': 'plate-1.png',
             'plate2': 'plate-2.png', 'plate3': 'plate-3.png', 'case': 'case-site.jpg'}

S = 'fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"'
PARTIALS = {
  'ur': f'<svg class="ur" width="14" height="14" viewBox="0 0 14 14" {S} stroke-width="1.6"><path d="M4 10 10 4M5 4h5v5"/></svg>',
  'r': f'<svg class="r" width="14" height="14" viewBox="0 0 14 14" {S} stroke-width="1.6"><path d="M2 7h10M8 3l4 4-4 4"/></svg>',
  'd': f'<svg class="d" width="14" height="14" viewBox="0 0 14 14" {S} stroke-width="1.6"><path d="M7 2v10M3 8l4 4 4-4"/></svg>',
  'chev': f'<svg width="14" height="14" viewBox="0 0 14 14" {S} stroke-width="1.6"><path d="M3 5l4 4 4-4"/></svg>',
  'check': f'<svg width="11" height="11" viewBox="0 0 12 12" {S} stroke-width="2"><path d="M2.5 6.5l2.5 2.5 4.5-5"/></svg>',
  'mark': f'<svg class="mark" width="26" height="26" viewBox="0 0 26 26" {S} stroke-width="1.6"><circle cx="13" cy="13" r="11.5"/><path d="M4 16c3-2.5 6-3.5 9-1.5s6 1 9-1.5"/><circle cx="13" cy="10" r="3"/></svg>',
  'i_layers': f'<svg viewBox="0 0 32 32" {S}><path d="M16 4 4 10l12 6 12-6-12-6Z"/><path d="m4 16 12 6 12-6M4 22l12 6 12-6"/></svg>',
  'i_flow': f'<svg viewBox="0 0 32 32" {S}><circle cx="7" cy="8" r="3"/><circle cx="25" cy="16" r="3"/><circle cx="7" cy="24" r="3"/><path d="M10 8h5a4 4 0 0 1 4 4v1M10 24h5a4 4 0 0 0 4-4v-1M19 16h3"/></svg>',
  'i_spark': f'<svg viewBox="0 0 32 32" {S}><path d="M16 3v6M16 23v6M3 16h6M23 16h6M7 7l4 4M21 21l4 4M25 7l-4 4M11 21l-4 4"/><circle cx="16" cy="16" r="3"/></svg>',
  'i_coins': f'<svg class="ic" viewBox="0 0 32 32" {S}><ellipse cx="13" cy="9" rx="8" ry="3.5"/><path d="M5 9v6c0 2 3.6 3.5 8 3.5s8-1.5 8-3.5V9"/><path d="M11 21.5c.6 1.7 3.9 3 8 3 4.4 0 8-1.5 8-3.5v-6c0-1.6-2.3-2.9-5.5-3.3"/></svg>',
  'i_grid': f'<svg class="ic" viewBox="0 0 32 32" {S}><rect x="4" y="4" width="10" height="10" rx="2"/><rect x="18" y="4" width="10" height="10" rx="2"/><rect x="4" y="18" width="10" height="10" rx="2"/><rect x="18" y="18" width="10" height="10" rx="2"/></svg>',
  'i_users': f'<svg class="ic" viewBox="0 0 32 32" {S}><circle cx="12" cy="11" r="4.5"/><path d="M3.5 26c1-4.5 4.4-7 8.5-7s7.5 2.5 8.5 7"/><circle cx="23" cy="12" r="3.5"/><path d="M22 19c3.4 0 5.8 2 6.5 5.5"/></svg>',
  'i_shield': f'<svg class="ic" viewBox="0 0 32 32" {S}><path d="M16 3 5 7v8c0 7 4.7 11.8 11 14 6.3-2.2 11-7 11-14V7L16 3Z"/><path d="m11 16 3.5 3.5L21 13"/></svg>',
}

def render(tpl, ctx):
    def sec(m):
        key, inner = m.group(1), m.group(2)
        v = ctx.get(key)
        if isinstance(v, list):
            return ''.join(render(inner, {**ctx, **(i if isinstance(i, dict) else {'t': i})}) for i in v)
        return render(inner, ctx) if v else ''
    prev = None
    while prev != tpl:
        prev, tpl = tpl, re.sub(r'{{#(\w+)}}(.*?){{/\1}}', sec, tpl, flags=re.S)
    tpl = re.sub(r'{{>\$(\w+)}}', lambda m: PARTIALS.get(str(ctx.get(m.group(1))), ''), tpl)
    tpl = re.sub(r'{{>(\w+)}}', lambda m: PARTIALS[m.group(1)], tpl)
    return re.sub(r'{{(\w+)}}', lambda m: str(ctx.get(m.group(1), '')), tpl)

def find(pid):
    hits = list(SEC.glob(f'*/{pid}/section.html'))
    if not hits: sys.exit(f'primitive not found: {pid}')
    return hits[0].parent

def split(html):
    styles = ''.join(re.findall(r'<style>(.*?)</style>', html, re.S))
    scripts = ''.join(re.findall(r'<script>(.*?)</script>', html, re.S))
    body = re.sub(r'<(style|script)>.*?</\1>', '', html, flags=re.S).strip()
    return styles, body, scripts

def page(recipe, img_base, out_dir=None, rel_prefix=''):
    css = [(ROOT / 'tokens' / f"{recipe['tokens']}.css").read_text(), (SEC / '_base/base.css').read_text()]
    js = [(SEC / '_base/base.js').read_text()]
    bodies = []
    for item in recipe['sections']:
        d = find(item['id'])
        content = json.loads((d / 'content.json').read_text()) if (d / 'content.json').exists() else {}
        content.update(item.get('content', {}))
        content.update(recipe.get('global', {}))
        st, bd, sc = split((d / 'section.html').read_text())
        css.append(st); bodies.append(render(bd, content)); js.append(sc)
    # images → :root vars
    vars_ = []
    if img_base:
        imap = {**IMAGE_MAP, **recipe.get('images', {})}
        for k, fn in imap.items():
            src = img_base / fn
            if not src.exists(): continue
            if out_dir:
                (out_dir / 'assets').mkdir(parents=True, exist_ok=True)
                dst = out_dir / 'assets' / (Path(fn).stem + '.webp')
                if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime:
                    from PIL import Image
                    im = Image.open(src)
                    w = 2000 if k == 'hero' or k == 'clouds' else 1000
                    if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
                    im.save(dst, 'WEBP', quality=80, method=6)
                url = f'assets/{dst.name}'
            else:
                url = rel_prefix + str(src.relative_to(ROOT))
            vars_.append(f"--img-{k}:url('{url}')")
    if vars_: css.insert(1, ':root{' + ';'.join(vars_) + '}')
    title = recipe.get('title', 'Site')
    return (f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{title}</title><meta name="description" content="{recipe.get("description", title)}">'
            f'<style>{"".join(css)}</style></head><body>\n' + '\n'.join(bodies) +
            f'\n<script>{"".join(js)}</script></body></html>\n')

def load_recipe(d):
    md = (d / 'recipe.md').read_text()
    m = re.search(r'```json\s*(.*?)```', md, re.S)
    return json.loads(m.group(1))

def build(d):
    d = (ROOT / d).resolve() if not Path(d).is_absolute() else Path(d)
    r = load_recipe(d)
    img = ROOT / 'sites' / r['images_from'] / 'assets' if r.get('images_from') else None
    (d / 'index.html').write_text(page(r, img, out_dir=d))
    print('built', d.relative_to(ROOT) / 'index.html')

def previews():
    for f in sorted(SEC.glob('*/*/section.html')):
        d = f.parent
        meta = (d / 'meta.md').read_text() if (d / 'meta.md').exists() else ''
        m = re.search(r'source:\s*(\S+)', meta)
        img = ROOT / 'sites' / m.group(1) / 'assets' if m else None
        tok = re.search(r'preview tokens:\s*(\S+)', meta)
        r = {'title': d.name, 'tokens': tok.group(1) if tok else 'dawn-ridge', 'sections': [{'id': d.name}]}
        (d / 'index.html').write_text(page(r, img, rel_prefix='../../../'))
        print('preview', d.relative_to(ROOT))

if __name__ == '__main__':
    if sys.argv[1:] == ['--previews']: previews()
    else:
        for a in sys.argv[1:]: build(a)
