"""End-to-end check of index.html.
  python tests/test_flow.py              local file, CDN blocked (uses the imitated merge)
  python tests/test_flow.py --url URL    public site, real pandas must load
  add --browser firefox or --browser webkit for another browser (first: python -m playwright install firefox webkit)
"""
import argparse, json, pathlib, re, sys, time
import pandas as pd
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser(); ap.add_argument('--url'); ap.add_argument('--browser', default='chromium', choices=['chromium', 'firefox', 'webkit']); args = ap.parse_args()
URL = args.url or (pathlib.Path(__file__).resolve().parent.parent / 'index.html').as_uri()
TEXT = 'The default inner merge drops students with no submission, so keep all students with a left join on student_id.'
failed = []

def check(name, ok):
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok: failed.append(name)

def norm(rows):
    fix = lambda v: int(v) if isinstance(v, float) else v
    return sorted(json.dumps({k: fix(v) for k, v in r.items()}, sort_keys=True) for r in rows)

def run_rule(pg, key, how):
    pg.fill('#t', TEXT); pg.select_option('#key', key); pg.select_option('#how', how)
    pg.click('#run'); pg.wait_for_selector('#out pre', timeout=60000)

with sync_playwright() as p:
    browser = getattr(p, args.browser).launch()
    def new_page():
        pg = browser.new_page(viewport={'width': 844, 'height': 390}); errors = []
        pg.set_default_timeout(10000)
        pg.on('pageerror', lambda e: errors.append(str(e)))
        if not args.url: pg.route(re.compile('^https://'), lambda r: r.abort())
        pg.goto(URL)
        return pg, errors
    def begin(pg):   # a nickname, the story, then the demo's two mysteries
        pg.fill('#user', 'Tester'); pg.click('#begin'); pg.click('#skip')
        pg.wait_for_function("()=>S.step==='map'&&!document.querySelector('.trip')")

    pg, errors = new_page()
    pg.click('#begin'); check('a nickname is needed', pg.evaluate('S.step') == 'home' and 'Type a nickname' in pg.inner_text('#usay'))
    begin(pg); check('a new account is empty', pg.evaluate("!S.demo&&(S.notes||[]).length===0") and 'Empty for now' in pg.inner_text('#mynotes'))
    pg.evaluate("go('home')"); pg.click('#switch'); pg.click('#demo'); pg.click('#skip'); pg.wait_for_function("()=>S.step==='map'&&!document.querySelector('.trip')")
    check('the demo has three sets of notes', pg.evaluate("S.demo&&S.notes.length") == 3); pg.click('#mynotes')
    while not pg.locator('#start').count(): pg.click('#sr')
    pg.click('#start')
    check('prerequisite blocks until answered', pg.is_disabled('#next'))
    pg.click('#q0 button >> nth=0'); pg.click('#next'); pg.click('#q1 button >> nth=1'); pg.click('#next')
    pg.click('#next'); check('empty guess blocked', pg.locator('#g').count() == 1)
    pg.fill('#g', 'maybe the name is different'); pg.click('#next')
    check('clue required', pg.is_disabled('#next'))
    for i in range(3): pg.click(f'#qs button >> nth={i}')
    check('max 3 clues', pg.is_disabled('#qs button >> nth=3'))
    pg.click('#next'); pg.click('#o button >> nth=0')
    check('wrong diagnosis blocked', pg.is_disabled('#next'))
    pg.click('#clues'); check('look at the clues again goes back', pg.locator('#qs').count() == 1); pg.click('#next')
    pg.click('#o button >> nth=1'); pg.click('#next')
    check('rating required', pg.is_disabled('#next'))
    pg.click('#conf button >> nth=3'); pg.click('#next')

    bad = 0
    for L, R, k in [('students', 'submissions', 'student_id'), ('students', 'submissions', 'name'),
                    ('loans', 'books', 'book_id'), ('books', 'loans', 'book_id')]:
        sets = pg.evaluate('sets')
        for how in ['inner', 'left', 'right', 'outer']:
            js = pg.evaluate('([a,b,c,d])=>jsMerge(sets[a],sets[b],c,d)', [L, R, k, how])
            real = json.loads(pd.DataFrame(sets[L]).merge(pd.DataFrame(sets[R]), on=k, how=how).to_json(orient='records'))
            bad += norm(js) != norm(real)
    check('imitated merge matches local pandas', bad == 0)

    pg.fill('#t', 'short'); pg.select_option('#key', 'student_id'); pg.select_option('#how', 'left'); pg.click('#run')
    check('short explanation blocked', 'at least one full sentence' in pg.inner_text('#out'))
    for key, how in [('student_id', 'inner'), ('name', 'left'), ('student_id', 'outer'), ('student_id', 'right')]:
        run_rule(pg, key, how); check(f'wrong rule fails: {key} {how}', pg.locator('#next').count() == 0)
    run_rule(pg, 'student_id', 'left'); check('left + student_id passes', pg.locator('#next').count() == 1)
    check('Bob\'s mistake must be found', pg.is_disabled('#next')); pg.click('#cat button >> nth=2')
    check('real pandas loaded' if args.url else 'imitation is labelled', ('real pandas' if args.url else 'imitation') in pg.inner_text('#out'))
    pg.click('#next')

    pg.select_option('#key', 'book_id'); pg.select_option('#how', 'left'); pg.click('#run')
    pg.click('#again'); check('retry swaps tables', 'books.merge(loans' in pg.inner_text('#app'))
    pg.select_option('#key', 'book_id'); pg.select_option('#how', 'left'); pg.click('#run'); pg.click('#next')
    check('the new situation fixes the roof', 'You fixed my roof' in pg.inner_text('#app')); pg.click('#tocard'); pg.click('[data-p]:has-text("Data Wrangling")')
    pg.click('#go'); check('review due after simulate', pg.inner_text('#go') == 'Review now')
    pg.reload(); pg.click('[data-p]:has-text("Data Wrangling")'); check('progress survives refresh', pg.inner_text('#go') == 'Review now')
    pg.click('#go'); pg.select_option('#key', 'book_id'); pg.select_option('#how', 'left')
    pg.fill('#why', 'books is the first table so keep left'); pg.click('#run'); pg.click('#next', timeout=60000)
    check('house repaired', 'You fixed my roof' in pg.inner_text('#app'))
    pg.click('#exit'); pg.click('#stuckbtn'); pg.click('#tab-stuck'); check('mix-ups come from own tries', pg.locator('.mx').count() > 0 and 'One mark for each answer that went wrong' in pg.inner_text('#app'))
    check('no horizontal overflow', pg.evaluate('document.documentElement.scrollWidth') <= 844)
    pg.set_viewport_size({'width': 390, 'height': 844}); check('upright phone asks to turn', pg.is_visible('#turn') and not pg.is_visible('#fit'))
    pg.set_viewport_size({'width': 568, 'height': 320}); pg.wait_for_timeout(300); check('small phone sideways fits', pg.is_visible('.jb') and pg.evaluate('document.documentElement.scrollWidth<=innerWidth&&document.documentElement.scrollHeight<=innerHeight'))
    check('no page errors', not errors); pg.close()

    for days, done, expected in [(4, False, 1), (1, False, 0), (4, True, 0)]:
        pg, errors = new_page()
        state = {'step': 'mynotes', 'pre': {'0': 0, '1': 1}, 'explain': True, 'apply': True, 'remember': done,
                 'doneAt': int(time.time() * 1000) - days * 864e5}
        pg.evaluate("s=>localStorage.setItem('remembered-v1',JSON.stringify(s))", state); pg.reload()
        check(f'review button: {days} days, remembered={done}', pg.locator('#review').count() == expected and not errors)
        pg.close()
    # damaged saved data must not leave the page stuck on "Loading..."
    for bad_state in [{'step': 'pre', 'pre': None}, {'step': 'card', 'tries': None}, {'step': 'map', 'notes': [{}]}, {'step': 'pcase', 'pl': {}}]:
        pg, errors = new_page()
        pg.evaluate("s=>localStorage.setItem('remembered-v1',JSON.stringify(s))", bad_state); pg.reload()
        check(f'damaged save still opens: {json.dumps(bad_state)}', 'Loading' not in pg.inner_text('#app') and not errors); pg.close()

    # Plants on a computer screen, from start to review
    pg, errors = new_page(); pg.set_viewport_size({'width': 1280, 'height': 800})
    def answer(*values):
        for i, v in enumerate(values): pg.click(f'[data-f="{i}"][data-v={v}]')
    pg.evaluate('play(true)'); pg.click('#q0 button >> nth=0'); pg.click('#next'); pg.click('#q1 button >> nth=2'); pg.click('#next')
    pg.fill('#g', 'the heater dried them'); pg.click('#next'); pg.click('#qs button >> nth=2'); pg.click('#next')
    pg.click('#o button >> nth=1'); pg.click('#next'); pg.click('#conf button >> nth=3'); pg.click('#next')
    pg.fill('#t', 'The dim lamp keeps sugar low. The heat makes them use sugar faster than they make it, so they lose weight.'); pg.click('#run')
    pg.click('[data-f=a][data-v=same]'); pg.click('[data-f=b][data-v=more]')
    look = pg.evaluate("(()=>{const c=getComputedStyle(document.querySelector('[data-f=b][data-v=more]'));return [c.color,c.backgroundColor]})()")
    check('chosen button is readable under the mouse', look == ['rgb(255, 246, 220)', 'rgb(47, 90, 95)'])
    pg.click('#run'); pg.click('#cat button >> nth=2'); pg.click('#next')
    answer('more', 'more', 'gain'); pg.click('#run'); pg.click('#next')
    pg.click('#tocard'); pg.click('[data-p]:has-text("Plants")'); pg.click('#go'); pg.click('#go'); answer('same', 'more', 'lose'); pg.fill('#why', 'no light at night, only using'); pg.click('#run'); pg.click('#next')
    check('plants: explained, applied and remembered', pg.evaluate('P().explain&&P().apply&&P().remember'))

    # own notes, with the sample file (no AI needed)
    pg.evaluate('openSample()'); pg.evaluate("nav('norder',{nt:S.notes[0].topics.findIndex(t=>t.steps)})")
    pg.click('#hint')
    while pg.locator('#app [data-s]').count(): pg.click('#app [data-s] >> nth=0')
    pg.click('#chk')
    check('used hints are saved in the log', pg.evaluate('S.log.at(-1).val.hints') == 1)
    check('no page errors on plants and notes', not errors); pg.close()

    # how Bob listens: 2 of 3 ideas are needed
    pg, errors = new_page()
    for case, text, want in [
        ('points', 'how was not set so it used inner.\nThat dropped Mei.\nI would set how to left and match on student_id', True),
        ('points', 'Mei didnt hand in anything so she is not in the submissions table. The normal merge only keep people who is in both table. We need to keep everyone in the class list.', True),
        ('points', 'inner join delete the rows that dont match. i will use left to keep the whole class and match by student id', True),
        ('points', 'Use left because her id has a typo.', False),  # the rule is not a reason
        ('ppoints', 'The light is weak.\nIt was warm in there.\nSo they used up their sugar quickly.', True),
        ('ppoints', 'They got lighter because the heater dried them out.', False),  # "use" in because
        ('ppoints', 'Photosynthesis and respiration both changed, so they are lighter.', False),  # "hot" in photosynthesis
        ('ppoints', 'They are slower and lighter now.', False),  # "low" in slower, "light" in lighter
        ('ppoints', 'The lights are dimmer. The overheated plants burned sugar.', True),
        ('ppoints', 'Lower lighting, and hotter plants are using more sugar.', True),
        ('ppoints', 'The lamps are weaker and the warmth speeds up respiration.', True)]:
        got = pg.evaluate(f't=>{case}(t).filter(x=>x.ok).length>=2', text)
        check(f'Bob {"accepts" if want else "asks for more"}: {text[:45]!r}', got == want)

    # Plants, with Bob's real button: the heat idea is needed, plus one more
    def teach_plants(text):
        pg.evaluate("t=>{S.pl={...S.pl,pre:{0:0,1:2},guess:'g',clues:[0],diag:1,conf:3,locked:true,a:'same',b:'more',explain:false,text:t};nav('pteach')}", text)
        pg.click('#run'); pg.click('#run'); return pg.evaluate('P().explain')
    for text, want in [
        ('There is not much light so little food is made. In the warm shed respiration is faster so the sugar finish quickly', True),
        ('Becuase of the heat thier resperation increase and they burn up the suger they stored. The ligth is too low to make more.', True),
        ('the heater make respiration go up. The sugar they make is not enough to cover it so they became smaller', True),
        ('The heater makes respiration go up so they became smaller.', False),  # smaller is not lighter
        ('The warm plants burn through their sugar quickly. There is not a lot of light to make more.', True),
        ("When it is warm the plants use up sugar, and they can't make enough to replace it.", True),
        ('When it is warm the plants use up sugar, and they can’t make enough to replace it.', True),  # the ’ that phones type
        ('When it is warm the plants use up sugar, and they cant make enough to replace it.', True),
        ('When it is warm the plants use up sugar, and they cannot make enough to replace it.', True),
        ('The heat make the plants use less sugar, so they are lighter.', False),
        ('It was too dark in the heated shed so the plants made less sugar and lost weight.', False),
        ('Warm weather is good for plants so they use more light and grow faster. They get lighter because they are tall.', False),
        ('The lamp was too hot and burned the leaves, so the plants lost weight', False),
        ('The heat burned the leaves and there was not much light.', False)]:
        check(f'Plants: Bob {"accepts" if want else "asks for more"}: {text[:45]!r}', teach_plants(text) == want)
    passed = teach_plants('The lamp is dim so they make little sugar, and they lose weight.')
    missing = pg.evaluate("[...document.querySelectorAll('#app .pt:not(.ok)')].map(e=>e.innerText.trim())")
    check('Plants: two ideas without heat: Bob asks for more and shows the heat idea is missing', not passed and missing == ['Warmth makes them use sugar faster'] and 'tell me more' in pg.inner_text('#app'))
    check('no page errors while teaching', not errors)
    pg.close()

    # the message a student sees for each reply of /api/notes. The replies are faked: Google is never called
    pg, errors = new_page(); said = []; pg.on('console', lambda m: said.append(m.text))
    pg.evaluate("()=>{const T=setTimeout;window.setTimeout=(f,ms)=>T(f,ms>=15000?0:ms);window.answer=(st,body)=>{window.asked=0;window.fetch=async()=>{asked++;return new Response(body,{status:st})}}}")
    for st, body, want in [(400, '{"error":"bad_request"}', 'ai'), (403, '{"error":"region"}', 'region'), (403, '{"error":"origin"}', 'ai'),
                           (413, '{"error":"too_big"}', 'size'), (413, 'Request Entity Too Large', 'size'), (429, '{"error":"busy"}', 'busy'),
                           (429, '<html>Too Many Requests', 'busy'), (503, '{"error":"busy"}', 'busy'), (503, 'Service Unavailable', 'busy'),
                           (502, '{"error":"ai"}', 'ai'), (503, '{"error":"setup"}', 'setup'), (504, '{"error":"slow"}', 'slow'), (504, 'Gateway Timeout', 'slow')]:
        got = pg.evaluate("async([s,b])=>{answer(s,b);const j={ctl:new AbortController()};try{await askAI([],j,'');return 'passed'}catch(e){return e.k}}", [st, body])
        check(f'reply {st} {body[:22]} shows the {want} message', got == want)
    pg.evaluate("()=>{answer(503,'{\"error\":\"setup\"}');S.ok18=true;nav('upload');return readNotes([new File(['x'],'secret-name.png',{type:'image/png'})],[{n:1,text:'secret words',draw:async()=>'data:image/jpeg;base64,'}])}")
    check('no key: says uploading is off, asks once', 'not switched on' in pg.inner_text('#app') and pg.evaluate('asked') == 1)
    check('no key: the demo is offered, no pointless retry', pg.locator('#opendemo').count() == 1 and pg.locator('#retry').count() == 0)
    pg.click('#opendemo'); check('the demo opens', pg.evaluate('S.demo&&S.notes.length') == 3); pg.evaluate('S.demo=false')
    pg.evaluate("()=>{nav('upload');return readNotes([new File(['x'],'secret-name.png',{type:'image/png'})],[{n:1,text:'secret words',draw:async()=>{throw new TypeError('secret words')}}])}")
    check('console shows no notes or file names', not any('secret' in t for t in said))
    check('no page errors on upload messages', not errors); pg.close()
    browser.close()

print(f'\n{len(failed)} failed' if failed else '\nAll checks passed')
sys.exit(1 if failed else 0)
