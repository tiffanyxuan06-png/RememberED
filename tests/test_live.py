"""The real page and the real server together: python tests/test_live.py
Starts tools/dev.mjs twice, once without a key and once with a stand-in for Google (tests/fake-google.mjs). No key is used and nothing is sent to Google.
Needs the internet once, for the PDF reader (cdn.jsdelivr.net)."""
import os, pathlib, re, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[1]; failed = []
def check(name, ok, got=''):
    print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else f' {got!r}'))
    if not ok: failed.append(name)

def server(key):
    cmd = ['node'] + (['--import', './tests/fake-google.mjs'] if key else []) + ['tools/dev.mjs']
    p = subprocess.Popen(cmd, cwd=ROOT, env={**os.environ, 'PORT': '0', 'GEMINI_API_KEY': key}, stdout=subprocess.PIPE, text=True)   # a set value, also an empty one, wins over .env
    return p, re.search(r'http://localhost:\d+', p.stdout.readline()).group(0)

def upload(pg, pdf):
    pg.fill('#user', 'Tester'); pg.click('#begin'); pg.click('#skip'); pg.evaluate("go('upload')"); pg.check('#ok18')
    with pg.expect_response('**/api/notes', timeout=40000) as r: pg.set_input_files('#file', str(pdf))
    return r.value

with sync_playwright() as p, tempfile.TemporaryDirectory() as tmp:
    b = p.chromium.launch(); none, URL0 = server(''); fake, URL1 = server('not-a-real-key')
    try:
        pdf = pathlib.Path(tmp) / 'Biology.pdf'; pg = b.new_page()
        pg.set_content('<h1>Osmosis</h1><p>Osmosis is water moving across a membrane</p><div style="break-before:page"><h1>Chloroplast</h1><p>Chloroplast is the green part that catches light</p></div>'); pg.pdf(path=str(pdf)); pg.close()
        def page(url):
            pg = b.new_page(viewport={'width': 1280, 'height': 800}, reduced_motion='reduce'); pg.set_default_timeout(15000); pg.bad = []; pg.api = []; pg.errors = []
            pg.on('response', lambda r: pg.bad.append(r.url) if r.status >= 400 and '/api/' not in r.url and 'favicon' not in r.url else None)
            pg.on('request', lambda r: pg.api.append(r.url) if '/api/' in r.url else None); pg.on('pageerror', lambda e: pg.errors.append(str(e))); pg.goto(url); return pg

        # with an answer from "Google": upload, topics, Ask Bob
        pg = page(URL1); r = upload(pg, pdf); check('upload: the page reaches /api/notes and gets topics', r.status == 200 and len(r.json()['topics']) == 2, r.status)
        pg.wait_for_function("()=>S.step==='notes'"); t = pg.inner_text('#app'); check('upload: both topics are on the page', 'Topic 1' in t and 'Topic 2' in t, t)
        pg.click('[data-t="1"]') if pg.locator('[data-t="1"]').count() else None; pg.evaluate("nav('notes',{nt:1})"); pg.click('#askb'); pg.fill('#t', 'Where is the sugar made?')
        with pg.expect_response('**/api/notes-ask') as r: pg.click('#askgo')
        pg.wait_for_function('()=>!N.wait'); t = pg.inner_text('#app'); check('Ask Bob: the page reaches /api/notes-ask and shows the answer with its page', r.value.status == 200 and 'place where sugar is made' in t and 'Page 2 of your notes' in t, (r.value.status, t))
        pg.reload(); check('the notes are still there after a refresh', pg.evaluate("S.notes.length===1&&S.notes[0].topics.length===2&&S.name==='Tester'")); check('no page errors with the server', not pg.errors, pg.errors); pg.close()

        # no key: a clear message, and the demo still works and sends nothing
        pg = page(URL0); r = upload(pg, pdf); pg.wait_for_selector('#opendemo'); check('no key: says so, with a way on', r.status == 503 and 'not switched on' in pg.inner_text('#app'), r.status)
        pg.click('#opendemo'); pg.api.clear(); pg.evaluate("nav('notes',{nid:'sample-bio',nt:0})"); pg.click('#askb'); pg.click('#askgo'); pg.wait_for_function('()=>!N.wait'); check('demo: Ask Bob answers and sends nothing', pg.api == [] and 'your notes' in pg.inner_text('#app'), pg.api)

        # every page, every picture, every sound
        for st in ['home', 'map', 'mynotes', 'house', 'card', 'stuck', 'dates', 'upload', 'notes', 'nrecall', 'nteach', 'nask', 'ncard', 'pre', 'guess', 'case', 'teach', 'pcase', 'pteach']: pg.evaluate('s=>nav(s,{nt:0})', st); pg.wait_for_timeout(60)
        pg.wait_for_load_state('networkidle'); check('every page: no picture or file is missing', not pg.bad, pg.bad); check('no page errors on any page', not pg.errors, pg.errors)
        html = (ROOT / 'index.html').read_text(encoding='utf8'); files = [f for f in (ROOT / 'art').rglob('*') if f.is_file()]
        named = set(re.findall(r'art/[\w./-]+\.(?:webp|svg|png|jpg|mp3|woff2)', html)); check('every file named in the page exists', all((ROOT / n).is_file() for n in named), [n for n in named if not (ROOT / n).is_file()])
        wrong = [f.name for f in files if (lambda r: not r.ok or r.headers['content-type'] != {'.mp3': 'audio/mpeg', '.mp4': 'video/mp4'}.get(f.suffix, r.headers['content-type']))(pg.request.get(f"{URL0}/{f.relative_to(ROOT).as_posix()}"))]
        check(f'the server gives all {len(files)} pictures and sounds', not wrong, wrong); pg.close()
    finally: none.terminate(); fake.terminate(); b.close()
print(f'\n{len(failed)} failed' if failed else '\nAll checks passed'); sys.exit(bool(failed))
