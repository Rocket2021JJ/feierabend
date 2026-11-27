"""Bildserie: python3 seq.py URL out.png 'aktion|aktion|...'
aktion: js:<code> | wait:<ms> | down:<Key> | up:<Key> | shot:<label> | crop:x,y,w,h
Am Ende wird ein Kontaktbogen gebaut."""
import sys, json
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

url, out, acts = sys.argv[1], sys.argv[2], sys.argv[3].split('|')
w = int(sys.argv[4]) if len(sys.argv) > 4 else 1100
h = int(sys.argv[5]) if len(sys.argv) > 5 else 760
cols = int(sys.argv[6]) if len(sys.argv) > 6 else 3
shots, logs = [], []
crop = None
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    import os
    pg = b.new_page(viewport={'width': w, 'height': h}, locale=os.environ.get('LOC', 'en-US'))
    pg.on('console', lambda m: logs.append(f'[{m.type}] {m.text}') if 'GL Driver' not in m.text else None)
    pg.on('pageerror', lambda e: logs.append(f'[pageerror] {e}'))
    pg.goto(url); pg.wait_for_timeout(1200)
    for a in acts:
        k, _, v = a.partition(':')
        if k == 'js':
            try:
                r = pg.evaluate(v)
                if r is not None: logs.append(f'[eval] {json.dumps(r)[:400]}')
            except Exception as e: logs.append(f'[evalerr] {str(e)[:300]}')
        elif k == 'wait': pg.wait_for_timeout(int(v))
        elif k == 'until':
            try: pg.wait_for_function(v, timeout=30000)
            except Exception as e: logs.append(f'[until-timeout] {v[:80]}')
        elif k == 'down': pg.keyboard.down(v)
        elif k == 'up': pg.keyboard.up(v)
        elif k == 'press': pg.keyboard.press(v)
        elif k == 'click': pg.click(v)
        elif k == 'type':
            sel, txt = v.split('=', 1); pg.fill(sel, txt)
        elif k == 'crop': crop = tuple(int(x) for x in v.split(','))
        elif k == 'shot':
            path = f'/tmp/_s{len(shots)}.png'; pg.screenshot(path=path); shots.append((path, v))
    b.close()
if shots:
    ims = []
    for path, label in shots:
        im = Image.open(path)
        if crop: im = im.crop((crop[0], crop[1], crop[0] + crop[2], crop[1] + crop[3]))
        d = ImageDraw.Draw(im); d.rectangle((0, 0, 9 + 7 * len(label), 18), fill=(34, 48, 58)); d.text((5, 3), label, fill=(243, 241, 234))
        ims.append(im)
    cw, ch = ims[0].size; rows = (len(ims) + cols - 1) // cols
    c = min(cols, len(ims))
    sheet = Image.new('RGB', (cw * c, ch * rows), (233, 230, 218))
    for i, im in enumerate(ims): sheet.paste(im, ((i % cols) * cw, (i // cols) * ch))
    sheet.save(out)
print('\n'.join(logs[-30:]))
