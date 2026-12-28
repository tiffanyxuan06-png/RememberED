"""The pages test_flow.py does not walk: every button, review dates, Recall, Teach Bob from notes, the map, Reset, the film.
  python tests/test_pages.py                  phone sideways (844 x 390), then computer (1280 x 800)
  python tests/test_pages.py --size 568x320   one size only
  python tests/test_pages.py --only cards     one group only: run, serious, rest, cards, ask_bob, symbols, skipped, results, map_moves, mind_map, film, all_topics, closed, demo_order, bug_hunt
  add --browser firefox or --browser webkit for another browser (first: python -m playwright install firefox webkit)
Runs the local file with the internet blocked. Only mind_map() loads the map library from cdn.jsdelivr.net.
"""
import argparse, datetime, pathlib, re, sys
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser(); ap.add_argument('--size'); ap.add_argument('--only', help='one group, for example cards'); ap.add_argument('--browser', default='chromium', choices=['chromium', 'firefox', 'webkit']); args = ap.parse_args()
URL = (pathlib.Path(__file__).resolve().parent.parent / 'index.html').as_uri()
TEXT = 'The default inner merge drops students with no submission, so keep all students with a left join on student_id.'
CASE = dict(pre={'0': 0, '1': 1}, guess='g', clues=[0, 1], diag=1, conf=3, text=TEXT, log=[{'what': 'guess', 'val': 'g'}])
PLANTS = dict(pre={'0': 0, '1': 2}, guess='g', locked=True, clues=[2], diag=None, conf=3, a='', b='', explain=False, apply=False, remember=False, tries=dict(teach=0, apply=0, remember=0),
              text='The dim lamp keeps sugar low. The heat makes them use sugar faster than they make it.')
# is the middle of this element really on screen, not scrolled away inside the board or the paper?
ON_SCREEN = """s=>{const e=[...document.querySelectorAll(s)].at(-1);if(!e)return false;const r=e.getBoundingClientRect(),x=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return !!x&&(e.contains(x)||x.contains(e)&&x.closest('.board,.in')===e.closest('.board,.in'))}"""
failed = []

def open_settings(pg, tab=1):
    """the gear on the map. 0 Sound and motion, 1 My progress, 2 About"""
    if pg.evaluate("S.step") != 'map': pg.evaluate("settings()")   # the gear is only on the map
    else:
        if not pg.is_visible('#navSet'): pg.click('#menu')   # on phones it is a line in the menu
        pg.click('#navSet')
    if tab: pg.click(f'#st{tab}')

def journal(pg, name):
    """the page of one case or set of notes in My journal"""
    pg.evaluate("$('navCard').onclick()"); pg.click(f'[data-p]:has-text("{name}")'); return pg.inner_text('.jb')

def basics(pg, a=0, b=1): pg.click(f'#q0 button >> nth={a}'); pg.click('#next'); pg.click(f'#q1 button >> nth={b}')

def run(browser, size):
    def check(name, ok):
        print(('PASS ' if ok else 'FAIL ') + f'[{size[0]}] ' + name)
        if not ok: failed.append(name)
    pg = browser.new_page(viewport={'width': size[0], 'height': size[1]}, reduced_motion='reduce'); pg.set_default_timeout(10000)
    errors = []; pg.on('pageerror', lambda e: errors.append(str(e)))
    pg.route(re.compile('^https://'), lambda r: r.abort()); pg.goto(URL)
    ev = pg.evaluate
    def start(**s): ev("s=>{S=repair(Object.assign(fresh(),s));N={};mapAt=0;save();render()}", s)
    def sample(step, nt=0): start(step='map'); ev('openSample()'); ev('([s,nt])=>nav(s,{nt})', [step, nt])
    def seen(name, sel): check('on screen: ' + name, ev(ON_SCREEN, sel))
    def rule(key, how):
        pg.click(f'[data-f=key][data-v={key}]'); pg.click(f'[data-f=how][data-v={how}]'); pg.click('#run'); pg.wait_for_selector('#out pre')

    # every page: each button does something, an ID exists once, the tutorial opens and closes
    start(step='map', **CASE); ev('openSample()'); bad = []
    for step in ev('Object.keys(V)'):
        ev("s=>{S.last=/^p[^r]|^pre./.test(s)?'plants':'case';nav(s,{nt:s==='norder'?S.notes[0].topics.findIndex(t=>t.steps):0})}", step)
        bad += [f'{step}: {x}' for x in ev("""()=>{const a=[...document.querySelectorAll('[id]')].filter(e=>!e.closest('svg')).map(e=>e.id),
            p=document.documentElement,go=[...document.querySelectorAll('#app .go')].find(e=>e.offsetParent)?.getBoundingClientRect();
            return[...new Set(a.filter((x,i)=>a.indexOf(x)<i))].map(x=>'two elements share the ID '+x)
             .concat([...document.querySelectorAll('button')].filter(b=>b.offsetParent&&!b.disabled&&!b.onclick&&!b.hasAttribute('aria-current')).map(b=>'no action: '+b.textContent))
             .concat(p.scrollWidth>innerWidth||p.scrollHeight>innerHeight?['the page scrolls']:[],go&&go.bottom>innerHeight?['main button off screen']:[])}""")]
        pg.click('#tut'); title = pg.inner_text('#poph'); pg.click('#popno')
        if step != 'home' and title == 'Home' or pg.locator('#pop').count(): bad.append(step + ': tutorial')
    check('every page: buttons, IDs, tutorial, fit ' + '; '.join(bad), not bad)
    if ev('phone()'):
        ev("go('home')"); pg.click('#tut'); check('phone tutorial speaks of the menu, not tabs', 'tabs' not in pg.inner_text('.tl')); pg.click('#popno')

    # the question is the biggest text on its card: bigger than the page title and the other text around it
    small = []
    for step in ['pre', 'guess', 'case', 'teach', 'apply', 'remember', 'ppre', 'pguess', 'pcase', 'pteach', 'papply', 'premember', 'nrecall', 'norder', 'nteach', 'stuck']:
        start(**CASE, last='plants' if re.match('p[^r]|ppre|prem', step) else 'case', pl=PLANTS); ev('openSample()'); ev("s=>{S.typing=true;nav(s,{nt:s==='norder'?S.notes[0].topics.findIndex(t=>t.steps):0})}", step)
        if step == 'stuck': pg.click('#app [data-k] >> nth=0')
        if step == 'norder':   # in the open book the question is the title of the left page
            if not ev("()=>{const z=e=>parseFloat(getComputedStyle(e).fontSize),h=document.querySelector('.nb.od h1');return h.textContent.includes(topicNow().steps.question)&&[...document.querySelectorAll('.nb.od :is(p,.q,.slot>div)')].every(e=>z(e)<z(h))}"): small.append(step)
        elif not ev("""()=>{const z=e=>parseFloat(getComputedStyle(e).fontSize),A=':is(.in,.fc,.jp) ',see=e=>e.offsetParent&&!e.closest('.vh,.jp.l'),q=[...document.querySelectorAll(A+'.ask,.fc .fq')].filter(see),o=[...document.querySelectorAll(A+':is(h1,p:not(.ask),label:not(.ask))')].filter(see);
            return q.length>0&&q.every(e=>z(e)>=Math.max(...o.map(z))&&+getComputedStyle(e).fontWeight>=700)}"""): small.append(step)
    check('the question is the biggest text on its card ' + ', '.join(small), not small)

    # My journal: one book with three tabs. The first page lists every set of notes, and each has a page with its own island
    start(step='map', **CASE, explain=True); ev("openSample();S.notes[0].theme='snow';nav('card')")
    check('My journal: the notes and the case are in the list', pg.locator('[data-p]').count() == 3 and 'Statistics week 3' in pg.inner_text('.jb')); pg.click('[data-p] >> nth=0')
    check('My journal: the page shows the island the student chose', 'isl-t-snow' in pg.get_attribute('.jisl', 'src') and 'Mean, median and mode' in pg.inner_text('.jb')); pg.click('#jc'); pg.click('[data-p]:has-text("Data Wrangling")')
    check('My journal: one stamp after teaching, two still empty', 'Taught Bob from memory' in pg.inner_text('.jb') and 'Solve a new situation' in pg.inner_text('.jb')); pg.click('#jc'); tabs = []
    for x in ('stuck', 'dates', 'card'): pg.click('#tab-' + x); tabs.append((ev('S.step'), pg.locator('.jtabs [aria-current=page]').count()))
    check('My journal: the three tabs', tabs == [('stuck', 1), ('dates', 1), ('card', 1)])
    # What happened: the way back to the clues does not look like one of the causes, and still works
    for name, st, to, saved in [('Mei', 'diag', 'case', {**CASE, 'diag': None}), ('Plants', 'pdiag', 'pcase', dict(last='plants', pl=PLANTS))]:
        start(step=st, **saved)
        check(f'{name}: Look at the clues again does not look like a choice', ev("(()=>{const e=document.querySelector('#clues'),u=getComputedStyle(e),c=getComputedStyle(document.querySelector('#o button'));return u.borderTopWidth==='0px'&&c.borderTopWidth!=='0px'&&u.backgroundColor!==c.backgroundColor&&e.offsetHeight>=44})()"))
        pg.click('#clues'); check(f'{name}: Look at the clues again opens the clues', ev('S.step') == to)
    # own notes: the helper buttons do not look like the choices above them
    for name, step, sel in [('Warm-up: Skip to Teach Bob', 'nrecall', '#other'), ('Warm-up with steps: Skip', 'norder', '#other')]:
        sample(step, ev('SAMPLE.findIndex(t=>t.steps)'))
        check(name + ' does not look like a choice', ev("s=>{const e=document.querySelector(s),u=getComputedStyle(e);return u.borderTopWidth==='0px'&&u.backgroundColor==='rgba(0, 0, 0, 0)'&&e.offsetHeight>=44&&!!e.onclick}", sel))
        pg.click(sel); check(name + ' opens Teach Bob', ev('S.step') == 'nteach'); pg.click('#exit'); check(name + ': Back opens the topics', ev('S.step') == 'notes' and pg.locator('[data-t]').count() == 3)
    pg.click('#edit'); pg.click('#e3'); check('Remove these notes still asks first', pg.locator('#popyes').count() == 1 and ev('S.notes.length') == 1); pg.click('#popno')
    # Put in order: taking a step back does not look like one of the choices
    sample('norder', ev('SAMPLE.findIndex(t=>t.steps)')); n = pg.locator('#app [data-s]').count(); pg.click('#app [data-s] >> nth=0')
    check('Put in order: the undo button does not look like a choice', ev("(()=>{const u=getComputedStyle(document.querySelector('#undo')),c=getComputedStyle(document.querySelector('#app [data-s]'));return u.borderTopWidth==='0px'&&c.borderTopWidth!=='0px'&&u.backgroundColor!==c.backgroundColor&&document.querySelector('#undo').offsetHeight>=44})()"))
    pg.click('#undo'); check('Put in order: undo gives the step back', pg.locator('#app [data-s]').count() == n and not pg.locator('#undo').count())

    # the result of a click must be on screen, also on a phone
    start(step='pre'); pg.click('#q0 button >> nth=0'); check('basics check: one question at a time', pg.locator('#q1').count() == 0); pg.click('#next'); pg.click('#q1 button >> nth=0'); seen('basics check, note for question 2', '#f1')
    start(**{**CASE, 'clues': []}, step='case')
    pg.click('#qs button >> nth=5'); seen('clue S99 marked in the table', '#app tr.y'); pg.click('#qs button >> nth=3'); seen('clue with the line of code', '#app .board .code')
    start(**{**CASE, 'diag': None}, step='diag'); pg.click('#o button >> nth=2'); seen('why the cause is wrong', '#f')
    start(**CASE, step='teach'); pg.click('#run'); rule('student_id', 'outer'); seen('red row in Bob\'s table', '#out tr.r')
    pg.click('#run'); rule('student_id', 'left'); seen('Bob\'s wrong sentence', '#cat [data-c="2"]')
    pg.click('#cat button >> nth=0'); seen('answer to the sentence picked', '#cat+p')
    start(step='pdiag', last='plants', pl=PLANTS); pg.click('#o button >> nth=0'); seen('plants: why the cause is wrong', '#f')
    start(step='pcase', last='plants', pl={**PLANTS, 'clues': [2, 4]}); pg.click('#qs button >> nth=5'); seen('plants: third clue in the notes', '#app .board tbody tr:nth-child(4)')
    start(step='pteach', last='plants', pl=PLANTS); pg.click('#run'); pg.click('[data-f=a][data-v=more]'); pg.click('[data-f=b][data-v=more]'); pg.click('#run'); seen('plants: what was measured, to compare', '.duo+.tip')
    pg.click('#run'); pg.click('[data-f=a][data-v=same]'); pg.click('#run')
    seen('plants: Bob\'s wrong sentence', '#cat [data-c="2"]'); pg.click('#cat button >> nth=0'); seen('plants: answer to the sentence picked', '#cat+p')
    start(step='card', explain=True, apply=True, last='case')
    open_settings(pg, 2); about = pg.inner_text('#spane'); check('About: no button to copy answers, and the credits are there', pg.locator('#copy,#msg').count() == 0 and not re.search('copy|helping us', about, re.I) and 'Credits' in about and 'Made by our team with Claude, Anthropic’s AI.' in about and 'to add' not in about and 'Ng Jing Xuan' in about); check('the log is still saved', ev("()=>{const n=S.log.length;S.log.push({t:'2026-12-28',what:'test',val:1});save();return JSON.parse(localStorage.getItem(KEY)).log.length===n+1}")); pg.click('#popx')

    # "The answer" for Say why: the bold text alone gets all three ticks from Bob's own judging, and does not give away the rule
    for name, st, judge, saved in [('Mei', 'teach', 'points', {**CASE, 'text': ''}), ('Plants', 'pteach', 'ppoints', dict(last='plants', pl={**PLANTS, 'text': ''}))]:
        start(step=st, **saved); pg.click('#ans'); pg.click('#popyes'); told = pg.inner_text('#pop .code'); whole = pg.inner_text('#pop')
        check(f'{name}: The answer gets 3 of 3 from Bob', ev(f't=>{judge}(t).filter(x=>x.ok).length', told) == 3)
        check(f'{name}: The answer does not show the rule yet', not re.search(r'how ?=|student_id|sugar made:', whole, re.I)); seen(f'{name}: button under The answer', '#popno'); pg.click('#popno')

    # a good answer in words Bob does not know: after two tries with the right rule the student can go on, and the log says so
    for name, st, what, saved in [('Mei', 'teach', '', {**CASE, 'text': 'Start from the class list and leave her score empty.'}),
                                  ('Plants', 'pteach', 'plants-', dict(last='plants', pl={**PLANTS, 'text': 'They spent more than they earned.'}))]:
        start(step=st, **saved); pg.click('#run'); offered = []
        for a, b in [('how=left', 'key=name'), ('key=student_id',) * 2] if st == 'teach' else [('a=less', 'b=more'), ('a=same',) * 2]:
            for x in (a, b): pg.click('[data-f={}][data-v={}]'.format(*x.split('=')))
            pg.click('#run'); pg.wait_for_function("()=>N.res||N.ran"); offered.append(pg.locator('#mine').count())
            if len(offered) == 1: pg.click('#run')
        pg.click('#run'); pg.click('#run')
        if st == 'pteach': pg.click('#run')
        pg.wait_for_function("()=>N.res||N.ran"); offered.append(pg.locator('#mine').count())
        check(f'{name}: "I explained it" only after Bob missed the words twice', offered == [0, 0, 1]); seen(f'{name}: "I explained it"', '#mine')
        pg.click('#mine'); check(f'{name}: then Bob says it back, and the log tells', pg.locator('#cat').count() == 1 and ev('S.log.at(-1).what') == what + 'own-words')
        for i in range(3):
            if pg.is_disabled('#next'): pg.click(f'#cat button >> nth={i}')
        pg.click('#next'); check(f'{name}: the new situation opens', ev('S.step') == {'teach': 'apply', 'pteach': 'papply'}[st])

    start(**CASE, step='teach'); pg.click('#run'); rule('name', 'left'); seen('teach: why the rule is wrong', '.note.no')
    start(step='pteach', last='plants', pl=PLANTS); pg.click('#run'); pg.click('[data-f=a][data-v=less]'); pg.click('[data-f=b][data-v=more]'); pg.click('#run'); seen('plants: why the rule is wrong', '.note.no')
    start(step='apply', explain=True); pg.click('[data-f=how][data-v=outer]'); pg.click('#run'); pg.wait_for_selector('#out pre'); seen('library: why the rule is wrong', '.note.no')
    if not ev('phone()'): check('library: the imitation label is not cut off', ev("(()=>{const b=document.querySelector('.board');return b.scrollHeight<=b.clientHeight})()"))
    # the library: the first table in the line of code is the picture on the left, and only one choice is right in each order
    line = lambda: re.match(r'(\w+)\.merge\((\w+)', pg.inner_text('#app .in p.c')).groups()
    pics = lambda: tuple(ev("[...document.querySelectorAll('.tabs .sheet')].map(e=>[e.getBoundingClientRect().left,e.querySelector('.l').textContent]).sort((a,b)=>a[0]-b[0]).map(x=>x[1])"))
    ROWS = {'inner': ['B1', 'B2'], 'left': ['B1', 'B2', 'B3'], 'right': ['B1', 'B2', 'B9'], 'outer': ['B1', 'B2', 'B3', 'B9']}   # with books first
    for step in ('apply', 'remember'):
        for n in (0, 1):
            order = ('books', 'loans') if (n + (step == 'remember')) % 2 else ('loans', 'books'); want = 'left' if order[0] == 'books' else 'right'; good = True
            for how in ('inner', 'left', 'right', 'outer'):
                start(**CASE, step=step, explain=True, apply=step == 'remember', tries=dict(teach=1, apply=n, remember=n))
                good &= line() == pics() == order; pg.click(f'[data-f=how][data-v={how}]')
                if step == 'remember': pg.fill('#why', 'every book must stay')
                pg.click('#run'); pg.wait_for_selector('#out pre'); same = how if order[0] == 'books' else {'left': 'right', 'right': 'left'}.get(how, how)
                good &= sorted({x['book_id'] for x in ev('N.res.rows')}) == ROWS[same] and (pg.locator('#next').count() == 1) == (how == want) and pics() == order
            check(f'library, {step}, {order[0]} first: pictures match the line, only {want} is right', good)
    start(**CASE, step='apply', explain=True); pg.click('[data-f=how][data-v=left]'); pg.click('#run'); pg.click('#again')
    check('library: Try again swaps the line and the pictures', line() == pics() == ('books', 'loans')); seen('library: the swapped tables', '.tabs .sheet .l')
    start(step='house', explain=True, apply=True, due=True); check('Bob’s house: says that she is forgetting', 'starting to forget' in pg.inner_text('.in')); seen('Bob’s house: what to do next', '#cont')
    ev("()=>{S.ok18=true;job={file:'a.pdf',bad:[2],topics:SAMPLE,pages:[1,2],thumbs:[1,2].map(n=>({n,img:'data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7'}))};go('upload')}")
    check('the page Bob cannot read stays inside its card', ev("(()=>{const c=document.querySelector('.pg.no');return c.scrollHeight<=c.clientHeight+1})()")); ev('job=null')

    # an island opens where the student stopped
    for saved, sel, want in [(dict(pre={'0': 0}), '#start', 'pre'), (dict(pre={'0': 0, '1': 1}), '#start', 'guess'), ({**CASE, 'diag': None}, '#start', 'case'), ({**CASE, 'conf': 0}, '#start', 'read'), (CASE, '#start', 'teach'),
                             (dict(CASE, explain=True, apply=True), '#start', 'pre'), (dict(pl=PLANTS), '#plants', 'pcase'), (dict(pl={**PLANTS, 'diag': 1}), '#plants', 'pteach')]:
        start(**saved, step='mynotes'); pg.click(sel); got = ev('S.step'); check(f'island goes on at {want}', got == want)
    start(**CASE, step='card', last='case'); pg.click('#go'); check('Go to the case goes on where you stopped', ev('S.step') == 'teach')

    # no notes ready: the demo has sample notes. An account never gets them, and nothing is sent
    start(step='upload'); check('upload: no sample file in an account', pg.locator('#sample').count() == 0 and 'ample' not in pg.inner_text('#app'))
    sent = []; pg.on('request', lambda r: sent.append(r.url)); ev("()=>{S.name='Kim';job={err:'setup',file:'a.pdf'};nav('upload')}"); seen('upload does not work: Open the demo', '#opendemo'); pg.click('#opendemo')
    check('upload does not work: the demo opens, the player is kept', ev("S.demo&&S.notes.length===3&&!job&&JSON.parse(localStorage[KEY+'-own:kim']).name==='Kim'") and not [u for u in sent if '/api/' in u or u.startswith('http')]); ev("S=fresh()")

    # the place for the file is locked until the box is ticked
    ev("()=>{job=null;nav('upload')}"); seen('upload: the place for the file', '.drop'); check('upload: locked, no file button yet', not pg.locator('#choose').is_visible())
    picked = []; pg.on('filechooser', lambda c: picked.append(1)); pg.click('.drop'); pg.wait_for_timeout(200)
    check('upload: no file without the tick box, which gets the focus', not picked and ev('document.activeElement.id') == 'ok18')
    pg.check('#ok18'); seen('upload: the file button', '#choose'); check('upload: the file is the only big button', pg.locator('#app .go:visible').count() == 1)
    with pg.expect_file_chooser(): pg.click('#choose')
    check('upload: the file button opens the file window after the tick', pg.inner_text('#choose') == 'Choose a file')
    ev("()=>{job={err:'size',file:'a.pdf'};nav('upload')}"); check('upload: an error keeps both buttons, once', pg.inner_text('.drop #choose') == 'Choose a smaller file' and pg.locator('#opendemo').count() == 1); ev('job=null')
    ev("()=>{job={file:'a.pdf',stage:'',pc:5,name:'a',theme:'',thumbs:[],ctl:new AbortController()};nav('upload')}")
    check('reading: the island button is a picture with a name', pg.inner_text('#isle') == '' and pg.get_attribute('#isle', 'aria-label') == 'Choose your island')
    pg.click('#isle'); pg.click('#pop [data-l="3"]'); pg.click('#popno'); check('reading: the picture shows the new island', 'snow' in pg.get_attribute('#isle img', 'src'))
    check('reading: Stop does not look like the other buttons', ev("getComputedStyle(document.querySelector('#stop')).borderTopWidth") == '0px'); pg.click('#stop'); check('reading: Stop goes back to the file button', pg.locator('#choose').count() == 1 and ev('job') is None)

    # two sets of notes: upload more from the map, remove one (asked first)
    names = lambda: ev("S.notes.map(x=>x.name).join()"); start(step='map'); ev("()=>{job=null;S.notes=[];openSample();S.notes.push({...S.notes[0],id:'n2',sample:false,name:'<b>Week 4</b>',prog:{}});nav('notes',{nid:'n2',nt:-1})}")
    pg.click('#edit'); check('notes: the name is shown as text', '<b>Week 4</b>' in pg.inner_text('#pop')); pg.click('#e3'); check('other notes: remove asks first', 'be undone' in pg.inner_text('#pop') and ev('S.notes.length') == 2); pg.click('#popno'); check('other notes: no keeps them', ev('S.notes.length') == 2 and ev('S.step') == 'notes')
    ev("job={err:'net',file:'old.pdf'};go('map')"); ev('job=null'); pg.click('#upl'); check('map: Upload my notes opens a clean page', ev('S.step') == 'upload' and pg.locator('#choose').count() == 1)
    pg.reload(); check('other notes: both sets are there after a reload', names() == 'Statistics week 3,<b>Week 4</b>')
    ev("nav('notes',{nid:'n2',nt:-1})"); pg.click('#edit'); pg.click('#e3'); pg.click('#popyes'); check('other notes: remove takes only this set', names() == 'Statistics week 3')

    # the 18+ question: box 2 is asked once, and the choice counts only when pages go to Google (here: to nobody)
    boxes = lambda: ev("['ok18','keep18','ask18'].filter(x=>document.getElementById(x)).join()"); ready = lambda: pg.locator('#choose').is_visible() and pg.inner_text('#choose') == 'Choose a file'
    send = "e=>{window.sent=0;window.fetch=()=>{sent++;return e?Promise.reject(new TypeError('x')):new Promise(()=>{})};const c=document.createElement('canvas');c.width=c.height=9;c.toBlob(b=>{const d=new DataTransfer();d.items.add(new File([b],'a.png',{type:'image/png'}));document.querySelector('#file').files=d.files;document.querySelector('#file').dispatchEvent(new Event('change'))})}"
    def upload(err=False): ev(send, err); pg.wait_for_function('()=>window.sent>0'); err and pg.wait_for_selector('#retry')
    def new18(**s): ev('()=>{if(job)job.ctl.abort();job=null;agree=[false,false]}'); start(step='upload', **s)
    new18(); check('18+: one box, not ticked', boxes() == 'ok18' and pg.locator('.agree').count() == 1 and not pg.is_checked('#ok18') and not ready())
    pg.check('#ok18'); check('18+: the tick opens the place for the file', ready()); pg.uncheck('#ok18'); check('18+: no tick, no file', not ready()); pg.check('#ok18')
    upload(); w = lambda: [ev("parseFloat(document.querySelector('.prog i').style.width)"), pg.inner_text('#pct')]; a = w(); pg.wait_for_timeout(1700); b = w(); check('reading: the bar and the percentage go on while Google reads, and the bar does not finish', a[0] < b[0] < 95 and a[1] != b[1])
    pg.wait_for_function("document.querySelector('.tcp .pg img').dataset.big"); check('reading: the slides become sharp', True)
    pg.click('#stop'); check('18+: asked again for every upload', boxes() == 'ok18' and not pg.is_checked('#ok18') and not ready())
    pg.check('#ok18'); upload(True); check('18+: the same file can be sent again without a new tick', not pg.is_checked('#ok18')); n18 = ev('sent'); pg.click('#retry'); pg.wait_for_function('n=>window.sent>n', arg=n18); pg.wait_for_selector('#retry')
    open_settings(pg, 1); check('18+: nothing about it in Settings', pg.locator('#ask18').count() == 0); pg.click('#popx')
    DROP = "()=>{window.dropped=0;window.realRead=window.realRead||readNotes;readNotes=f=>dropped+=f.length;const d=new DataTransfer();d.items.add(new File(['x'],'b.pdf'));const e=new DragEvent('drop',{bubbles:true,cancelable:true,dataTransfer:d});document.querySelector('.fc').dispatchEvent(e);readNotes=realRead;return [dropped,e.defaultPrevented]}"
    new18(); a = ev(DROP); pg.check('#ok18'); check('upload: a dropped file is read only after the tick, and never opens in the browser', [a, ev(DROP)] == [[0, True], [1, True]])
    new18(ok18=True, keep18=True); check('18+: an answer that an older version remembered does not count', boxes() == 'ok18' and not ready()); ev('job=null')

    # Recall, both ways: "Not yet" comes back once, and Bob only promises that when it is true
    for way, name in enumerate(['flashcards', 'typing']):
        sample('nrecall'); pg.click(f'#app [data-w="{way}"]'); asked = 0
        while pg.locator('#open').count():
            if way: pg.fill('#t', 'I remember something')
            pg.click('#open')
            if not asked: seen(f'{name}: how much did you remember', '#app [data-r="2"]')
            pg.click(f'#app [data-r="{2 if asked in (0, 3) else 0}"]'); asked += 1
        check(f'{name}: Not yet comes back once', asked == 4 and ev('S.step') == 'nres' and 'You got 2 of 3' in pg.inner_text('.nb'))

    # Teach Bob from notes, in words she does not know
    sample('nteach'); odd = 'zzz qqq www xxx yyy zzz qqq'
    pg.fill('#t', odd); pg.click('#tell'); check('what Bob heard: the first line is on screen', ev("(()=>{const e=document.querySelector('#app [data-own]'),r=e.getBoundingClientRect();return e.contains(document.elementFromPoint(r.left+r.width/2,r.top+r.height/2))})()")); ev("[...document.querySelectorAll('#app [data-own]')].at(-1).scrollIntoView({block:'nearest'})"); seen('what Bob heard: the last line, after a scroll in its box', '#app [data-own]'); pg.click('#app [data-own] >> nth=0'); check('own words are accepted', pg.locator('#next').count() == 1)
    while 'roof' not in pg.inner_text('#next'):
        pg.click('#next'); pg.fill('#t', odd); pg.click('#tell')
        while not pg.locator('#next').count(): pg.click('#app [data-own] >> nth=0')
    check('own words: topic taught, and no mix-up mark', ev('S.notes[0].prog[0].done>0&&!mixups().some(x=>x.set)'))
    ev("nav('nteach')"); pg.fill('#t', odd); pg.click('#tell'); check('an answer that stays wrong is a mix-up', ev('mixups().filter(x=>x.set)[0]?.n') == 1)

    # rename, island, remove: in the small Edit menu
    sample('notes', -1); pg.click('#edit'); pg.click('#e1'); pg.fill('#nm', '<b>Stats</b>'); pg.click('#nmok'); check('rename, shown as plain text', '<b>Stats</b>' in pg.inner_text('.board'))
    pg.click('#edit'); pg.click('#e2'); pg.click('#pop [data-l="3"]'); pg.click('#popno'); check('island changed', ev('S.notes[0].theme') == 'snow')
    pg.click('#edit'); pg.click('#e3'); pg.click('#popno'); kept = ev('S.notes.length'); pg.click('#edit'); pg.click('#e3'); pg.click('#popyes'); check('remove asks first', kept == 1 and ev('S.notes.length===0'))

    # 7 sets of notes, the oldest one is due: Continue on the map opens it, and the arrows of My notes reach every island
    ev("()=>{S.notes=[...Array(7)].map((_,i)=>({id:'k'+i,name:'Set '+(i+1),theme:'',prog:{},topics:SAMPLE,pages:[{n:1,t:'x'}]}));S.notes[0].prog[0]={got:{},order:false,at:0,done:Date.now()-4*DAY};mapAt=0;go('map')}")
    due = 'Review' in pg.inner_text('#cont'); pg.click('#mynotes'); new = pg.locator('#app [data-set="6"]').count()
    while pg.locator('#sr').count(): pg.click('#sr')
    check('My notes: the newest first, and the oldest says Time to review', due and new == 1 and 'Time to review' in pg.inner_text('#app [data-set="0"]'))
    pg.click('#app [data-set="0"]'); check('the last island opens set 1', ev('noteSet().name') == 'Set 1')

    # review dates and exam
    start(**CASE, step='card', explain=True, apply=True, last='case', doneAt=ev('Date.now()')); pg.click('#tab-dates')
    rows = lambda: pg.eval_on_selector_all('.rv span', 'x=>x.map(y=>y.textContent)')
    pg.click('#p0'); later = rows()[1]; pg.click('#m0'); pg.click('#m0'); check('move a review date', [later.split(',')[0], rows()[1].split(',')[0]] == ['In 4 days', 'In 2 days'])
    pg.click('#addx'); pg.locator('[data-day="11"]').count() or pg.click('#mnext'); pg.click('[data-day="11"]'); pg.reload(); check('exam saved, later reviews stop', rows()[3] == 'None, your exam is over by then' and rows()[0].startswith('In 11 days, '))
    pg.click('#delx'); check('exam removed', rows()[3].startswith('In 14 days, ') and rows()[0] == 'No date yet')
    pg.click('#exit'); check('Exit in the journal opens the map', ev('S.step') == 'map')
    # one button at the top left on every page, and it always ends on the map
    lost_ = []
    for st in ['guess', 'case', 'read', 'teach', 'apply', 'pcase', 'pteach', 'papply', 'house', 'mynotes', 'upload', 'stuck', 'dates', 'card', 'notes', 'nrecall', 'norder', 'nteach', 'nask', 'ncard']:
        start(**CASE, explain=True, apply=True, pl={**PLANTS, 'diag': 1, 'explain': True}); ev('openSample()'); ev("s=>nav(s,{nt:s==='norder'?S.notes[0].topics.findIndex(t=>t.steps):0})", st)
        if not pg.is_visible('#exit') or pg.is_visible('#back'): lost_.append(st + ': no button')
        for _ in range(4):
            if ev('S.step') != 'map': pg.click('#exit')
        if ev('S.step') != 'map': lost_.append(st)
    check('Exit and Back always lead to the map ' + ', '.join(lost_), not lost_)

    # reset: asks first, clears the answers, keeps the notes
    sample('map'); ev("()=>{S.explain=true;S.exam=1;S.dates={case:[1,2,3]};S.notes[0].prog[0]={got:{},done:1};go('map')}")
    open_settings(pg); pg.click('#reset'); pg.click('#popno'); kept = ev('S.explain'); open_settings(pg); pg.click('#reset'); pg.click('#popyes'); pg.reload()
    check('reset asks first, keeps the notes', kept and ev('!S.explain&&!S.exam&&!S.dates&&S.notes.length===1&&!Object.keys(S.notes[0].prog).length'))

    # settings: Moving pictures stays after a reload, Reset keeps it, the computer's own setting wins, old saved data still opens
    pg.emulate_media(reduced_motion='no-preference'); start(step='map', name='Kim'); open_settings(pg, 0); pg.click('#mvOff'); pg.reload()
    a = ev("S.set.calm===true&&document.documentElement.classList.contains('calm')"); open_settings(pg, 0); b = pg.get_attribute('#mvOff', 'aria-pressed') == 'true'; pg.click('#popx')
    check('Moving pictures off: the clouds on the map do not sit on each other, and nothing moves', ev("""()=>{const r=[...document.querySelectorAll('.lkc')].filter(e=>e.getClientRects().length).map(e=>e.querySelector('g').getBoundingClientRect());return r.length===6&&r.every((a,i)=>r.every((b,j)=>j<=i||a.left>=b.right||b.left>=a.right||a.top>=b.bottom||b.top>=a.bottom))&&!document.getAnimations().length}"""))
    open_settings(pg); pg.click('#reset'); pg.click('#popyes'); kept_set = ev('S.set.calm===true')
    pg.emulate_media(reduced_motion='reduce'); open_settings(pg, 0); d = pg.locator('#mvOn').count() == 0 and 'Off on this device' in pg.inner_text('#spane'); pg.click('#popx')
    ev("()=>{const s=JSON.parse(localStorage.getItem(KEY));delete s.set;localStorage.setItem(KEY,JSON.stringify(s))}"); pg.reload(); e = ev('JSON.stringify(S.set)') == '{}' and ev('S.step') == 'map'
    check('settings: Moving pictures stays off after a reload, Reset keeps it, the computer wins, old data opens', [a, b, kept_set, d, e] == [True] * 5 or print([a, b, kept_set, d, e]))
    open_settings(pg, 0); pg.keyboard.press('ArrowDown'); k1 = ev('document.activeElement.id') == 'st1' and pg.get_attribute('#st1', 'aria-selected') == 'true'; pg.keyboard.press('ArrowUp'); pg.keyboard.press('ArrowUp'); k2 = ev('document.activeElement.id') == 'st2' and 'Credits' in pg.inner_text('#spane')
    pg.keyboard.press('Escape'); check('settings: arrow keys change the page, Escape closes', k1 and k2 and pg.locator('#pop').count() == 0)
    ev('lost=1'); open_settings(pg); check('settings: says when the browser cannot save', 'Can’t be saved' in pg.inner_text('#spane')); pg.click('#popx'); ev('lost=0')

    # naming the notes while Bob opens the file must not be interrupted. The upload itself never leaves the page
    ev("""()=>{window.fetch=()=>new Promise(()=>{});S.ok18=true;nav('upload');readNotes([new File(['x'],'week 3.png',{type:'image/png'})],[{n:1,text:'x',draw:()=>new Promise(r=>window.giveThumb=()=>r('data:image/jpeg;base64,'))}])}""")
    pg.fill('#nm', 'Week'); ev('giveThumb()'); pg.wait_for_selector('.pages .pg'); pg.keyboard.type(' three')
    check('typing a name goes on while the pages appear', pg.input_value('#nm') == 'Week three')
    # a browser that cannot save: the student is told once, and can go on playing
    ev("()=>{job=null;const real=Storage.prototype.setItem;window.fixSave=()=>Storage.prototype.setItem=real;Storage.prototype.setItem=()=>{throw new DOMException('full','QuotaExceededError')}}")
    start(step='guess', pre={'0': 0, '1': 1}); told = pg.locator('#pop').count() and "can’t be saved" in pg.inner_text('#pop')
    if told: pg.click('#popno')
    pg.fill('#g', 'my guess'); pg.click('#next')
    check('storage full: told once, the game goes on', told and ev('S.step') == 'case' and not pg.locator('#pop').count())
    # little room left: the small page pictures are left out of the save, the progress is kept
    ev("()=>{fixSave();const real=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(v.length>30000)throw new DOMException('full','QuotaExceededError');real.call(this,k,v)};S.notes=[{id:'a',name:'A',prog:{},topics:SAMPLE,pages:[{n:1,img:'data:,'+'x'.repeat(40000)}]}];S.guess='kept';save();fixSave()}")
    check('storage nearly full: progress saved without the pictures', ev("(()=>{const s=JSON.parse(localStorage[KEY]);return s.guess==='kept'&&s.notes[0].topics.length>0&&!s.notes[0].pages[0].img&&!!S.notes[0].pages[0].img})()"))

    # a very long paste is cut, so judging it cannot freeze the page
    long = []
    for step, box in [('guess', '#g'), ('teach', '#t'), ('remember', '#why'), ('pguess', '#g'), ('pteach', '#t'), ('premember', '#why'), ('nteach', '#t')]:
        sample('map'); ev("s=>nav(s,{nt:0,last:s[0]==='p'?'plants':'case'})", step); long.append(ev("s=>document.querySelector(s).maxLength", box))
    check('text boxes have a limit', long == [2000] * 7)

    # phone turned while the keyboard is open, then the keyboard closes: the page fills the screen again
    if ev('phone()'):
        start(step='guess', pre={'0': 0, '1': 1}); pg.set_viewport_size({'width': size[0] - 60, 'height': 150}); pg.wait_for_timeout(100); ev('fit()'); pg.fill('#g', 'half an answer')
        pg.set_viewport_size({'width': size[0] - 60, 'height': size[1]})
        for _ in range(30):   # up to 3 s: the browser reports the new size a little later
            if ev("innerHeight>150&&Math.abs($('fit').getBoundingClientRect().height-innerHeight)<2"): break
            pg.wait_for_timeout(100)
        check('keyboard closed after turning: the page fills the screen, the answer is kept', ev("document.activeElement.id==='g'&&Math.abs($('fit').getBoundingClientRect().height-innerHeight)<2") and pg.input_value('#g') == 'half an answer')
        pg.set_viewport_size({'width': size[0], 'height': size[1]})

    # damaged saved data that cannot be drawn opens the first page
    ev("localStorage.setItem(KEY,JSON.stringify({step:'diag',diag:9}))"); pg.reload(); check('damaged progress opens the first page', ev('S.step') == 'home' and pg.locator('#begin').count() == 1)

    # slow pandas: wait 25 s once, not at every try. After a failure it is asked for again
    pg.clock.install(); pg.reload(); waits = []; ev("document.head.appendChild=()=>{}")
    for _ in range(2):
        ev("()=>{window.done=0;merge('loans','books','book_id','left').then(r=>done=r.real?'real':'imitation')}"); s = 0
        while not ev('done') and s < 40: pg.clock.run_for(1000); s += 1
        waits.append(s)
    check(f'slow pandas: waits {waits} s', 23 <= waits[0] <= 26 and waits[1] <= 2 and ev('done') == 'imitation')
    pg.reload()
    ev("()=>{window.n=0;const add=document.head.appendChild;document.head.appendChild=function(e){n++;return add.call(this,e)}}")
    for _ in range(2): ev("merge('loans','books','book_id','left').then(()=>1)")
    check('pandas is asked for again after a failure', ev('n') == 2)
    check('no page errors', not errors); pg.close()

def serious(browser, size):
    """bugs found on 26 Dec by playing the whole game"""
    def check(name, ok):
        print(('PASS ' if ok else 'FAIL ') + f'[{size[0]}] ' + name)
        if not ok: failed.append(name)
    ctx = browser.new_context(viewport={'width': size[0], 'height': size[1]}, reduced_motion='reduce'); errors = []
    def tab():
        pg = ctx.new_page(); pg.set_default_timeout(10000); pg.on('pageerror', lambda e: errors.append(str(e))); pg.route(re.compile('^https://'), lambda r: r.abort()); pg.goto(URL); return pg
    a = tab()

    # 1: a file that is ready must not move a student who is on another page
    READ = """()=>{S=repair(fresh());N={};job=null;openSample();window.fetch=()=>new Promise(r=>window.answer=()=>r({ok:true,status:200,json:async()=>({topics:SAMPLE})}));nav('upload');
        readNotes([new File(['x'],'week 9.png',{type:'image/png'})],[{n:1,text:'x',draw:async()=>'data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7'}])}"""
    ready = '()=>S.notes.length===2'
    a.evaluate(READ); a.wait_for_function('()=>!!window.answer'); a.evaluate("nav('nteach',{nid:'sample',nt:0})"); a.fill('#t', 'add all the values, then divide by how many there are'); a.evaluate('answer()'); a.wait_for_function(ready)
    check('upload ready: the student stays with the same notes', a.evaluate("S.step+S.nid+S.nt") == 'nteachsample0' and a.input_value('#t').startswith('add all'))
    a.click('#tell'); check('upload ready: Bob still hears the answer', a.evaluate('S.step') == 'nteach' and a.locator('.hb').count() == 1)
    a.evaluate(READ.replace("()=>{", "()=>{window.answer=0;", 1)); a.wait_for_function('()=>!!window.answer'); a.evaluate("mapAt=0;go('map')"); a.evaluate('answer()'); a.wait_for_function(ready)
    check('upload ready: the map counts the new notes at once', '2 sets' in a.inner_text('#mynotes'))
    a.evaluate(READ.replace("()=>{", "()=>{window.answer=0;", 1)); a.wait_for_function('()=>!!window.answer'); a.evaluate('answer()'); a.wait_for_function(ready)
    check('upload ready: a student who waits sees the new roadmap', a.evaluate("S.step==='notes'&&noteSet()===S.notes[1]"))

    # 2: two tabs keep the same progress
    a.evaluate("()=>{S=repair(fresh());N={};job=null;mapAt=0;save();go('map')}"); b = tab(); b.evaluate("go('teach')"); b.fill('#t', 'words typed in the second tab')
    a.wait_for_function("()=>S.text==='words typed in the second tab'"); a.evaluate("openSample();S.notes[0].name='First tab';save()"); b.wait_for_function("()=>(S.notes||[]).length===1")
    check('two tabs: each tab stays on its own page', a.evaluate('S.step') == 'notes' and b.evaluate('S.step') == 'teach' and b.input_value('#t') == 'words typed in the second tab')
    check('two tabs: typing goes on', b.evaluate('document.activeElement.id') == 't')
    b.evaluate("go('map')"); b.click('#house'); a.reload()
    check('two tabs: the notes are not lost', a.evaluate("S.notes.map(x=>x.name).join()") == 'First tab' and a.evaluate('S.text') == 'words typed in the second tab')
    # a tab that slept heard nothing: it looks again when the student comes back to it
    b.evaluate("()=>{const s=JSON.parse(localStorage[KEY]);s.guess='from the other tab';localStorage[KEY]=JSON.stringify(s);document.dispatchEvent(new Event('visibilitychange'))}")
    check('two tabs: a tab that slept catches up', b.evaluate('S.guess') == 'from the other tab')
    b.evaluate("()=>{go('guess');localStorage[KEY]='{broken';document.dispatchEvent(new Event('visibilitychange'))}"); check('two tabs: damaged saved data is ignored', b.evaluate("S.step==='guess'&&S.guess==='from the other tab'")); b.close()

    # 3: one review is enough after a long break, and the next one is a date that is still to come
    for days, left in [(3, 1), (8, 2), (20, 3)]:
        a.evaluate("d=>{S=repair(Object.assign(fresh(),{explain:true,apply:true,last:'case',doneAt:Date.now()-d*DAY-1000,dates:{case:[3,7,14],plants:[3,7,14]}}));P();Object.assign(S.pl,{explain:true,apply:true,doneAt:S.doneAt});openSample();S.notes[0].prog[0]={got:{},order:false,at:0,done:S.doneAt};N={};nav('remember')}", days)
        due = a.evaluate('[isDue(),plDue(),notesDue()]')
        a.select_option('#how', 'left' if a.evaluate('N.flip') else 'right', force=True); a.fill('#why', 'it keeps every row of the books'); a.click('#run'); a.wait_for_function('()=>N.res')
        a.evaluate("go('premember')"); [a.click(f'[data-f="{i}"][data-v="{v}"]') for i, v in enumerate(a.evaluate("PLACES.remember[N.i].r"))]; a.fill('#why', 'there is no light at night'); a.click('#run')
        a.evaluate("nav('nteach',{nid:'sample',nt:0})"); a.fill('#t', a.evaluate('topicNow().questions[N.at].answer')); a.click('#tell')
        got = a.evaluate('[isDue(),plDue(),notesDue(),S.revs,S.pl.revs,S.notes[0].prog[0].revs]')
        check(f'review after {days} days: one is enough {got}', due == [True] * 3 and got == [False] * 3 + [left] * 3)
        a.evaluate("go('house')"); check(f'review after {days} days: the roof stays whole', a.evaluate('hz()') == 'f')
    check('serious bugs: no page errors ' + '; '.join(errors), not errors); ctx.close()

def rest(browser, size):
    """the medium and small bugs of 26 Dec"""
    def check(name, ok):
        print(('PASS ' if ok else 'FAIL ') + f'[{size[0]}] ' + name)
        if not ok: failed.append(name)
    pg = browser.new_page(viewport={'width': size[0], 'height': size[1]}, reduced_motion='reduce'); pg.set_default_timeout(6000); errors = []
    pg.on('pageerror', lambda e: errors.append(str(e))); pg.route(re.compile('^https://'), lambda r: r.abort()); pg.goto(URL); ev = pg.evaluate
    def start(**s): ev("s=>{S=repair(Object.assign(fresh(),s));N={};job=null;mapAt=0;agree=[false,false];save();go(S.step)}", s)
    def step(name, f):
        try: check(name, f())
        except Exception as e: check(f'{name} ({type(e).__name__})', False)

    # 5: a clearer photo needs a new tick
    BAD = "k=>{Object.assign(S,k);agree=[false,false];S.step='upload';window.sent=0;readNotes=()=>{sent++;used18()};job={file:'a.png',files:[],bad:[2],topics:SAMPLE,pages:[{n:1},{n:2}],thumbs:[{n:1},{n:2}],name:'a'};render()}"
    PNG = {'name': 'b.png', 'mimeType': 'image/png', 'buffer': __import__('base64').b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==')}
    def clearer():
        real = ev('window.realRead=window.realRead||readNotes,1'); start(step='map'); ev(BAD, {'ok18': True, 'keep18': False})
        pg.click('#newpage'); first = ev("document.activeElement.id==='ok18'"); pg.check('#ok18')
        with pg.expect_file_chooser() as c: pg.click('#newpage')
        c.value.set_files(PNG); pg.wait_for_function('()=>sent===1'); cleared = not ev('agree[0]')
        return first and cleared
    step('clearer photo: a new tick first', clearer); pg.reload()

    # 4: a look at the answer stays known after "Try again" and after a refresh
    def looked(page, plants, leave):
        start(step='map', pre={'0': 0, '1': 1}, guess='g', diag=1, conf=3, text=TEXT, explain=True); ev('P().explain=true')
        ev('s=>go(s)', page); pg.click('#ans'); pg.click('#popyes'); leave()
        if plants: [pg.click(f'[data-f="{i}"][data-v="{v}"]') for i, v in enumerate(ev('PLACES.apply[N.i].r'))]
        else: pg.click(f"[data-f=how][data-v={'left' if ev('N.flip') else 'right'}]")
        pg.click('#run'); pg.wait_for_selector('#next'); pg.click('#next'); return 'Solved a new situation after seeing the answer' in journal(pg, 'Plants' if plants else 'Data Wrangling')
    step('answer seen, page left: the journal says so (library)', lambda: looked('apply', False, lambda: (ev("go('map')"), ev("go('apply')"))))
    step('answer seen, refresh: the journal says so (greenhouse)', lambda: looked('papply', True, lambda: pg.reload()))
    def honest():
        start(**CASE, step='apply', explain=True); pg.click(f"[data-f=how][data-v={'left' if ev('N.flip') else 'right'}]"); pg.click('#run'); pg.wait_for_selector('#next'); pg.click('#next'); return 'Solved a new situation.' in journal(pg, 'Data Wrangling')
    step('answer not seen: the journal still says so', honest)

    # 6: the words typed to Bob about own notes
    def typed():
        start(step='map'); ev("openSample();nav('nteach',{nt:0})"); pg.fill('#t', 'my own words about the mean'); pg.reload(); a = pg.input_value('#t')
        pg.click('#exit'); ev("nav('nteach',{nt:1})"); other = pg.input_value('#t'); ev("nav('nteach',{nt:0})"); b = pg.input_value('#t')
        pg.fill('#t', ev('topicNow().questions[0].answer')); pg.click('#tell'); pg.click('#next'); return a == b == 'my own words about the mean' and other == '' and pg.input_value('#t') == '' and not ev('S.notes[0].prog[0].draft')
    step('own notes: typed words stay after a refresh and another page', typed)

    # 8: the browser's Back button
    def back():
        start(step='home'); pg.fill('#user', 'Kim'); pg.click('#begin'); pg.click('#skip'); ev('play()'); basics(pg); pg.click('#next'); pg.fill('#g', 'a guess'); seen = [ev('S.step')]
        for _ in range(3): pg.go_back(); seen.append(ev('S.step'))
        for _ in range(3): pg.go_forward(); seen.append(ev('S.step'))
        return seen == ['guess', 'pre', 'map', 'story', 'map', 'pre', 'guess'] and pg.input_value('#g') == 'a guess' or print(seen)
    step('Back and Forward go one page at a time', back)
    def back_notes():
        start(step='map'); ev("openSample();go('map')"); pg.click('#mynotes'); pg.click('[data-set="0"]'); pg.click('[data-t="0"]'); pg.click('#next'); pg.click('#other'); at = [ev('S.step')]; pg.reload()
        for _ in range(4): pg.go_back(); at.append(ev('S.step'))
        return at == ['nteach', 'norder', 'notes', 'mynotes', 'map'] or print(at)
    step('Back in own notes: teach, warm-up, topics, My notes, map', back_notes)
    def back_shut():
        start(step='mynotes', **CASE); pg.click('#start'); pg.wait_for_function("()=>S.step==='teach'"); ev("go('map')"); open_settings(pg); pg.click('#reset'); pg.locator('#pop button').last.click(); pg.go_back(); pg.go_back(); return ev('S.step') in ('map', 'home', 'mynotes')
    step('Back after Reset does not open a closed step', back_shut)

    # 7: play again is a fresh game, and nothing earned is lost
    DONE = dict(CASE, explain=True, apply=True, remember=True, revs=1, tries=dict(teach=2, apply=1, remember=1), help={'teach': True})
    def again():
        start(step='map', **DONE); ev("()=>{S.doneAt=Date.now()-4*DAY;S.dates={case:[3,7,14]};openSample();go('mynotes')}"); old = ev('JSON.stringify([S.explain,S.apply,S.remember,S.revs,S.doneAt,S.dates,S.help,S.notes.length])'); pg.click('#start')
        clean = ev("S.step==='pre'&&!S.guess&&!S.text&&!S.clues.length&&S.diag===null&&!S.conf&&S.pre[0]===undefined&&!nextOf().match(/apply/)&&$('steps').querySelectorAll('button:not([disabled])').length<=2"); same = old == ev('JSON.stringify([S.explain,S.apply,S.remember,S.revs,S.doneAt,S.dates,S.help,S.notes.length])')
        basics(pg); ev("go('mynotes')"); go_on = 'Mei disappeared' in pg.inner_text('#start') or 'Mei is back' in pg.inner_text('#start'); pg.click('#start'); stay = ev("S.step==='guess'&&S.pre[1]===1")
        ev("s=>{Object.assign(S,s,{explain:true,apply:true});go('teach')}", dict(CASE)); pg.click('#run'); pg.click('[data-f=key][data-v=student_id]'); pg.click('[data-f=how][data-v=left]'); pg.click('#run'); pg.wait_for_selector('#cat'); ev("go('mynotes')"); pg.click('#start'); lib = ev("S.step==='apply'")
        pg.click(f"[data-f=how][data-v={'left' if ev('N.flip') else 'right'}]"); pg.click('#run'); pg.wait_for_selector('#next'); pg.click('#next'); card = journal(pg, 'Data Wrangling'); ev("go('mynotes')")
        return [clean, same, go_on, stay, lib, 'How sure you felt: 3 of 5' in card and 'Teaching Bob took 2 tries' in card, 'Play again' in pg.inner_text('#start')]
    try: r = again(); check(f'Mei, play again: fresh answers, stamps stay {r}', all(r))
    except Exception as e: check(f'Mei, play again ({type(e).__name__})', False)
    def again_plants():
        start(step='map'); ev("p=>{S.pl={...p,explain:true,apply:true,doneAt:Date.now(),a:'same',b:'more'};S.dates={plants:[3,7,14]};go('mynotes')}", PLANTS); pg.click('#plants'); return ev("S.step==='ppre'&&!P().guess&&!P().locked&&!P().text&&!P().a&&P().explain&&P().apply&&!!P().doneAt")
    step('Plants, play again: fresh answers, stamps stay', again_plants)

    # 9: a second Recall does not take the first one away
    def recall():
        start(step='map'); ev("openSample();S.notes[0].prog[0]={got:{0:0,1:0,2:0},order:false,at:0,done:0};nav('nrecall',{nt:0})"); pg.click('#card'); pg.click('[data-r="1"]'); pg.click('#exit'); return ev('allDone(S.notes[0],0)[0]') and ev('S.notes[0].prog[0].got[0]') == 1
    step('Recall again: still finished', recall)

    # answers typed in Recall
    def recall_typed():
        start(step='map'); ev("S.typing=true;openSample();nav('nrecall',{nt:0})"); pg.fill('#t', 'my first answer'); pg.reload(); a = pg.input_value('#t'); pg.click('#open'); pg.click('[data-r="0"]')
        b = pg.input_value('#t'); pg.fill('#t', 'my second answer'); pg.click('#exit'); pg.click('#next'); c = pg.input_value('#t'); count = pg.inner_text('#count')
        while pg.locator('#open').count(): pg.fill('#t', 'some words here'); pg.click('#open'); pg.click('[data-r="0"]')
        end = 'You got 3 of 3' in pg.inner_text('#app'); ev("nav('nrecall',{nt:0})"); return [a, b, c, count, end, pg.input_value('#t'), ev('N.i')] == ['my first answer', '', 'my second answer', 'Card 2 of 3', True, '', 0]
    step('Recall: typed answers stay after a refresh and another page', recall_typed)

    # 10: the simulated review does not use up a real one
    def simulated():
        start(step='map', **CASE, last='case', explain=True, apply=True, doneAt=ev('Date.now()'), dates={'case': [3, 7, 14]}); page = lambda: journal(pg, 'Data Wrangling'); page(); pg.click('#go'); pg.click('#go')
        def review(): pg.click(f"[data-f=how][data-v={'left' if ev('N.flip') else 'right'}]"); pg.fill('#why', 'it keeps every row of the books'); pg.click('#run'); pg.wait_for_selector('#next'); pg.click('#next')
        review(); a = 'simulated' in page() and ev('!isDue()&&revsOf(S)===0'); ev("S.doneAt-=3*DAY+1000;render()"); due = ev('isDue()'); real = 'Due today' in page(); pg.click('#go'); review()
        return a and due and real and ev('!isDue()&&revsOf(S)===1') and 'simulated' not in page()
    step('simulated review: the real first review is still to come', simulated)

    # 11: notes that were removed and opened again start without old marks
    def marks():
        start(step='map'); ev("openSample();log('notes-recall',{set:'sample',topic:0,question:0,rating:2})"); had = ev('mixups().filter(x=>x.set).length'); pg.wait_for_timeout(5); pg.click('#edit'); pg.click('#e3'); pg.click('#popyes'); pg.wait_for_timeout(5); ev('openSample()'); gone = ev('mixups().filter(x=>x.set).length')
        ev("log('notes-recall',{set:'sample',topic:0,question:0,rating:2})"); return [had, gone, ev('mixups().filter(x=>x.set).length')] == [1, 0, 1]
    step('sample removed and opened again: no old mix-ups', marks)
    check('medium and small bugs: no page errors ' + '; '.join(errors), not errors); pg.close()

def cards(browser, size):
    """My own cards in Recall: add, no answer yet, edit, delete, and the marks stay on the right card."""
    pg = browser.new_page(viewport={'width': size[0], 'height': size[1]}, reduced_motion='reduce'); pg.set_default_timeout(10000)
    errors = []; pg.on('pageerror', lambda e: errors.append(str(e))); pg.route(re.compile('^https://'), lambda r: r.abort()); pg.goto(URL); ev = pg.evaluate
    def step(name, f):
        try: r = f(); ok = r is True
        except Exception as e: r = f'{type(e).__name__} {str(e)[:200]}'; ok = False
        print(('PASS ' if ok else 'FAIL ') + f'[{size[0]}] my cards: ' + name + ('' if ok else f' {r}'))
        if not ok: failed.append(name)
    def fresh(typing=False): ev("t=>{S=fresh();N={};mapAt=0;S.typing=t;openSample();nav('nrecall',{nt:0})}", typing)
    def write(q, a='', page=''):
        pg.fill('#t', q); pg.fill('#a', a); pg.fill('#pg', page); pg.click('#save')
    def add(q, a='', page=''): pg.click('#add'); write(q, a, page)
    def rate(i=0):
        pg.locator('#card.back').count() or pg.click('#card' if pg.locator('#card').count() else '#open'); pg.click(f'[data-r="{i}"]')
    deck = lambda: ev('deckOf(S.notes[0],0).map(q=>q.question)'); app = lambda: pg.inner_text('#app'); say = lambda: pg.inner_text('.say')
    B = ['What is the mean?', 'What is the median?', 'What is the mode?']
    fits = lambda: ev("document.documentElement.scrollHeight<=innerHeight&&document.documentElement.scrollWidth<=innerWidth&&[...document.querySelectorAll('#app .go')].filter(e=>e.offsetParent).every(e=>e.getBoundingClientRect().bottom<=innerHeight)")

    def button():
        fresh(); a = ev(ON_SCREEN, '#add'); pg.click('#add'); b = 'Check it with your notes first' in app() and fits(); pg.click('#exit'); return [a, b, ev('S.step'), pg.locator('#add').count()] == [True, True, 'nrecall', 1]
    step('Add my own card is on the warm-up page, and Back returns to the card', button)
    def mixed():
        fresh(); rate(0); seen = ev(ON_SCREEN, '#add'); add('My first?', 'One', '4'); at = pg.inner_text('#count'), pg.inner_text('.fq'); add('My second?', 'Two')
        d = deck(); pg.reload(); return [seen, at, d, deck() == d] == [True, ('Card 3 of 4', B[1]), [B[0], 'My first?', B[1], 'My second?', B[2]], True] or [seen, at, d]
    step('mixed with the cards of Bob, and back to the same card', mixed)
    def whole():
        fresh(); add('My first?', 'One', '4'); add('My second?', 'Two'); order = []
        while pg.locator('#card').count():
            order.append(pg.inner_text('.fq')); tag = pg.locator('.ownc').count(); pg.click('#card'); t = app()
            if tag: order[-1] += '|My card' if 'My card' in t else ''; order[-1] += '|page' if 'Page 4 of your notes' in t else ''; order[-1] += '|BAD' if '“”' in t or 'undefined' in t or 'Page  ' in t else ''
            pg.click('[data-r="0"]')
        end = 'You got 5 of 5' in app(); return end and order == [B[0], 'My first?|My card|page', B[1], 'My second?|My card', B[2]] or order
    step('a whole round: every card once, no empty page or quote', whole)
    def both():
        fresh(); f = lambda: [pg.locator('#card.back').count(), pg.locator('.frate button:visible').count(), pg.inner_text('.fq')]; out = [f()]
        for _ in range(3): pg.click('#card'); out.append(f())
        out.append(ev("document.activeElement.id")); ev("document.activeElement.blur()"); pg.keyboard.press('Space'); out.append(f()); pg.click('[data-r="0"]'); out.append(f()); A = ev('SAMPLE[0].recall[0].answer')
        return out == [[0, 0, B[0]], [1, 3, A], [0, 3, B[0]], [1, 3, A], 'card', [0, 3, B[0]], [0, 0, B[1]]] or out
    step('the card turns both ways after the answer, and the marks stay', both)
    def typed():
        fresh(True); on = ev(ON_SCREEN, '#add'); add('My first?', 'One'); pg.fill('#t', 'some words here'); rate(0); tag = pg.inner_text('.ownc'); none = pg.locator('#hint').count(); pg.fill('#t', 'my own answer'); pg.reload(); kept = pg.input_value('#t'); pg.click('#add'); pg.click('#exit'); kept2 = pg.input_value('#t')
        pg.click('#ans'); pg.click('#popyes'); shown = pg.inner_text('#pop'); pg.click('#popno'); pg.click('#open'); t = app(); return [on, tag, none, kept, kept2, 'One' in shown and 'Page' not in shown, 'The answer on your card' in t and 'One' in t and '“”' not in t and 'undefined' not in t] == [True, 'My card', 0, 'my own answer', 'my own answer', True, True]
    step('Type it: the same cards, no invented hint, words are kept', typed)
    def waiting():
        fresh(); pg.click('#add'); pg.fill('#t', 'Why?'); b = pg.inner_text('#save'); pg.click('#save'); d = len(deck()), 'No answer yet' in app(), pg.inner_text('#count'); pg.reload(); pg.click('#add'); l = '1 without an answer' in app(); pg.click('#mycards'); l = l and 'No answer yet: 1' in pg.inner_text('#pop')
        pg.click('#pop [data-n="0"]'); pg.fill('#a', 'Because'); pg.click('#save'); return [b, d, l, len(deck())] == ['Save only the question', (3, True, 'Card 1 of 3'), True, 4]
    step('only a question: it waits, and is not counted', waiting)
    def edit():
        fresh(); hidden = pg.locator('#edit').count(); pg.click('#card'); had = '“' in app(); seen = ev(ON_SCREEN, '#edit'); pg.click('#edit'); same = pg.input_value('#t'), pg.input_value('#pg'); pg.click('#exit'); back = pg.locator('#edit').count(), pg.locator('.ownc').count()
        pg.click('#edit'); pg.click('#save'); none = pg.locator('.ownc').count(); pg.click('#edit'); pg.fill('#a', ''); off = pg.inner_text('#save'); pg.fill('#a', 'My words'); pg.click('#save'); t = app(); pg.reload(); pg.locator('#card.back').count() or pg.click('#card'); t2 = app()
        ok = all('Edited by me' in x and 'My words' in x and 'Page 1 of your notes' in x and '“' not in pg.inner_text('#card') for x in (t, t2)); return [hidden, had, seen, same, back, none, off, ok, ev("SAMPLE[0].recall[0].answer!=='My words'")] == [0, True, True, (B[0], '1'), (1, 0), 0, 'Write the answer first', True, True] or [hidden, had, seen, same, back, none, off, ok]
    step('edit: only after turning over, no old quote, the sample itself is not changed', edit)
    def marks():
        fresh(); add('My first?', 'One'); [rate(i) for i in (0, 1, 2)]   # Bob 0: all, mine: some, Bob 1: not yet
        ev("nav('nrecall',{nt:0})"); pg.click('#card'); pg.click('#edit'); pg.click('#del'); asks = pg.locator('#pop').count(); pg.click('#popno'); still = len(deck()); pg.click('#del'); pg.click('#popyes')
        g = ev('S.notes[0].prog[0].got'); m = ev("mixups().filter(x=>x.set).map(x=>x.q)"); add('My new?', 'Two'); return [asks, still, deck(), g, m, ev('S.notes[0].cards[0].own.map(x=>x.id)')] == [1, 4, ['What is the median?', 'My first?', 'What is the mode?', 'My new?'], {'m1': 1, '1': 2}, [B[1]], ['m1', 'm2']] or [asks, still, deck(), g, m]
    step('delete asks first, and the marks stay on the right cards', marks)
    def one():
        fresh()
        for _ in range(2): pg.locator('#card.back').count() or pg.click('#card'); pg.click('#edit'); pg.click('#del'); pg.click('#popyes')
        pg.locator('#card.back').count() or pg.click('#card'); pg.click('#edit'); return len(deck()) == 1 and pg.locator('#del').count() == 0 and 'the only card with an answer' in app()
    step('the last card with an answer stays', one)
    def reuse():
        fresh(); add('A?', 'One'); rate(0); rate(2); ev("nav('nrecall',{nt:0})"); rate(0); pg.click('#card'); pg.click('#edit'); pg.click('#del'); pg.click('#popyes'); add('B?', 'Two'); return ev("[S.notes[0].cards[0].own[0].id,S.notes[0].prog[0].got.m2===undefined&&S.notes[0].prog[0].got.m1===undefined,mixups().some(x=>x.q==='B?')].join()") == 'm2,true,false'
    step('a new card never takes the marks of a deleted one', reuse)
    def limits():
        fresh(); pg.click('#add'); pg.fill('#t', 'q' * 300); a = len(pg.input_value('#t')); n = pg.inner_text('#nt'); ev("document.querySelector('#a').focus()"); pg.keyboard.insert_text('a' * 300); b = len(pg.input_value('#a')); pg.fill('#pg', '99'); pg.click('#save'); err = 'from 1 to 8' in pg.inner_text('#pgerr') and ev(ON_SCREEN, '#pgerr') and len(deck()) == 3
        pg.fill('#pg', ''); ev("()=>{const s=S.notes[0];s.cards={0:{own:Array.from({length:20},(_,i)=>({id:'m'+(i+1),q:'Q'+i,a:'A',pg:0})),next:21}};delete s.prog[0].form;save();nav('nrecall',{nt:0})}"); row = fits(); pg.click('#add'); full = pg.locator('#save').count() == 0 and 'Twenty cards' in app() and pg.locator('#other').count() == 1
        return [a, n, b, err, row, full] == [200, '200 of 200', 160, True, True, True] or [a, n, b, err, row, full]
    step('limits: letters, page number, 20 cards', limits)
    def draft():
        fresh(); pg.click('#add'); pg.fill('#t', 'Half a question'); pg.reload(); a = pg.input_value('#t'); pg.click('#exit'); pg.click('#add'); return a == pg.input_value('#t') == 'Half a question'
    step('a half-written card is kept after a refresh', draft)
    def safe():
        fresh(); x = '<img src=x onerror="window.bad=1">'; add(x, x); add(x); ev("nav('nrecall',{nt:0})"); rate(0); pg.click('#card'); a = x in pg.inner_text('#card'); pg.click('#edit'); pg.click('#del'); b = x in pg.inner_text('#pop'); pg.click('#popno'); pg.click('#exit'); pg.click('[data-r="2"]'); ev("go('stuck')"); pg.click('#app [data-k] >> nth=0'); c = x in app(); return a and b and c and ev('window.bad===undefined')
    step('text from the student is shown as text', safe)
    def old():
        ev("()=>{S=fresh();N={};S.notes=JSON.parse(JSON.stringify([{id:'n1',name:'Old',theme:'',pages:[{n:1},{n:2}],topics:SAMPLE.slice(0,1),prog:{0:{got:{0:0,2:1},order:false,at:0,done:0}}}]));S.nid='n1';S.nt=0;save()}"); pg.reload(); ev("nav('notes',{nid:'n1',nt:0})"); a = ev("S.notes[0].prog[0].got['2']===1"); ev("nav('nrecall')"); ev('t=>{const q=S.notes[0].topics[0].recall[0];delete q.answer;render()}'); pg.click('#card'); return a and 'Mean: add all the values' in app() and '“' not in pg.inner_text('#card')
    step('old saved notes still open, with their marks', old)
    def reset():
        fresh(); add('A?', 'One'); rate(0); ev("go('map')"); open_settings(pg); pg.click('#reset'); pg.locator('#pop button').last.click(); return ev("deckOf(S.notes[0],0).length===4&&!Object.keys(S.notes[0].prog).length")
    step('Reset clears the marks and keeps the cards', reset)
    def no_room():
        fresh(); ev("()=>{const p=Storage.prototype;window.put=p.setItem;p.setItem=()=>{throw new Error('full')}}"); pg.click('#add'); told = "can’t be saved" in pg.inner_text('#pop'); pg.click('#popno'); write('A?', 'One'); ok = len(deck()) == 4; ev('()=>{Storage.prototype.setItem=window.put;lost=0}'); return told and ok
    step('browser full: the message shows and the card stays', no_room)
    def back():
        fresh(); pg.click('#add'); pg.go_back(); a = ev('S.step'); pg.go_forward(); b = ev('S.step'); ev("go('map')"); pg.go_back(); return [a, b, ev('S.step')] == ['nrecall', 'ncard', 'ncard']
    step('Back and Forward of the browser', back)
    def tabs():
        fresh(); add('A?', 'One'); rate(0); ev("()=>{const s=JSON.parse(localStorage.getItem(KEY));s.notes[0].cards[0].own=[];localStorage.setItem(KEY,JSON.stringify(s));sync()}"); return pg.inner_text('.fq') == B[1] and pg.inner_text('#count') == 'Card 2 of 3'
    step('a card deleted in another tab', tabs)
    step('no page errors', lambda: not errors or errors); pg.close()

def ask_bob(browser, size):
    """Ask Bob with fake replies. The page's fetch is replaced, so nothing is ever sent to Google."""
    pg = browser.new_page(viewport={'width': size[0], 'height': size[1]}, reduced_motion='reduce'); pg.set_default_timeout(10000)
    errors = []; pg.on('pageerror', lambda e: errors.append(str(e))); sent = []; fake = [None]
    def reply(src, body): sent.append(body); return fake[0]
    pg.expose_binding('fakeAsk', reply); pg.route(re.compile('^https?://'), lambda r: r.abort())
    pg.add_init_script("""window.fetch=async(url,o)=>{if(url!=='api/notes-ask')throw new TypeError('no');const f=await fakeAsk(JSON.parse(o.body));if(f==='cut')throw new TypeError('no');
      if(f==='wait')return new Promise((_,no)=>o.signal.addEventListener('abort',()=>no(new DOMException('x','AbortError'))));return new Response(JSON.stringify(f[1]),{status:f[0]})}""")
    pg.goto(URL); ev = pg.evaluate
    def step(name, f):
        try: r = f(); ok = r is True
        except Exception as e: r = f'{type(e).__name__} {str(e)[:300]}'; ok = False
        print(('PASS ' if ok else 'FAIL ') + f'[{size[0]}] ask bob: ' + name + ('' if ok else f' {r}'))
        if not ok: failed.append(name)
    def fresh(text="{1:'The mean page. Add all the values, then divide.',2:'The <b>median</b> page. Put them in order.'}", sample=False):
        ev("([x,sample])=>{S=fresh();N={};mapAt=0;job=null;lost=0;openSample();const s=S.notes[0];s.sample=sample;const T=eval('('+x+')');if(T!==undefined)s.pgText=T;S.nt=0;S.step='notes';N={study:true,m:0};save();again()}", [text, sample])
    A = lambda: ev("S.notes[0].ask&&S.notes[0].ask[0]"); paper = box = lambda: pg.inner_text('.fc')   # what the student sees
    fits = lambda main='.go': ev(ON_SCREEN, main) and ev("document.documentElement.scrollHeight<=innerHeight&&document.documentElement.scrollWidth<=innerWidth&&[...document.querySelectorAll('.fc .tca,.fc .tcp')].every(e=>e.scrollWidth<=e.clientWidth+1)")
    def ask(q, status=200, **body): fake[0] = (status, body); pg.fill('#t', q); pg.click('#askgo'); pg.wait_for_function('()=>!N.wait')
    good = dict(result='answer', answer='Put them in a line <i>first</i>.', quote='Put them in order.', page=2)

    def button():
        fresh(); a = fits('#askb'); pg.click('#askb'); b = fits('#askgo'); no = pg.inner_text('#askgo') == 'Write a question first'; pg.click('#askgo'); quiet = not sent and ev('document.activeElement.id') == 't'
        t = paper(); pg.fill('#t', 'x' * 250); long = ev('S.notes[0].ask[0].q.length'); pg.click('#exit'); back = ev('S.step') == 'notes' and pg.locator('#askb').count() == 1
        return [a, b, no, quiet, 'pages 1 and 2' in t, 'Google' in t, 'page 3' in t, long, back] == [True] * 7 + [200, True] or [a, b, no, quiet, t, long, back]
    step('the button, the empty question, what is sent, 200 letters, Back', button)
    def answer():
        fresh(); pg.click('#askb'); ask('What is a line?', **good); t = paper(); b = sent[-1]; ok = 'Put them in a line <i>first</i>.' in t and 'Page 2 of your notes' in t and '4 questions left' in box() and pg.locator('.tcb i').count() == 0
        shape = sorted(b) == ['own', 'pages', 'question'] and [p['n'] for p in b['pages']] == [1, 2] and len(b['own']) == 6 and all(sorted(o) == ['new_situation', 'question'] for o in b['own'])
        f = fits('#card'); pg.reload(); kept = 'What is a line?' in paper(); pg.click('#card'); card = [pg.input_value('#t'), pg.input_value('#a'), pg.input_value('#pg')]
        return [ok, shape, f, kept, A()['n'], card] == [True] * 4 + [1, ['What is a line?', '', '2']] or [t, shape, f, kept, A(), card]
    step('an answer, only the right things are sent, a refresh, Make it a card with an empty answer', answer)
    def draft():
        fresh(); ev("S.notes[0].prog[0]={got:{},order:false,at:0,done:0,form:{d:{new:{q:'<b>Old</b> card',a:'half',pg:''}}}}"); pg.click('#askb'); ask('What is a line?', **good); pg.click('#card'); a = '<b>Old</b> card' in pg.inner_text('#pop'); pg.click('#popno'); b = pg.input_value('#t') == '<b>Old</b> card' and pg.input_value('#a') == 'half'
        return a and b or [a, b]
    step('a half-written card is not lost', draft)
    def hint():
        fresh(); pg.click('#askb'); ask('Tell me the mean?', result='hint', about=0); t = paper(); h = ev('S.notes[0].topics[0].recall[0].hints[0]'); an = ev('S.notes[0].topics[0].recall[0].answer'); a = h in t and an not in t and fits('#rec') and pg.locator('#card').count() == 0
        pg.click('#more'); ask('The shoe shop?', result='hint', about=5); t = paper(); hs = ev('S.notes[0].topics[0].questions[2].hints'); b = not any(x in t for x in hs) and 'page 3' in t.lower() and pg.locator('#tea').count() == 1; pg.click('#tea')
        return [a, b, ev('S.step'), A()['n']] == [True, True, 'nteach', 2] or [a, b, t, A()]
    step('one of Bob\'s questions: a small hint, and only the page for the new situation', hint)
    def leak():
        fresh(); pg.click('#askb'); ask('How do I do both?', **{**good, 'answer': 'For the mean add them and divide. For the median sort them and take the middle.'}); t = paper()
        return 'one of my questions' in t and 'sort them' not in t or t
    step('an answer that gives a Teach Bob question away is not shown', leak)
    def none():
        fresh(); pg.click('#askb'); ask('Who found it?', result='none'); a = 'can’t find this' in paper() and pg.locator('#card').count() == 0 and fits('#more'); ev("S.notes[0].ask[0].n=4"); pg.click('#more'); one = '1 question left' in box(); ask('Again?', result='none'); b = '0 questions left' in box() and pg.locator('#more').count() == 0
        pg.click('#exit'); pg.click('#askb'); c = 'You asked 5 questions' in paper() and pg.locator('#t').count() == 0; ev("nav('map')"); ev("()=>{S.notes.forEach(s=>s.prog={})}"); left = A()['n']
        return [a, one, b, c, left] == [True] * 4 + [5] or [a, one, b, c, left]
    step('not in the notes, the fifth question, and no sixth', none)
    def trouble():
        fresh(); pg.click('#askb'); out = []
        for st, body, w in [(429, {'error': 'busy'}, 'Too many people'), (503, {'error': 'busy'}, 'Too many people'), (504, {'error': 'slow'}, 'too long'), (502, {'error': 'ai'}, 'went wrong'), (413, {}, 'went wrong'), (200, {'odd': 1}, 'went wrong')]:
            ask('Keep me?', st, **body); out.append(w in box() and 'does not count' in box() and pg.input_value('#t') == 'Keep me?' and A()['n'] == 0 and fits('#askgo'))
        fake[0] = 'cut'; pg.click('#askgo'); pg.wait_for_function('()=>!N.wait'); out.append('could not reach' in box() and A()['n'] == 0)
        for st, e, w in [(503, 'setup', 'not switched on'), (403, 'region', 'your country')]: ask('Keep me?', st, error=e); out.append(w in paper() and A()['n'] == 0); pg.click('#back2'); pg.click('#askb')
        return all(out) or out
    step('busy, slow, broken, no internet, no key, region: the question stays and does not count', trouble)
    def away():
        fresh(); pg.click('#askb'); fake[0] = 'wait'; pg.fill('#t', 'Slow one?'); pg.click('#askgo'); w = pg.is_disabled('#askgo') and 'looking' in box(); pg.click('#exit'); pg.wait_for_timeout(100); a = [ev('S.step'), A()['n'], ev('asking')]; pg.click('#askb'); return [w, a, pg.input_value('#t'), pg.inner_text('#askgo')] == [True, ['notes', 0, None], 'Slow one?', 'Ask Bob'] or [w, a]
    step('leaving while Bob looks does not count', away)
    def cannot():
        out = []; n = len(sent)
        for args, w in [(('undefined',), 'Upload these notes again'), (('1',), 'no room'), (('({})',), 'can’t look inside')]: fresh(*args); pg.click('#askb'); out.append(w in paper() and pg.locator('#t').count() == 0 and fits('.go'))
        fresh("{1:'Only this page has words.'}"); pg.click('#askb'); t = paper(); out.append('page 1 of' in t and 'no words from pages 2 and 3' in t); return all(out) and len(sent) == n or [out, t]
    step('older notes, full browser, photos', cannot)
    def sample():
        n = len(sent); fresh('undefined', True); pg.click('#askb'); q = pg.input_value('#t'); pg.click('#askgo'); pg.wait_for_function('()=>!N.wait&&S.notes[0].ask[0].n===1'); t = paper()
        return len(sent) == n and len(q) > 5 and 'of your notes says' in t or [q, t, len(sent) - n]
    step('sample notes: a ready question with a ready answer, and nothing is sent', sample)
    def big():
        ev("""()=>{S=fresh();N={};S.step='upload';openSample();const T=S.notes[0].topics;S.notes=[];S.step='upload';const c=document.createElement('canvas'),draw=async side=>{c.width=side;c.height=side/2;return c.toDataURL('image/jpeg')};
          c.width=170;c.height=85;const img=c.toDataURL('image/jpeg'),pages=[1,2,3,4,5,6,7,8].map(n=>({n,text:'The words of this page are here.',draw}));keepNotes(job={name:'New',pages,thumbs:pages.map(p=>({n:p.n,img})),topics:T})}""")
        i = ev('S.notes[0].id'); pg.wait_for_function('async i=>(await getBig(i,[8]))[8]', arg=i); ev("nav('notes',{nt:0});nav('nask')"); pg.wait_for_function("document.querySelector('.sl img').naturalWidth===1600"); note = ev("(()=>{const r=document.querySelector('.note2').getBoundingClientRect(),p=document.querySelector('.tca').getBoundingClientRect();return r.bottom<=p.bottom})()")
        pg.click('.sl[data-p="2"]'); pg.wait_for_function("document.querySelector('.sls').scrollTop>0"); at = ev("(()=>{const b=document.querySelector('.sls').getBoundingClientRect(),f=document.querySelector('[data-f=\"2\"]').getBoundingClientRect();return Math.abs(f.top-b.top)<20&&document.querySelectorAll('.sls figure').length===8})()"); pg.click('#popx'); small = ev("!JSON.stringify(S).includes(document.querySelector('.sl img').src)")
        ev("nav('notes',{nt:-1})"); pg.click('#edit'); pg.click('#e3'); pg.click('#popyes'); pg.wait_for_function('async i=>!Object.keys(await getBig(i,[1,2,3,4,5,6,7,8])).length', arg=i); return [note, at, small] == [True] * 3 or [note, at, small]
    step('large slides: sharp, a click opens all of them at that page, and they go away with the notes', big)
    def upload():
        ev("()=>{S=fresh();N={};S.step='upload';openSample();const t=S.notes[0].topics;S.notes=[];S.step='upload';job={name:'New',thumbs:[1,2,3,4].map(n=>({n})),topics:t.slice(0,1),pages:[{n:1,text:'One   page with real words on it'},{n:2,text:''},{n:3,text:'y'.repeat(9000)},{n:4,text:'This page is in no topic at all.'}]};keepNotes(job)}")
        T = ev('S.notes[0].pgText'); a = sorted(T) == ['1', '3'] and T['1'] == 'One page with real words on it' and len(T['3']) == 8000
        ev("()=>{const real=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(v.includes('real words'))throw new Error('full');real.call(this,k,v)};lost=0;save();window.L=lost;Storage.prototype.setItem=real}"); b = ev('L') == 0 and ev("JSON.parse(localStorage.getItem('remembered-v1')).notes[0].pgText") == 1
        return a and b or [a, b, sorted(T)]
    step('upload keeps the words of the topic pages; a full browser drops only them', upload)
    step('no page errors', lambda: not errors or errors); pg.close()


# every line from the middle of the map ends at its topic's box
JOINED = """()=>{const P=[...document.querySelectorAll('#mm svg.lines path')],B=[...document.querySelectorAll('#mm .me-main>.me-wrapper>.me-parent>.me-tpc')].map(e=>e.getBoundingClientRect());return P.length>0&&P.length===B.length&&P.every((p,i)=>{const e=p.getPointAtLength(p.getTotalLength()).matrixTransform(p.getScreenCTM()),r=B[i];return Math.min(Math.abs(e.x-r.left),Math.abs(e.x-r.right))<4&&e.y>r.top&&e.y<r.bottom})}"""


def mind_map(browser, size):
    """My Mind Map: add, edit, delete, undo, Bob's suggestion, hide, print. Only the map library comes from the internet, so this part needs a connection."""
    lib = 'https://cdn.jsdelivr.net/npm/mind-elixir@6.0.4/dist/'
    pg = browser.new_page(viewport={'width': size[0], 'height': size[1]}, reduced_motion='reduce'); pg.set_default_timeout(10000)
    errors = []; pg.on('pageerror', lambda e: errors.append(str(e))); offline = [False]; asked = []
    def net(r):
        asked.append(r.request.url); r.abort() if offline[0] or not r.request.url.startswith(lib) else r.continue_()
    pg.route(re.compile('^https?://'), net); pg.goto(URL); ev = pg.evaluate
    def step(name, f):
        try: r = f(); ok = r is True
        except Exception as e: r = f'{type(e).__name__} {str(e)[:300]}'; ok = False
        print(('PASS ' if ok else 'FAIL ') + f'[{size[0]}] mind map: ' + name + ('' if ok else f' {r}'))
        if not ok: failed.append(name)
    def ready(): pg.wait_for_function("()=>{const c=document.querySelector('#mm .map-container');return mind&&c&&c.style.opacity!=='0'&&c.querySelector('[role=button]')}"); pg.wait_for_timeout(50)
    def fresh(): ev("()=>{S=fresh();N={};mapAt=0;openSample();nav('nmap')}"); ready()
    at = lambda t: ev("t=>{const r=[...document.querySelectorAll('#mm .me-tpc')].find(e=>e.nodeObj.topic===t||e.nodeObj.id===t).getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2]}", t)
    def tap(t): pg.click('#mfit'); pg.mouse.click(*at(t)); pg.wait_for_timeout(40)
    def add(to, text): tap(to); pg.click('#madd'); pg.fill('#nm', text); pg.click('#nmok')
    tree = lambda: ev("()=>{const f=L=>L.map(b=>b.c.length?[b.x,f(b.c)]:b.x),m=mapOf(S.notes[0]);return{n:f(m.kids.n),0:f(m.kids[0]),1:f(m.kids[1]),2:f(m.kids[2])}}")
    drawn = lambda: ev("[...document.querySelectorAll('#mm .me-tpc')].map(e=>e.nodeObj.topic)"); say = lambda: pg.inner_text('.say'); on = lambda s: pg.is_enabled(s)
    T = ['Statistics week 3', 'Mean, median and mode', 'Outliers', 'Spread']
    fits = lambda: ev("document.documentElement.scrollHeight<=innerHeight&&document.documentElement.scrollWidth<=innerWidth&&[...document.querySelectorAll('.mbar button,.zoom button,.box button')].every(b=>{const r=b.getBoundingClientRect(),x=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return r.left>=0&&r.right<=innerWidth&&r.bottom<=innerHeight&&b.contains(x)})")

    def button():
        ev("()=>{S=fresh();N={};openSample();nav('notes',{nt:1})}"); seen = ev(ON_SCREEN, '#mymap') and ev(ON_SCREEN, '#next'); none = not any('mind-elixir' in u for u in asked); pg.click('#mymap'); ready(); d = drawn(); f = fits() and ev('N.pick') == 't1' and 'Add a branch' in say(); s = [on(x) for x in ('#medit', '#mdel', '#mundo', '#mhide')]; pg.click('#exit')
        return [seen, none, sorted(d), f, s, ev('S.step') == 'notes', ev('S.notes[0].map===undefined')] == [True, True, sorted(T), True, [False] * 4, True, True] or [seen, none, d, f, s]
    step('tab beside Topics, the picked topic is ready, only the names, the library loads only now, Back', button)
    def make():
        fresh(); ev('mind.clearSelection()'); pg.click('#madd'); tip = 'Pick a topic' in say() and pg.locator('#pop').count() == 0
        for t in ('t0', 't1', 't2', 'n'): add(t, 'on ' + t)
        add('on t0', 'deep'); add('on t0', 'deeper'); a = tree(); r = pg.inner_text('.say'); pg.reload(); ready(); return [tip, a, tree(), sorted(drawn()), fits()] == [True, {'n': ['on n'], '0': [['on t0', ['deep', 'deeper']]], '1': ['on t1'], '2': ['on t2']}, a, sorted(T + ['on n', 'on t0', 'deep', 'deeper', 'on t1', 'on t2']), True] or [tip, a, r]
    step('add to every topic, the name and a branch; kept after a refresh', make)
    def edit():
        tap('t1'); locked = on('#medit'), on('#mdel'); tap('deep'); own = on('#medit'), on('#mdel'); pg.click('#medit'); v = pg.input_value('#nm'), pg.locator('#askbob').count(); pg.fill('#nm', 'new words'); pg.keyboard.press('Enter'); a = tree()['0']
        tap('on t0'); pg.click('#mdel'); b = tree()['0'], 'Undo' in say(); pg.click('#mundo'); c = tree()['0']; pg.click('#mundo'); d = tree()['0'], on('#mundo'); return [locked, own, v, a, b, c, d] == [(False, False), (True, True), ('deep', 0), [['on t0', ['new words', 'deeper']]], ([], True), [['on t0', ['new words', 'deeper']]], ([['on t0', ['deep', 'deeper']]], False)] or [locked, own, v, a, b, c, d]
    step('edit, delete with its branches, undo twice; topic names are locked', edit)
    def bob():
        fresh(); tap('n'); pg.click('#madd'); none = pg.locator('#askbob').count(); pg.click('#popno'); tap('t1'); pg.click('#madd'); vis = ev(ON_SCREEN, '#askbob'); pg.click('#askbob'); l = pg.locator('#pop [data-b]').count(); back = ev(ON_SCREEN, '#popno') and ev("document.querySelector('#popno').getBoundingClientRect().top>=document.querySelector('.blist').getBoundingClientRect().bottom+3"); pg.click('[data-b="0"]'); v = pg.input_value('#nm'), 'From page 4' in pg.inner_text('#pop'), ev(ON_SCREEN, '#nmok')
        pg.click('#popno'); pg.click('[data-b="0"]'); pg.fill('#nm', 'Far away value'); pg.click('#nmok'); a = tree()['1'], pg.inner_text('#mm .tags'); clean = ev("!S.notes[0].prog[1]||!S.notes[0].prog[1].done&&!Object.keys(S.notes[0].prog[1].got||{}).length")
        for _ in range(2): tap('t1'); pg.click('#madd'); pg.click('#askbob'); pg.click('[data-b="0"]'); pg.click('#nmok')
        pg.click('#madd'); pg.click('#askbob'); end = 'That is all I have' in pg.inner_text('#pop'); pg.click('#popno'); pg.click('#popno')
        return [none, vis, l, back, v, a, clean, end] == [0, True, 3, True, ('A value far away from the other values.', True, True), ([['What is an outlier?', ['Far away value']]], 'Bob, page 4'), True, True] or [none, vis, l, back, v, a, clean, end]
    step('Ask for Bob’s suggestion: list, page, change the words, label, nothing left', bob)
    def study():
        add('t0', 'mine'); before = ev('JSON.stringify(S.notes[0].map)'); pg.click('#mhide'); ready(); d = drawn(); edits = pg.locator('#madd,#medit,#mdel,#mundo').count(); hid = [d.count('?'), 'mine' in d, 'What is an outlier?' in d, 'Far away value' in d]; f = fits() and ev(JOINED)
        i = ev("mapOf(S.notes[0]).kids[0][0].id"); tap(i); pg.wait_for_timeout(80); one = 'mine' in drawn() and ev("""i=>{const e=[...document.querySelectorAll('#mm .me-tpc')].find(e=>e.nodeObj.id===i).getBoundingClientRect(),w=document.querySelector('#mm').getBoundingClientRect();return e.left>=w.left&&e.right<=w.right&&e.top>=w.top&&e.bottom<=w.bottom}""", i); tap(i); pg.wait_for_timeout(80); again = 'mine' in drawn(); tap(i); pg.wait_for_timeout(80); same = ev('JSON.stringify(S.notes[0].map)') == before; pg.click('#mhide'); ready(); back = '?' not in drawn()
        return [edits, hid, f, one, again, same, back] == [0, [4, False, True, False], True, True, False, True, True] or [edits, hid, f, one, again, same, back]
    step('Hide my branches: "?" and back, questions stay, the saved map never changes', study)
    def pdf():
        ev("()=>{window.print=()=>{window.printed=[...document.querySelectorAll('#print .me-tpc')].map(e=>e.textContent)}}"); pg.click('#mhide'); ready(); pg.click('#pdf'); t = 'Save as PDF' in pg.inner_text('#pop'); pg.click('#popyes'); pg.wait_for_function('()=>window.printed'); all_ = ev("printed.some(x=>x.includes('mine'))&&!printed.some(x=>x.trim()==='?')"); title = ev('document.title')
        pg.emulate_media(media='print'); only = ev("[...document.body.children].filter(e=>getComputedStyle(e).display!=='none').map(e=>e.id).join()"); w = ev("(()=>{const a=document.querySelector('#pmap').getBoundingClientRect();return[...document.querySelectorAll('#print .me-tpc')].every(e=>{const r=e.getBoundingClientRect();return r.left>=a.left-1&&r.right<=a.right+1&&r.top>=a.top-1&&r.bottom<=a.bottom+1})})()")
        pages = 1
        if args.browser == 'chromium': d = pg.pdf(prefer_css_page_size=True); pages = len(re.findall(rb'/Type\s*/Page\b(?!s)', d)); w = w and b'841.9' in d
        pg.emulate_media(media='screen'); ev("nav('notes')"); return [t, all_, title, only, w, pages, pg.locator('#print').count(), ev('document.title') != title] == [True, True, 'My Mind Map, Statistics week 3', 'print', True, 1, 0, True] or [t, all_, title, only, w, pages]
    step('Save as PDF: only the map, one A4 page sideways, nothing hidden', pdf)
    def drag():
        fresh(); add('t0', 'move me'); add('t1', 'other'); pg.click('#mfit'); a = at('move me'); b = at('other')
        def go(x, y): pg.mouse.move(*x); pg.mouse.down(); pg.mouse.move(x[0] + 8, x[1] + 4, steps=3); pg.mouse.move(*y, steps=15); pg.wait_for_timeout(100); pg.mouse.up(); pg.wait_for_timeout(100)
        go(a, b)
        if ev('phone()'): return tree()['0'] == ['move me'] or tree()
        c = tree(); lock = at('t2'); go(lock, at('t1')); d = tree(); t = ev("[...document.querySelectorAll('#mm .me-tpc')].find(e=>e.nodeObj.id==='t2').nodeObj.parent.id"); pg.click('#mundo'); return [c['0'], c['1'], d == c, t, tree()['0']] == [[], [['other', ['move me']]], True, 'n', ['move me']] or [c, d, t, tree()]
    step('dragging: moves a branch on a computer, not a topic; off on a phone', drag)
    def many():
        fresh(); ev("()=>{const s=S.notes[0],k={};let n=1;for(const t of [0,1,2])k[t]=Array.from({length:39},()=>({id:'b'+n++,x:'A branch with quite a few words in it',c:[]}));k.n=[{id:'b'+n++,x:'last',c:[]}];s.map={kids:k,next:n};save();again()}"); ready(); pg.click('#mfit'); f = fits(); ev("()=>{const m=mapOf(S.notes[0]);S.notes[0].map=m}"); tap('t1'); pg.click('#madd'); return f and pg.locator('#pop').count() == 0 and 'Delete a branch' in say()
    step('a very big map: still fits, and stops at the limit', many)
    def safe():
        fresh(); x = '<img src=x onerror="window.bad=1">'; add('t0', x); tap('b1'); pg.click('#madd'); a = x in pg.inner_text('#pop'); pg.click('#popno'); pg.click('#medit'); b = pg.input_value('#nm') == x; pg.click('#popno'); add('t0', 'y' * 300); ev("()=>{S.notes[0].name='<b>N</b>';save();again()}"); ready(); pg.click('#pdf'); pg.click('#popyes'); pg.wait_for_function("()=>document.querySelector('#print .me-tpc')")
        return [a, b, x in drawn(), len(ev('S.notes[0].map.kids[0][1].x')), '<b>N</b>' in ev("document.querySelector('#print h1').textContent"), ev('window.bad===undefined')] == [True, True, True, 80, True, True]
    step('text from the student is shown as text, 80 letters', safe)
    def old():
        bad = [None, 7, 'x', {'kids': 5}, {'kids': {'0': [None, {'id': 'b1'}, {'id': 'x"y', 'x': 'no'}, {'id': 'b2', 'x': 'good', 'c': 'no'}]}}]
        for m in bad: ev("m=>{S=fresh();N={};openSample();S.notes[0].map=m;save();nav('nmap')}", m); ready()
        t = tree()['0']; add('t0', 'new'); return [t, tree()['0']] == [['good'], ['good', 'new']] or [t, tree()]
    step('old notes and a damaged map still open', old)
    def reset():
        ev("go('map')"); open_settings(pg); pg.click('#reset'); pg.locator('#pop button').last.click(); return ev("mapOf(S.notes[0]).kids[0].length===2")
    step('Reset keeps the map', reset)
    def no_room():
        fresh(); ev("()=>{const p=Storage.prototype;window.put=p.setItem;p.setItem=()=>{throw new Error('full')}}"); add('t0', 'kept'); told = "can’t be saved" in pg.inner_text('#pop'); pg.click('#popno'); add('t0', 'two'); ok = tree()['0'] == ['kept', 'two']; ev('()=>{Storage.prototype.setItem=window.put;lost=0}'); return told and ok
    step('browser full: the message shows and the branch stays', no_room)
    def keys():
        fresh(); ev("[...document.querySelectorAll('#mm .me-tpc')].find(e=>e.nodeObj.id==='t2').focus()"); pg.keyboard.press('Enter'); pg.focus('#madd'); pg.keyboard.press('Enter'); pg.keyboard.type('typed'); pg.keyboard.press('Enter'); return tree()['2'] == ['typed'] and ev("document.activeElement.id==='madd'") or [tree(), ev('document.activeElement.id')]
    step('works with the keyboard', keys)
    def back():
        fresh(); pg.go_back(); a = ev('S.step'); pg.go_forward(); ready(); b = ev('S.step'); return [a, b] == ['notes', 'nmap']
    step('Back and Forward of the browser', back)
    def no_net():
        offline[0] = True; ev("()=>{S=fresh();N={};openSample();S.notes[0].map={kids:{0:[{id:'b1',x:'safe',c:[]}]},next:2};save()}"); pg.reload(); pg.click('#tut') if pg.is_visible('#tut') and False else None; ev("nav('nmap')"); pg.wait_for_selector('#retry'); a = 'can’t open right now' in pg.inner_text('#app') and pg.is_visible('#exit') and fits(); offline[0] = False; pg.click('#retry'); ready(); b = 'safe' in drawn(); pg.click('#exit'); return a and b and ev('S.step') == 'notes' or [a, b]
    step('no internet: a kind message, Back, and Try again works', no_net)
    step('no page errors', lambda: not errors or errors); pg.close()

def palace(browser, size):
    """Bob's memory palace: the hall, the rooms, the doors, putting cards on things, the walk, and old saved notes."""
    pg = browser.new_page(viewport={'width': size[0], 'height': size[1]}, reduced_motion='reduce'); pg.set_default_timeout(10000)
    errors = []; pg.on('pageerror', lambda e: errors.append(str(e))); pg.route(re.compile('^https?://'), lambda r: r.abort()); pg.goto(URL); ev = pg.evaluate; c = pg.click
    def step(name, f):
        try: r = f(); ok = r is True
        except Exception as e: r = f'{type(e).__name__} {str(e)[:300]}'; ok = False
        print(('PASS ' if ok else 'FAIL ') + f'[{size[0]}] palace: ' + name + ('' if ok else f' {r}'))
        if not ok: failed.append(name)
    def room(n=0, more=''): ev("([n,more])=>{S=fresh();N={};job=null;lost=0;openSample();(0,eval)(more);nav('nroom',{nt:n})}", [n, more])
    paper = lambda: pg.inner_text('.in'); box = lambda: pg.inner_text('.box'); h1 = lambda: pg.inner_text('.in h1'); pal = lambda n=0: ev("n=>S.notes[0].pal&&S.notes[0].pal[n]", n)
    fits = lambda main='.go': ev(ON_SCREEN, main) and ev("()=>document.documentElement.scrollHeight<=innerHeight&&document.documentElement.scrollWidth<=innerWidth&&document.querySelector('.paper .in').scrollWidth<=document.querySelector('.paper .in').clientWidth+1")
    def put(story='a strange story', k=0): pg.click(f'[data-c="{k}"]'); pg.fill('#t', story); pg.click('#next')
    TWO = "S.notes[0].pal={0:{0:{c:0,w:'one'},2:{c:1,w:'two'}}}"
    AREA = "s=>{const r=document.querySelector(s).getBoundingClientRect();return[r.left,r.top,r.right,r.bottom]}"

    def inside():
        out = []
        for st in ['', 'S.explain=S.apply=true', 'S.explain=true']:
            ev("x=>{S=fresh();N={};(0,eval)(x);go('house')}", st); a, p, b = ev(AREA, '#inside'), ev(AREA, '.paper'), ev(AREA, '.box')
            out.append(ev(ON_SCREEN, '#inside') and a[2] <= p[0] + 1 and a[3] <= b[1] + 4 and a[2] - a[0] >= 44 and a[3] - a[1] >= 38 and pg.locator('#inside').count() == 1 and fits())
        c('#inside'); return out + [h1()] == [True] * 3 + ['Memory palace'] or out
    step('Go inside is beside the house, between the island and the paper, and opens the hall', inside)
    def press2(sel): bx = pg.locator(sel).bounding_box(); pg.mouse.dblclick(bx['x'] + bx['width'] / 2, bx['y'] + bx['height'] / 2)
    MANY = "for(let i=1;i<9;i++)S.notes.push({...JSON.parse(JSON.stringify(S.notes[0])),id:'n'+i,name:i===4?'<img src=x onerror=alert(1)> a very long name of a set of notes':'Notes '+i})"
    names = lambda: pg.locator('.hdoor').all_inner_texts()
    def empty():
        ev("()=>{S=fresh();N={};go('nhall')}"); a = [names(), fits(), pg.locator('#app #tomap').count(), pg.is_enabled('#next')]; c('#next'); b = [ev('S.step'), h1(), 'in Data Wrangling' in paper()]; ev("go('nhall')"); c('[data-o="1"]'); d = [ev('S.step'), 'in Plants' in paper()]; ev("go('nhall')"); c('#out')
        return [a, b, d, ev('S.step')] == [[['Data Wrangling', 'Plants'], True, 0, True], ['nroom', 'Bedroom', True], ['nroom', True], 'house'] or [a, b, d]
    step('a new student: both demo doors open their own rooms at once', empty)
    def stays():
        """Press every button of the palace, again and again: only Back outside, Back in the browser and the tabs at the top lead out."""
        import random; R = random.Random(7); bad = set(); seen = set(); room(0, TWO); ev("go('nhall')")
        for n in range(260):
            L = ev("()=>[...document.querySelectorAll('#app button:not(:disabled),#pop button')].filter(b=>b.offsetParent&&b.id!=='out'||b.closest('#pop')||b.id==='out'&&S.step!=='nhall').map((b,i)=>{b.dataset.z=i;return b.innerText})")
            if pg.locator('#t').count() and R.random() < .6: ev("()=>{for(const i of ['t','a'])if($(i)){$(i).value='some words';$(i).oninput()}}")
            k = R.randrange(len(L)); was = ev('S.step'); ev("k=>document.querySelector(`[data-z=\"${k}\"]`)?.click()", k); s = ev('S.step'); seen.add(s)
            if s not in ('nhall', 'nroom') and not (s == 'ncard' and ev("document.querySelector('main').className.startsWith('sc-pal')&&$('navHouse').getAttribute('aria-current')==='page'")): bad.add((was, L[k], s)); ev("go('nhall')")
            ev("()=>document.querySelectorAll('[data-z]').forEach(b=>delete b.dataset.z)")
        return not bad and seen == {'nhall', 'nroom', 'ncard'} or [bad, seen]
    step('no button inside the palace leads to the cases, the notes or Teach Bob', stays)
    def hall():
        room(0, MANY); ev("go('nhall')"); a = [len(names()), names()[4].startswith('<img src=x'), fits(), pg.is_visible('#hr'), pg.is_visible('#hl'), ev(ON_SCREEN, '#hr'), 'more doors' in pg.inner_text('#hr')]
        for _ in range(9):
            if not pg.is_visible('#hr'): break
            c('#hr'); pg.wait_for_timeout(60)
        b = [ev(ON_SCREEN, '[data-o="10"]'), pg.is_visible('#hr'), pg.is_visible('#hl')]; c('[data-s="8"]'); d = [ev(ON_SCREEN, '[data-o="8"]'), pg.locator('.hdoor.on').inner_text()]; c('#next'); e = ev('S.nid'); ev("go('nhall')"); g = ev(ON_SCREEN, '.hdoor.on'); c('.hdoor.on')
        return [a, b, d, e, g, ev('S.nid')] == [[11, True, True, True, False, True, True], [True, False, True], [True, 'Notes 8'], 'n8', True, 'n8'] or [a, b, d, e, g]
    step('many notes: the wall slides with the arrows, and every door can be reached', hall)
    def slide():
        room(0, MANY); ev("go('nhall')"); bx = pg.locator('#wall').bounding_box(); x, y = bx['x'] + bx['width'] * .7, bx['y'] + bx['height'] * .6; at = lambda: ev("$('wall').scrollLeft")
        pg.mouse.move(x, y); pg.mouse.down(); pg.mouse.move(x - 60, y, steps=4); pg.mouse.move(x - 120, y, steps=4); pg.mouse.up(); a = [at() > 100, ev('S.step')]; pg.mouse.wheel(0, 300); pg.wait_for_timeout(120); b = at() > 350
        pg.locator('[data-o="10"]').focus(); d = ev(ON_SCREEN, '[data-o="10"]'); pg.keyboard.press('Enter'); e = [ev('S.step'), ev('S.nid')]; return [a, b, d, e] == [[True, 'nhall'], True, True, ['nroom', 'plants']] or [a, b, d, e, at()]
    step('the wall slides with the mouse, the wheel and the keyboard, and a drag opens no door', slide)
    def few():
        room(); ev("go('nhall')"); return [len(names()), pg.is_visible('#hr'), pg.is_visible('#hl')] == [3, False, False]
    step('three doors fit on the wall: no arrows', few)
    def removed():
        room(0, "S.notes[0].pal={0:{0:{c:0,w:'secret story'}}};S.notes.push({...JSON.parse(JSON.stringify(S.notes[0])),id:'b',name:'Second'})"); ev("go('nhall')"); a = names(); ev("openSet(S.notes[0])"); c('#del'); c('#popyes'); ev("go('nhall')"); b = names(); d = ev("JSON.stringify(S).split('secret story').length-1"); pg.reload(); e = names()
        ev("openSet(S.notes[0])"); c('#del'); c('#popyes'); ev("go('nhall')"); f = names(); pg.go_back(); pg.go_back(); pg.go_back(); return [a[1], b, d, e, f, 'secret' in ev("localStorage.getItem(KEY)")] == ['Second', ['Second', 'Data Wrangling', 'Plants'], 1, ['Second', 'Data Wrangling', 'Plants'], ['Data Wrangling', 'Plants'], False] or [a, b, d, e, f]
    step('remove notes: the door, its rooms and its stories are gone', removed)
    def demo(id, solve, titles):
        def f():
            ev("([id,x])=>{S=fresh();N={};(0,eval)(x);save();go('nhall')}", [id, solve]); roof = ev('hz()'); before = ev("JSON.stringify([S.pre,S.log,S.pl||0,S.explain])"); pg.locator('.hdoor', has_text=titles[0]).click(); out = []
            for n in range(3):
                cards = ev('noteSet().topics[S.nt].recall.length'); ok = ev("noteSet().topics[S.nt].recall.every(x=>x.question&&x.answer&&!/undefined/.test(x.question+x.answer))")
                for k in range(cards): c('#addc' if k else '#next'); ok = ok and pg.locator('#own').count() == 0 and fits(); put()
                ok = ok and pg.locator('#addc').count() == 0; c('#next'); [(c('#next'), c('#yes')) for _ in range(cards)]; ok = ok and h1() == f'You remembered {cards} of {cards}!' and fits(); out.append(ok); c('#door')
            total = ev("DEMOS[%r].topics.reduce((a,x)=>a+x.recall.length,0)" % id); a = f'3 rooms, {total} of {total} cards remembered' in paper(); pg.reload(); b = f'{total} of {total}' in paper(); raw = ev("JSON.stringify(JSON.parse(localStorage.getItem(KEY)).demos)")
            pg.locator('.hdoor', has_text=titles[0]).click(); c('[data-p="4"]'); d = 'have a place' in paper() and fits(); c('#next'); e = h1()
            same = before == ev("JSON.stringify([S.pre,S.log,S.pl||0,S.explain])") and roof == ev('hz()') and ev('S.notes||[]').__len__() == 0
            ev("go('map')"); open_settings(pg); c('#reset'); c('#popyes'); ev("go('nhall')"); shut = pg.locator('.hdoor').count(); g = ev("Object.values(S.demos[%r].pal).flatMap(m=>Object.values(m)).every(x=>x.w&&!x.g)" % id)
            return out + [a, b, 'recall' not in raw, d, e, same, shut, g] == [True] * 3 + [True, True, True, True, 'Living room', True, 2, True] or out + [a, b, raw[:80], d, e, same, shut, g]
        return f
    step('Data Wrangling has a door and 3 rooms, with cards from the case', demo('case', '', ['Data Wrangling']))
    step('Plants has a door and 3 rooms, with cards from the case', demo('plants', '', ['Plants']))
    def twice():
        room(0, TWO); press2('#next'); a = 'The question' in paper(); press2('#next'); b = ['The answer' in paper(), pal()['0'].get('g')]; pg.wait_for_timeout(600); press2('#notyet'); d = 'Place 2 of 2' in paper()
        room(); press2('#door'); e = h1(); room(); c('#next'); press2('[data-c="0"]'); pg.fill('#t', 'x'); press2('#next'); return [a, b, d, e, h1()] == [True, [True, None], True, 'Kitchen', 'Bedroom'] or [a, b, d, e, h1()]
    step('a double click is one press', twice)
    def fresh_tick():
        room(0, TWO); c('#next'); [(c('#next'), c('#yes')) for _ in range(2)]; a = pg.locator('.mk.ok').count(); ev("()=>{S.notes[0].cards={0:{own:[],next:1,edit:{0:{q:'What is the mean?',a:'A new answer'}},gone:[]}};save();nav('nroom')}"); b = [pg.locator('.mk.ok').count(), 'pal-next' in pg.get_attribute('.pdoor img', 'src')]; c('#next'); c('#next'); c('#yes'); return [a, b, ev("placesOf(S.notes[0],0)[0].g")] == [2, [1, True], True] or [a, b]
    step('change an answer in Recall: the old tick goes', fresh_tick)
    def place():
        room(0, TWO); c('[data-p="4"]'); c('#own'); pg.fill('#t', 'Q'); pg.fill('#a', 'A'); c('#save'); a = [h1(), pg.locator('#t').count(), 'Q' in paper()]; c('#other'); c('[data-p="3"]'); c('#own'); c('#other'); return [a, h1()] == [['Put a card in the slippers', 1, True], 'Put a card in the wardrobe'] or [a, h1()]
    step('my own card comes back to the place I clicked, ready for its story', place)
    def drafts():
        room(); c('[data-p="0"]'); c('[data-c="0"]'); pg.fill('#t', 'bed story'); c('#other'); c('[data-p="1"]'); c('[data-c="1"]'); pg.fill('#t', 'lamp story'); c('#other'); c('[data-p="0"]'); a = pg.input_value('#t'); c('#next'); c('[data-p="1"]'); return [a, pg.input_value('#t')] == ['bed story', 'lamp story']
    step('two stories that are not finished both stay', drafts)
    def tabs():
        room(0, "S.notes[0].pal={0:{0:{c:0,w:'1'},1:{c:1,w:'2'},2:{c:2,w:'3'}}}"); c('#next'); c('#next'); c('#yes'); ev("()=>{const x=JSON.parse(localStorage.getItem(KEY));delete x.notes[0].pal[0][0];localStorage.setItem(KEY,JSON.stringify(x));sync()}"); a = 'Place 1 of 2' in paper(); [(c('#next'), c('#yes')) for _ in range(2)]; return [a, h1()] == [True, 'You remembered 2 of 2!'] or [a, h1()]
    step('another tab takes a card out during the walk: the score is right', tabs)
    def goon():
        room(0, TWO); c('#next'); c('#next'); c('#yes'); a = h1(); pg.reload(); b = [h1(), 'Place 2 of 2' in paper()]; ev("go('map')"); pg.go_back(); d = h1(); c('#next'); c('#yes'); e = h1(); pg.reload(); f = h1(); c('#next'); c('#other'); pg.reload(); return [a, b, d, e, f, h1()] == ['What is at the window?', ['What is at the window?', True], 'What is at the window?', 'You remembered 2 of 2!', 'Bedroom', 'Bedroom'] or [a, b, d, e, f, h1()]
    step('refresh or Back during a walk: it goes on at the same card', goon)
    def longword():
        room(0, "S.notes[0].topics=JSON.parse(JSON.stringify(S.notes[0].topics));S.notes[0].name='N'.repeat(40);S.notes[0].topics[0].name='T'.repeat(90);" + TWO); a = fits(); c('#next'); [(c('#next'), c('#yes')) for _ in range(2)]; return [a, fits()] == [True, True]
    step('a very long word stays on the paper', longword)
    def doors():
        room(); L = []
        for n in range(3): L.append([h1(), pg.locator('.pdoor .sign').inner_text().split('\n')[-1].strip(), ev(ON_SCREEN, '#door'), fits()]); c('#door')
        return L + [h1()] == [['Bedroom', 'Kitchen', True, True], ['Kitchen', 'Living room', True, True], ['Living room', 'To the hall', True, True], 'Memory palace'] or L
    step('the yellow door leads to the next room, the last door to the hall', doors)
    def many():
        room(3, "while(S.notes[0].topics.length<8)S.notes[0].topics.push(S.notes[0].topics[0])"); a = [h1(), pg.locator('.sign').inner_text()]; c('#door'); b = h1(); c('#prev'); d = h1(); ev("go('nhall')"); c('#next'); return 'Bedroom 2' in a[1] and [a[0], b, d, h1()] == ['Garden', 'Bedroom 2', 'Garden', 'Garden'] or [a, b, d]
    step('8 topics: the rooms start again, and the hall door opens the last room you were in', many)
    def tap():
        room(1, "S.notes[0].pal={1:{0:{c:0,w:'x'}}}"); a = ev(AREA, '#door'); n = pg.locator('button.mk').count(); hit = [ev("s=>{const e=document.querySelector(s),r=e.getBoundingClientRect(),x=(r.left+r.right)/2,y=(r.top+r.bottom)/2;return [[0,0],[0,-19],[-19,0],[0,19]].every(([a,b])=>document.elementFromPoint(x+a,y+b)===e)}", f'[data-p="{k}"]') for k in range(5)]
        return a[2] - a[0] >= 44 and a[3] - a[1] >= 100 and hit == [True] * 5 and n == 5 or [a, hit, n]
    step('the door and all 5 places are big enough to tap', tap)
    def first():
        room(); a = 'Put in a card' in box(); c('#next'); b = [pg.is_disabled('#next'), fits()]; c('[data-c="1"]'); d = [fits('#next'), pg.get_attribute('#next', 'class')]; c('#next'); e = pal()
        pg.fill('#t', ' a <b>line</b> of\n turtles '); f = pg.get_attribute('#next', 'class'); c('#next'); return a and b == [True, True] and d == [True, 'go no'] and not e and f == 'go' and pal() == {'0': {'c': 1, 'w': 'a <b>line</b> of turtles'}} and '1 card is in this room' in paper() and 'Start the walk' in box() or [a, b, d, e, f, pal()]
    step('put a card on the bed: it needs a story, and the story is saved as text', first)
    def draft():
        room(); c('#next'); c('[data-c="0"]'); pg.fill('#t', 'half a sto'); pg.reload(); a = h1(); c('#next'); return a == 'Bedroom' and pg.input_value('#t') == 'half a sto'
    step('refresh while writing: the story is still there', draft)
    def change():
        room(0, TWO); c('[data-p="2"]'); a = [pg.input_value('#t'), h1(), fits()]; pg.fill('#t', 'new'); c('#other'); b = pal()['2']['w']; c('[data-p="2"]'); d = pg.input_value('#t'); pg.fill('#t', 'new'); c('#next'); e = pal()['2']['w']
        c('[data-p="0"]'); c('#out'); c('#popyes'); return [a, b, d, e, list(pal()), ev('deckOf(S.notes[0],0).length')] == [['two', 'The card at the window', True], 'two', 'two', 'new', ['2'], 3] or [a, b, d, e, pal()]
    step('change a story, change nothing, and take a card out: Recall keeps the card', change)
    def full():
        room(); c('#next'); put(); [(c('#addc'), put()) for _ in range(2)]; c('#addc'); a = 'All the cards' in paper(); c('#own'); b = 'Back to the room' in paper(); pg.fill('#t', 'My question'); pg.fill('#a', 'My answer'); c('#save'); d = [h1(), pg.locator('#t').count(), 'My question' in paper(), fits()]; pg.fill('#t', 'my own story'); c('#next')
        c('[data-p="4"]'); c('#own'); c('#other'); e = h1(); return [a, b, d, e, pal()['3']['c']] == [True, True, ['Put a card in the wardrobe', 1, True, True], 'Put a card in the slippers', 'm1'] or [a, b, d, e, pal()]
    step('all cards have a place: write my own card, and it comes back to the room', full)
    def walk():
        room(0, TWO); c('#next'); a = [h1(), 'one' in paper(), ev('deckOf(S.notes[0],0)[0].answer') in paper(), pg.locator('button.mk').count(), pg.locator('.mk').count(), fits()]; c('#tale'); b = 'one' in paper(); c('#next'); d = [ev('deckOf(S.notes[0],0)[0].answer') in paper(), fits('#notyet'), fits()]
        c('#notyet'); c('#next'); c('#yes'); e = 'One more time' in paper(); c('#next'); c('#yes'); f = [h1(), 'pal-open' in pg.get_attribute('.pdoor img', 'src'), fits()]; pg.reload(); g = [pg.locator('.mk.ok').count(), 'pal-open' in pg.get_attribute('.pdoor img', 'src')]; ev("go('nhall')")
        return [a, b, d, e, f, g, '2 of 2 cards remembered' in paper()] == [['What is in the bed?', False, False, 0, 2, True], True, [True, True, True], True, ['You remembered 2 of 2!', True, True], [2, True], True] or [a, b, d, e, f, g]
    step('the walk hides the answer, asks a missed card again, opens the door and keeps the ticks', walk)
    def miss():
        room(0, TWO); c('#next'); [(c('#next'), c('#notyet')) for _ in range(4)]; a = [h1(), pg.locator('.mk.ok').count()]; c('#walk'); b = h1(); c('#other'); d = [h1(), 'pal-next' in pg.get_attribute('.pdoor img', 'src')]; c('#next'); c('#door'); return [a, b, d, h1()] == [['You remembered 0 of 2', 0], 'What is in the bed?', ['Bedroom', True], 'Kitchen'] or [a, b, d]
    step('a card missed twice ends the walk, and the door works at any time', miss)
    def gone():
        room(0, "S.notes[0].cards={0:{own:[{id:'m1',q:'Mine',a:'yes'}],next:2}};S.notes[0].pal={0:{0:{c:'m1',w:'x'},1:{c:2,w:'y'}}}"); a = '2 cards are' in paper(); ev("()=>{S.notes[0].cards[0].own=[];again()}"); b = '1 card is' in paper(); c('[data-p="0"]'); return [a, b, h1()] == [True, True, 'Put a card in the bed']
    step('a card deleted in Recall leaves its place empty', gone)
    def ways():
        ev("()=>{S=fresh();N={};openSample();S.nt=1;study()}"); a = pg.locator('[data-m]').count(); c('#toroom'); b = [h1(), pg.locator('#ways').count()]; c('#hall'); d = h1(); pg.go_back(); pg.go_back(); return [a, b, d, h1()] == [3, ['Kitchen', 0], 'Memory palace', 'How do you want to study?'] or [a, b, d, h1()]
    step('from “How do you want to study?” straight to the room, then the links stay in the palace', ways)
    def reset():
        room(0, "S.notes[0].pal={0:{0:{c:0,w:'keep',g:wordsKey(deckOf(S.notes[0],0)[0])}}};S.explain=S.apply=true"); a = ev('hz()'); ev("go('map')"); open_settings(pg); c('#reset'); c('#popyes'); return [a, pal()] == ['f', {'0': {'c': 0, 'w': 'keep'}}] or [a, pal()]
    step('Reset keeps the cards and stories, and takes the ticks away', reset)
    def roof():
        room(0, TWO); a = ev('hz()'); c('#next'); [(c('#next'), c('#yes')) for _ in range(2)]; return [a, ev('hz()'), ev('!!progOf(S.notes[0],0).done')] == ['b', 'b', False]
    step("a walk does not repair Bob's roof", roof)
    def help_():
        room(); c('#tut'); a = pg.locator('#pop').inner_text(); return 'A memory room' in a and 'yellow door' in a
    step('the Tutorial button explains the room', help_)
    step('no page errors', lambda: not errors or errors); pg.close()

def map_moves(browser, size, motion):
    """From the story to the map the camera flies back to Bob's island. With less motion there is no flight. After it nothing is left behind."""
    pg = browser.new_page(viewport={'width': size[0], 'height': size[1]}, reduced_motion=motion); pg.set_default_timeout(10000)
    errors = []; pg.on('pageerror', lambda e: errors.append(str(e))); pg.route(re.compile('^https://'), lambda r: r.abort()); pg.goto(URL); ev = pg.evaluate
    def check(name, ok):
        name = f'[{size[0]}{", less motion" if motion == "reduce" else ""}] map: {name}'; print(('PASS ' if ok else 'FAIL ') + name)
        if not ok: failed.append(name)
    pg.fill('#user', 'Kim'); pg.click('#begin'); pg.click('#skip'); fly = pg.locator('.trip').count()
    check('no flight' if motion == 'reduce' else 'the camera flies to the map', ev('S.step') == 'map' and fly == (0 if motion == 'reduce' else 1))
    pg.wait_for_function("()=>!document.querySelector('.trip')"); check('all four places can be clicked', all(ev(ON_SCREEN, x) for x in ('#mynotes img', '#stuckbtn img', '#upl img', '#cont')) and pg.locator('#house').count() == 1)
    for sel, to in [('#mynotes', 'mynotes'), ('#house', 'house'), ('#stuckbtn', 'card'), ('#upl', 'upload')]:
        ev("go('map')"); pg.click(sel if sel != '#house' or ev('phone()') else '#house .hit'); check(f'{sel} opens {to}', ev('S.step') == to)
    ev("go('home')"); pg.click('#begin'); ev("go('mynotes')"); pg.wait_for_timeout(100); check('another page before the flight ends: nothing is left', pg.locator('.trip').count() == 0)
    check('no page errors ' + '; '.join(errors), not errors); pg.close()

def tour(browser, size):
    """How to play, and the guided tour: it starts only when asked, points at the real buttons, and can be stopped"""
    w, h = size; pg = browser.new_page(viewport={'width': w, 'height': h}, reduced_motion='no-preference'); pg.set_default_timeout(10000); errors = []
    pg.on('pageerror', lambda e: errors.append(str(e))); pg.goto(URL); ev = pg.evaluate
    def check(name, ok): print(('PASS ' if ok else 'FAIL ') + f'[{w}] tour: {name}'); ok or failed.append(name)
    PLACE = """id=>{const r=e=>e.getBoundingClientRect(),c=r(document.querySelector('.tour')),o=r(document.querySelector('.hole')),t=r($(id)),m=2;
        return c.left>=0&&c.top>=0&&c.right<=innerWidth&&c.bottom<=innerHeight&&(c.right<=o.left||c.left>=o.right||c.bottom<=o.top||c.top>=o.bottom)&&t.left>=o.left-m&&t.right<=o.right+m&&t.top>=o.top-m&&t.bottom<=o.bottom+m}"""
    pg.fill('#user', 'Tour'); pg.click('#begin'); check('nothing starts by itself on the first pages', pg.locator('.tour').count() == 0)
    pg.click('#next'); pg.click('#next'); pg.click('#showme'); pg.wait_for_selector('.tour')
    check('it waits until the camera has arrived', ev("S.step==='map'&&!document.querySelector('.trip')"))
    good = []
    for i, k in enumerate(('mynotes', 'house', 'stuckbtn', 'cont')):
        pg.wait_for_timeout(450); good.append(ev(PLACE, k) and f'{i + 1} of 4' in pg.inner_text('.tour') and pg.is_visible('#popx') == (i < 3)); i < 3 and pg.keyboard.press('Enter')
    check(f'four stops with the keyboard, the card never covers the place {good}', all(good))
    pg.click('#tourb'); check('Back goes one stop back', '3 of 4' in pg.inner_text('.tour')); pg.click('#tourx'); pg.click('#tourx')
    check('at the end the next step has the focus', pg.locator('#pop').count() == 0 and ev("document.activeElement.id==='cont'&&!$('body').inert"))
    pg.click('#tut'); pg.click('#tourgo'); pg.set_viewport_size({'width': w - 60, 'height': h}); pg.wait_for_timeout(500); check('from Help, and it follows a new window size', ev(PLACE, 'mynotes')); pg.set_viewport_size({'width': w, 'height': h})
    pg.keyboard.press('Escape'); check('Escape stops it', pg.locator('#pop').count() == 0)
    open_settings(pg, 2); pg.click('#stour'); pg.wait_for_timeout(450); b = pg.locator('.hole').bounding_box(); pg.mouse.click(b['x'] + b['width'] / 2, b['y'] + b['height'] / 2); check('a click on the lit place opens it', ev("S.step==='mynotes'") and pg.locator('#pop').count() == 0)
    pg.click('#tut'); check('Help on other pages has no tour', pg.locator('#tourgo').count() == 0); pg.click('#full'); seen = []
    for i in range(5):
        pg.wait_for_function("(()=>{const i=document.querySelector('.pic img');return i.complete&&i.naturalWidth>0})()"); seen.append(f'{i + 1} of 5' in pg.inner_text('#pop') and ev(ON_SCREEN, '#tn')); pg.click('#tn')
    check('How to play: five pages with pictures', all(seen) and pg.locator('#pop').count() == 0)
    old = ev("[...Object.entries(TUT).filter(([k])=>!/^n(map|hall|room)$/.test(k)).map(([k,x])=>k+JSON.stringify(x)),JSON.stringify(HOWTO)].filter(x=>/roadmap|Recall|tabs at the top|book island/.test(x))")
    check(f'no help text speaks of the old pages {old}', not old); check(f'no page errors {errors}', not errors); pg.close()

def all_topics(browser, size):
    """All topics: one mixed round of warm-up cards"""
    w, h = size; pg = browser.new_page(viewport={'width': w, 'height': h}, reduced_motion='reduce'); pg.set_default_timeout(6000); ev = pg.evaluate; errors = []; pg.on('pageerror', lambda e: errors.append(str(e))); pg.goto(URL)
    def check(name, ok): print(('PASS ' if ok else 'FAIL ') + f'[{w}] all topics: {name}'); ok or failed.append(name)
    FIT = "()=>document.documentElement.scrollHeight<=innerHeight&&document.documentElement.scrollWidth<=innerWidth"
    ev("()=>{S=fresh();S.name='A';N={};openSample();nav('notes',{nt:1})}"); pg.click('#allt')
    check('it is picked, and no topic is', pg.get_attribute('#allt', 'aria-pressed') == 'true' and pg.locator('.top3[data-t][aria-pressed=true]').count() == 0 and ev(ON_SCREEN, '#next') and ev(FIT))
    pg.click('[data-t="0"]'); check('a topic can be picked again', pg.inner_text('#next') != 'Start the mixed cards' and ev('S.nt') == 0); pg.click('#allt'); pg.click('#next')
    n, topics = ev('[S.notes[0].topics.reduce((a,_,i)=>a+deckOf(S.notes[0],i).length,0),S.notes[0].topics.length]')
    names = []
    def rate(r): names.append(pg.inner_text('.fch .tagl')); pg.click('#card'); fit = ev(ON_SCREEN, '[data-r="0"]') and ev(FIT); pg.click(f'[data-r="{r}"]'); return fit
    q = pg.inner_text('#card .fq'); check('the main button is on the screen', ev(ON_SCREEN, '#open') and ev(FIT)); pg.click('#card'); a = pg.inner_text('#card .fq'); pg.click('#card'); again = pg.inner_text('#card .fq'); pg.click('#card'); check('the card turns both ways', q == again != a and pg.inner_text('#card .fq') == a)
    names.append(pg.inner_text('.fch .tagl')); weak = names[0]; pg.click('[data-r="2"]'); fits = [rate(0) for _ in range(n - 1)]; check('nothing is cut off', all(fits)); check('mixed: every topic comes once first', len(set(names[:topics])) == topics)
    check('a "Not yet" card comes back once', pg.inner_text('.fch .tagl') == weak and pg.inner_text('#card .fq') == q); rate(2)
    check('the end: the weakest topic is first', f'You knew {n - 1} of {n}' in pg.inner_text('.fch') and weak in pg.inner_text('.allr button >> nth=0') and ev(ON_SCREEN, '#next') and ev(FIT))
    check('each mark is in its own topic, and no roof is fixed', ev('S.notes[0].topics.every((_,i)=>deckOf(S.notes[0],i).every(q=>S.notes[0].prog[i].got[q.id]!==undefined)&&!S.notes[0].prog[i].done)'))
    pg.click('#next'); check('the button opens the weakest topic', ev("S.step") == 'notes' and pg.inner_text('.paper h1') == weak)
    pg.click('#allt'); pg.click('#next'); stop = pg.locator('#stopall').count(); rate(0); pg.click('#stopall'); check('it can stop after one card', stop == 0 and 'You knew 1 of 1 card' in pg.inner_text('.fch'))
    pg.click('#exit'); check('Back goes to the topics', ev('S.step') == 'notes')
    ev("nav('nall')"); pg.reload(); check('a refresh starts a new round', pg.inner_text('.fch .fcn') == f'Card 1 of {n}'); pg.keyboard.press('Space') if ev("document.activeElement.blur(),1") else None; pg.keyboard.press('3'); check('keys work: Space, then 3', pg.inner_text('.fch .fcn') == f'Card 2 of {n}')
    check(f'no page errors {errors}', not errors); pg.close()

def demo_order(browser, size):
    """A new demo, by clicking only: Outliers is not started, so Put in order can be shown. A nickname keeps its own progress"""
    w, h = size; pg = browser.new_page(viewport={'width': w, 'height': h}, reduced_motion='reduce'); pg.set_default_timeout(10000); errors = []; pg.on('pageerror', lambda e: errors.append(str(e))); ev = pg.evaluate; pg.goto(URL)
    def check(name, ok): print(('PASS ' if ok else 'FAIL ') + f'[{w}] demo order: {name}'); ok or failed.append(name)
    btn = lambda t: pg.locator('#app button', has_text=t).first; text = lambda: pg.inner_text('#app')
    pg.fill('#user', 'Kim'); pg.click('#begin'); pg.click('#skip'); ev("()=>{openSample();Object.assign(progOf(S.notes[0],1),{done:Date.now(),warm:true,order:true});save();go('home')}"); mine = ev('JSON.stringify(S.notes)'); pg.click('#switch')
    pg.click('#demo'); pg.click('#skip'); pg.click('#mynotes'); btn('Statistics week 3').click()
    check('only the first topic is finished', ['Bob knows it' in btn(t).inner_text() for t in ('Mean, median and mode', 'Outliers', 'Spread')] == [True, False, False])
    btn('Outliers').click(); check('the button is on screen', ev(ON_SCREEN, '#next')); pg.click('#next')
    check('Put in order opens', ev("S.step==='norder'&&S.nt===1") and pg.locator('[data-s]').count() == 5)
    for t in ev('topicNow().steps.items'): btn(t).click()
    pg.click('#chk'); check('the right order is accepted', ev('S.notes[0].prog[1].order===true'))
    ev("go('stuck')"); check('My mix-ups: no mistake from a topic that is not started', 'Mean, median and mode' in text() and 'Outliers' not in text())
    ev("go('card')"); check('My journey: 1 of 3 topics taught', '1 of 3 topics taught' in text())
    ev("go('house')"); check("Bob's room: two things, the next one is a bookshelf", pg.locator('.gift:not(.no)').count() == 2 and 'bookshelf' in text())
    ev("()=>{Object.assign(progOf(S.notes[0],1),{done:Date.now(),first:Date.now(),warm:true});go('house')}"); check('the next topic still gives her the new thing', 'A new bookshelf!' in text())
    ev("""()=>{const s=S.notes[0],T=s.topics;s.topics=['Photosynthesis and respiration in plants','Thermodynamics of irreversible processes','Social psychology of groups'].map((name,i)=>({...T[i],name}));T.forEach((_,i)=>Object.assign(progOf(s,i),{done:Date.now(),first:Date.now(),warm:true}));go('house')}""")
    check("Bob's room: five long names, no sign covers another sign", ev("""()=>{const r=[...document.querySelectorAll('.gift span')].map(e=>e.getBoundingClientRect());return r.length===5&&r.every((a,i)=>r.every((b,j)=>j<=i||a.left>=b.right||b.left>=a.right||a.top>=b.bottom||b.top>=a.bottom))}"""))
    ev("go('home')"); pg.click('#switch') if pg.locator('#switch').count() else None; pg.fill('#user', 'Kim'); pg.click('#begin'); check('a nickname keeps its own progress', ev('JSON.stringify(S.notes)') == mine and not ev('!!S.demo'))
    check('no page errors', not errors); errors and print(errors); pg.close()

def calendar(browser, size):
    """Review dates: a real month, and the student picks the days. The clock stands still on Monday 28 December 2026, 23:30"""
    w, h = size; pg = browser.new_page(viewport={'width': w, 'height': h}, reduced_motion='reduce'); pg.set_default_timeout(10000); errors = []; pg.on('pageerror', lambda e: errors.append(str(e))); ev = pg.evaluate
    def check(name, ok, got=''): print(('PASS ' if ok else 'FAIL ') + f'[{w}] calendar: {name}' + ('' if ok else f' {got!r}')); ok or failed.append(name)
    at = lambda *t: pg.clock.set_fixed_time(datetime.datetime(*t)); rows = lambda: pg.eval_on_selector_all('.rv span', 'x=>x.map(y=>y.textContent)'); month = lambda: pg.inner_text('.calh b')
    at(2026, 12, 28, 23, 30); pg.goto(URL); pg.fill('#user', 'Kim'); pg.click('#begin'); pg.click('#skip')
    ev("()=>{Object.assign(S,{pre:{0:0,1:1},explain:true,apply:true,last:'case'});finish('case',S);save();go('dates')}")
    check('this month, under the right weekday', month() == 'December 2026' and pg.inner_text('.cal .now b') == '28' and ev("[...document.querySelectorAll('.cal ol li')].findIndex(x=>x.matches('.now'))%7") == 1)
    check('real dates in the list', rows() == ['No date yet', 'In 3 days, Thu 31 Dec', 'In 7 days, Mon 4 Jan', 'In 14 days, Mon 11 Jan'], rows())
    check('the exam button is on screen', ev(ON_SCREEN, '#addx')); pg.click('#addx'); check('days in the past can not be picked', pg.locator('[data-day^="-"]').count() == 0 and pg.locator('[data-day="0"]').count() == 1)
    check('no sideways scroll, the page stays', ev("()=>{const b=document.querySelector('.jp.l .jbd');return b.scrollWidth<=b.clientWidth+1&&document.documentElement.scrollHeight<=innerHeight}"))
    pg.click('#mvx'); check('Cancel changes nothing', not ev('S.exam') and pg.locator('#mvx').count() == 0)
    pg.click('#addx'); [pg.click('#mnext') for _ in range(3)]; check('three months later', month() == 'March 2027'); pg.click('[aria-label^="Wednesday 17 March"], [aria-label^="Wednesday, 17 March"]')
    check('any exam day, far away', rows()[0] == 'In 79 days, Wed 17 Mar' and pg.locator('.cal .e b').inner_text() == '17', rows())
    pg.reload(); check('the exam is saved, and the calendar opens on this month', rows()[0] == 'In 79 days, Wed 17 Mar' and month() == 'December 2026')
    pg.click('[data-day="3"]'); free = pg.eval_on_selector_all('[data-day]', 'x=>x.map(y=>+y.dataset.day)'); check('a review stays before the next review', free == [1, 2, 3, 4, 5], free)
    pg.click('[data-day="5"]'); check('a review moves to the day that was picked', rows()[1] == 'In 5 days, Sat 2 Jan' and ev('S.dates.case.join()') == '5,7,14', rows())
    pg.click('#mnext'); pg.click('[data-day="14"]'); pg.click('[data-day="20"]'); check('also in the next month', rows()[3] == 'In 20 days, Sun 17 Jan', rows())
    at(2026, 12, 29, 0, 10); pg.reload(); check('after midnight it is one day less, for all of them', rows()[0] == 'In 78 days, Wed 17 Mar' and rows()[1] == 'In 4 days, Sat 2 Jan', rows())
    at(2027, 1, 2, 8, 0); pg.reload(); check('the review is due in the morning of its day', ev('isDue()') and rows()[1] == 'Due now', rows())
    ev("()=>{S.exam=Date.now()+12*DAY;save();go('dates')}"); at(2027, 1, 2, 23, 0); pg.reload(); check('an exam saved by the older version keeps its day', rows()[0] == 'In 12 days, Thu 14 Jan', rows())
    pg.click('#delx'); check('removed', rows()[0] == 'No date yet'); check('no page errors', not errors, errors); pg.close()

def first_sounds(browser, size):
    """Bluebonnet, Wind and Library play from the first click. The student can change that, and the choice stays"""
    w, h = size; pg = browser.new_page(viewport={'width': w, 'height': h}, reduced_motion='reduce'); pg.set_default_timeout(10000); errors = []; pg.on('pageerror', lambda e: errors.append(str(e))); ev = pg.evaluate
    def check(name, ok, got=''): print(('PASS ' if ok else 'FAIL ') + f'[{w}] first sounds: {name}' + ('' if ok else f' {got!r}')); ok or failed.append(name)
    # every sound file gets its own length, so the test can tell which loops are playing now
    pg.add_init_script("""(()=>{const N=['bluebonnet','forget-me-not','etirwer','rain','wind','forest','library','fire'],len=f=>.2+(N.indexOf(f)+1)*.1;window._on=new Set();
        window.fetch=async u=>{const k=Math.round(8000*len(/sound\\/(.+)\\.mp3/.exec(u)[1])),b=new DataView(new ArrayBuffer(44+k)),t=(o,x)=>[...x].forEach((c,i)=>b.setUint8(o+i,c.charCodeAt(0)));
          t(0,'RIFF');b.setUint32(4,36+k,true);t(8,'WAVEfmt ');b.setUint32(16,16,true);b.setUint16(20,1,true);b.setUint16(22,1,true);b.setUint32(24,8000,true);b.setUint32(28,8000,true);b.setUint16(32,1,true);b.setUint16(34,8,true);t(36,'data');b.setUint32(40,k,true);for(let i=0;i<k;i++)b.setUint8(44+i,128);return new Response(b.buffer)};
        const A=AudioBufferSourceNode.prototype,s=A.start,e=A.stop;A.start=function(...a){if(this.loop)_on.add(this);return s.apply(this,a)};A.stop=function(...a){_on.delete(this);return e.apply(this,a)};
        window._names=()=>[..._on].map(x=>N.find(n=>Math.abs(len(n)-x.buffer.duration)<.03)).sort().join()})()""")
    playing = lambda *f: pg.wait_for_function("f=>_names()===f", arg=','.join(sorted(f))) and True
    on = lambda: pg.eval_on_selector_all('.tile[aria-pressed=true]', 'x=>x.map(b=>b.dataset.f)')
    pg.goto(URL); check('silent before the first click', ev('_names()') == ''); pg.fill('#user', 'Kim'); pg.click('#begin'); check('the first click starts all three', playing('bluebonnet', 'wind', 'library')); pg.click('#skip')
    ev('settings(0)'); check('Settings shows the three', on() == ['bluebonnet', 'wind', 'library'], on())
    pg.click('.tile[data-f=library]'); check('Library off, Wind goes on', playing('bluebonnet', 'wind') and on() == ['bluebonnet', 'wind']); pg.click('.tile[data-f=rain]'); check('Rain can be added', playing('bluebonnet', 'wind', 'rain'))
    pg.click('.tile[data-f=etirwer]'); check('another song takes the place of the first', playing('etirwer', 'wind', 'rain')); [pg.click(f'.tile[data-f={f}]') for f in ('etirwer', 'wind', 'rain')]; check('everything off', playing() and on() == [])
    pg.reload(); ev('settings(0)'); check('off stays off after a refresh', on() == [] and ev('S.set.sound.noise+S.set.sound.music') == '')
    ev("()=>{S.set={sound:{music:'',noise:'fire'}};save()}"); pg.reload(); ev('settings(0)'); check('an older choice is kept', on() == ['fire'], on()); pg.click('.tile[data-f=wind]'); check('and can be mixed', playing('fire', 'wind'))
    pg.click('#popx'); ev("$('mute').click()"); check('Mute stops all of them', playing()); check('no page errors', not errors, errors); pg.close()

def first_fixes(browser, size):
    """Five bugs from the check of 28 December: what you can pick is on the screen, the red threads join the two tables, the warm-up keeps its tick, true words about the demo"""
    w, h = size; pg = browser.new_page(viewport={'width': w, 'height': h}, reduced_motion='reduce'); pg.set_default_timeout(10000); errors = []; pg.on('pageerror', lambda e: errors.append(str(e))); ev = pg.evaluate; pg.goto(URL)
    def check(name, ok): print(('PASS ' if ok else 'FAIL ') + f'[{w}] first fixes: {name}'); ok or failed.append(name)
    # every button that can be picked is inside its page of the book, without scrolling
    SEEN = """s=>{const L=[...document.querySelectorAll('#app '+s)].filter(b=>b.offsetParent);return L.length>1&&L.every(b=>{const r=b.getBoundingClientRect(),y=r.top+r.height/2,x=r.left+r.width/2;for(let p=b.parentElement;p;p=p.parentElement){if(!/auto|scroll|hidden/.test(getComputedStyle(p).overflow))continue;const q=p.getBoundingClientRect();if(y<q.top||y>q.bottom||x<q.left||r.right>q.right+2)return false}return b.contains(document.elementFromPoint(x,y))})}"""
    pg.fill('#user', 'Lina'); pg.click('#begin'); pg.click('#skip'); ev("()=>{openSample();save();nav('notes',{nid:'sample',nt:1})}")
    pg.click('#next'); check('Put in order shows all the steps', ev("S.step==='norder'") and ev(SEEN, '[data-s]'))
    for t in ev('topicNow().steps.items'): pg.locator('#app button', has_text=t).first.click()
    pg.click('#chk'); pg.click('#exit'); check('Put in order is finished: Back keeps the tick', ev("S.step==='notes'") and pg.inner_text('#next') == 'Teach Bob'); pg.reload(); check('the tick stays after a refresh', pg.inner_text('#next') == 'Teach Bob')
    ev("nav('notes',{nid:'sample',nt:2})"); check('a new topic starts with the warm-up', pg.inner_text('#next') == 'Start the warm-up'); pg.click('#next'); pg.click('#open'); pg.click('[data-r="0"]'); pg.click('#exit')
    check('a warm-up that is not finished gets no tick', pg.inner_text('#next') == 'Start the warm-up'); pg.click('#next')
    while ev("S.step==='nrecall'"): pg.click('#open'); pg.click('[data-r="0"]')
    pg.click('#exit'); check('the cards are finished: Back keeps the tick', ev("S.step==='notes'") and pg.inner_text('#next') == 'Teach Bob'); pg.click('#next'); check('the button opens Teach Bob', ev("S.step==='nteach'"))
    ev("()=>{S.clues=[0,1];S.diag=1;S.conf=3;go('diag')}")
    if w >= 960:
        gap = ev("""()=>{const [a,b]=[...document.querySelectorAll('#app .tabs .sheet')].map(x=>x.getBoundingClientRect()),L=[...document.querySelectorAll('#app .tabs>svg path')].map(x=>x.getBoundingClientRect());return [L.length,L.every(r=>r.left>a.right-20&&r.right<b.left+20),L.filter(r=>r.left<a.right&&r.right>b.left).length]}""")
        check(f'five red threads between the two tables, four of them join {gap}', gap == [5, True, 4])
    ev("go('teach')"); pg.fill('#t', 'The default merge drops rows that have no match'); pg.click('#run'); check('Mei: every part of the rule can be picked', ev(SEEN, '.csp .k'))
    ev("()=>{S.explain=true;go('apply')}"); check('Mei, new situation: every setting can be picked', ev(SEEN, '.csp .k'))
    ev("go('pteach')"); pg.fill('#t', 'The dim lamp keeps sugar low, and the heat uses more'); pg.click('#run'); check('Plants: every part of the rule can be picked', ev(SEEN, '.csp .k'))
    ev("go('papply')"); check('Plants, new situation: every answer can be picked, and the story is there', ev(SEEN, '.csp .k') and 'Bright winter sun' in pg.inner_text('#app'))
    ev("go('home')"); pg.click('#tut'); words = pg.inner_text('#pop'); pg.keyboard.press('Escape'); check('Help tells the truth about the demo', 'each time' not in words and 'plays with a nickname' in words)
    check('no page errors', not errors); errors and print(errors); pg.close()

def bug_hunt(browser, size):
    """Five bugs from the bug hunt of 28 December: the printed mind map, a short window, Reset and Back without a nickname, Back after the demo. Needs the internet for the map"""
    w, h = size; pg = browser.new_page(viewport={'width': w, 'height': h}, reduced_motion='reduce'); pg.set_default_timeout(15000); errors = []; pg.on('pageerror', lambda e: errors.append(str(e))); ev = pg.evaluate; pg.goto(URL)
    def check(name, ok, r=''): print(('PASS ' if ok else 'FAIL ') + f'[{w}] bug hunt: {name}' + ('' if ok else f' {r}')); ok or failed.append(name)
    at = lambda: ev("[S.step,S.name||'',!!S.demo]")
    # Reset before there is a nickname
    open_settings(pg); pg.click('#reset'); pg.click('#popyes'); check('Reset without a nickname stays on the first page', at() == ['home', '', False] and pg.locator('#user').count() == 1, at())
    # the demo, then a nickname: Back never opens a page of the demo
    pg.click('#demo'); pg.click('#skip'); ev('play()'); ev("go('home')"); pg.fill('#user', 'Lee'); pg.click('#begin'); pg.click('#skip'); seen = []
    for _ in range(5): pg.go_back(); seen.append(at())
    check('Back after the demo: only pages of Lee', all(s in ('home', 'map', 'story') and n == 'Lee' and not d for s, n, d in seen), seen)
    # a player's own pages still work with Back, also after another player
    ev("()=>{openSample();nav('notes',{nid:'sample',nt:0});go('map')}"); pg.go_back(); check('Back in the pages of the same player', at()[0] == 'notes', at())
    open_settings(pg); pg.click('#swp'); seen = [at()]
    for _ in range(3): pg.go_back(); seen.append(at())
    check('Back after Switch player: always the first page', all(x == ['home', '', False] for x in seen), seen)
    pg.fill('#user', 'lee'); pg.click('#begin'); check('and Lee still has the notes', at()[:2] == ['map', 'Lee'] and ev('S.notes.length') == 1, at())
    # the printed map: the browser prints on a narrow page, where the phone sizes are used. Nothing may move after the lines are drawn
    ev("()=>{const s=S.notes[0],m=mapOf(s);for(let i=0;i<12;i++)m.kids[i%3].push({id:'b'+m.next++,x:'Add them up, then divide by how many '+i,c:[]});s.map=m;window.print=()=>{window.printed=1};nav('nmap',{nid:'sample',nt:0})}")
    pg.wait_for_function("()=>document.querySelector('#mm .me-tpc[role=button]')"); pg.click('#pdf'); pg.click('#popyes'); pg.wait_for_function('()=>window.printed')
    PLACES = "()=>{const a=document.querySelector('#pmap').getBoundingClientRect();return[...document.querySelectorAll('#print .me-tpc')].map(e=>{const r=e.getBoundingClientRect();return[r.left-a.left,r.top-a.top,r.width,r.height].map(Math.round)})}"
    ev('()=>{wasPhone=true}'); a = ev(PLACES); pg.emulate_media(media='print')   # a real print sends no resize. Here the window gets smaller, and wasPhone stops the page from being drawn again
    pg.set_viewport_size({'width': 816, 'height': 1056}); b = ev(PLACES); far = max(abs(x - y) for p, q in zip(a, b) for x, y in zip(p, q))
    check('Save as PDF: no box moves away from its line', len(a) == 16 and far <= 1, [len(a), far]); pg.emulate_media(media='screen')
    # short windows on a computer: the page is never higher than the window
    bad = []
    for W, H in ((960, 560), (1280, 565), (1366, 599), (1280, 640)):
        pg.set_viewport_size({'width': W, 'height': H}); pg.wait_for_timeout(60)
        for s in ('home', 'map', 'notes', 'nteach', 'ncard'):
            ev("s=>nav(s,{nid:'sample',nt:0})", s); r = ev("()=>[document.documentElement.scrollHeight-innerHeight,document.documentElement.scrollWidth-innerWidth]"); max(r) > 1 and bad.append([W, H, s, r])
    check('a short window shows the whole page', not bad, bad); pg.set_viewport_size({'width': w, 'height': h})
    # the same file twice, and a very long name
    NEW = "name=>{const t=S.notes[0].topics;keepNotes(job={name,thumbs:[],topics:t.slice(0,1),pages:[]})}"
    ev("go('map')"); [ev(NEW, n) for n in ('bio', 'bio', 'Bio', '', '', 'x' * 40, 'x' * 40)]; names = ev('S.notes.slice(1).map(n=>n.name)')
    check('the same file twice gets another name', names == ['bio', 'bio 2', 'Bio 3', 'My notes', 'My notes 2', 'x' * 40, 'x' * 38 + ' 2'], names)
    # a refresh while Bob reads: the browser asks first, then the upload page says what happened, once
    asked = []; pg.on('dialog', lambda x: (asked.append(x.type), x.accept())); READ = "()=>{window.fetch=()=>new Promise(()=>{});nav('upload');readNotes([new File(['x'],'week 9.png',{type:'image/png'})],[{n:1,text:'x',draw:async()=>'data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7'}])}"
    ev(READ); pg.wait_for_selector('#nm'); pg.click('#nm'); n = ev('S.notes.length'); pg.reload(); t = pg.inner_text('#app'); vis = pg.locator('#ok18').count() == 1 and ev('document.documentElement.scrollHeight<=innerHeight')
    check('refresh while Bob reads: the page says so', asked == ['beforeunload'] and 'Bob stopped reading' in t and 'week 9.png' in t and 'safe' in t and vis and ev('S.notes.length') == n, [asked, t[:200], vis])
    pg.reload(); check('and only once', 'Bob stopped reading' not in pg.inner_text('#app') and len(asked) == 1, asked)
    check('no page errors', not errors, errors); pg.close()

def film(browser, size):
    """The film on the third page of Bob's story: once for each nickname, sounds and texts at the times in NOTES.md, still pictures when it can't move"""
    w, h = size; notes = (pathlib.Path(__file__).resolve().parent.parent / 'prompts/tutorial-animation/files/NOTES.md').read_text(encoding='utf8')
    rows = [(float(a), b) for a, b in re.findall(r'^\| ([\d.]+) \| (.+?) \|$', notes, re.M)]; SOUNDS = [(a, b.strip('`')) for a, b in rows if b[0] == '`']; TEXTS = [(a, b) for a, b in rows if b[0] != '`']
    def check(name, ok): print(('PASS ' if ok else 'FAIL ') + f'[{w}] film: {name}'); ok or failed.append(name)
    # each sound gets its own length, so the test can tell which one starts. _heard: [name, time in the film], cut: sounds that were stopped
    SPY = """()=>{const N=['click','right','roof','finished','page','not-yet','stamp'],len=n=>.6+N.indexOf(n)*.1;window._heard=[];window._cut=[];
        window.fetch=async u=>{const n=/sound\\/(.+)\\.mp3/.exec(u)[1],k=Math.round(8000*len(n)),b=new DataView(new ArrayBuffer(44+k)),t=(o,x)=>[...x].forEach((c,i)=>b.setUint8(o+i,c.charCodeAt(0)));
          t(0,'RIFF');b.setUint32(4,36+k,true);t(8,'WAVEfmt ');b.setUint32(16,16,true);b.setUint16(20,1,true);b.setUint16(22,1,true);b.setUint32(24,8000,true);b.setUint32(28,8000,true);b.setUint16(32,1,true);b.setUint16(34,8,true);t(36,'data');b.setUint32(40,k,true);for(let i=0;i<k;i++)b.setUint8(44+i,128);return new Response(b.buffer)};
        const A=AudioBufferSourceNode.prototype,s=A.start,e=A.stop,name=x=>N.find(n=>Math.abs(len(n)-x.buffer.duration)<.03);A.start=function(...a){_heard.push([name(this),document.querySelector('#film video')?.currentTime??-1]);return s.apply(this,a)};A.stop=function(...a){_cut.push(name(this));return e.apply(this,a)}}"""
    errors = []
    def page(motion='no-preference', broken=False):
        pg = browser.new_page(viewport={'width': w, 'height': h}, reduced_motion=motion); pg.set_default_timeout(10000); pg.asked = []
        pg.on('pageerror', lambda e: errors.append(str(e))); pg.on('request', lambda r: pg.asked.append(r.url) if r.url.endswith('.mp4') else None); pg.add_init_script(f'({SPY})()')
        if broken: pg.route('**/tutorial.mp4', lambda r: r.abort())
        pg.goto(URL); return pg
    def third(pg): pg.click('#next'); pg.click('#next')
    def login(pg, name): pg.fill('#user', name); pg.click('#begin')
    IN = """()=>{const r=e=>document.querySelector(e).getBoundingClientRect(),b=r('.paper'),v=[...document.querySelectorAll('#film video,#fcap,.fstill li,.fstill img,.paper h1')].map(e=>e.getBoundingClientRect()),p=document.querySelector('.paper .in');
        return v.length>2&&v.every(x=>x.width>40&&x.height>15&&x.left>=b.left&&x.right<=b.right&&x.top>=b.top&&x.bottom<=b.bottom)&&p.scrollHeight<=p.clientHeight+1&&b.bottom<=r('.box').top+1&&b.right<=innerWidth&&document.documentElement.scrollHeight<=innerHeight}"""
    STILLS = """()=>{const L=[...document.querySelectorAll('.fstill li')];return !document.querySelector('video')&&L.every(x=>{const i=x.querySelector('img');return i.complete&&i.naturalWidth===1280})&&L.map(x=>x.innerText.trim())}"""
    def still(pg): pg.wait_for_function(f'()=>{{const r=({STILLS})();return r&&r.length===3}}'); return pg.evaluate(STILLS) == [t for _, t in TEXTS] and pg.evaluate(IN) and pg.evaluate(ON_SCREEN, '#next')

    # the whole film, three times as fast. The times are read from the film itself
    pg = page(); ev = pg.evaluate; login(pg, 'Kim'); check('it is loaded when the story opens, not before', ev("S.step==='story'") and ev("document.querySelector('video')===null")); third(pg)
    check('both buttons are ready at once', all(ev(ON_SCREEN, x) and pg.is_enabled(x) for x in ('#next', '#showme')))
    pg.wait_for_function("document.querySelector('#film video').currentTime>0"); check('it plays: muted, inline, no loop, no controls', ev("()=>{const v=document.querySelector('#film video');return v.muted&&v.playsInline&&!v.loop&&!v.controls&&!v.paused}"))
    check('nothing is cut off, and the text is under the film', ev(IN) and ev("()=>document.querySelector('#film video').getBoundingClientRect().bottom<=$('fcap').getBoundingClientRect().top"))
    ev("()=>{const v=window.v=document.querySelector('#film video'),c=$('fcap');window._said=[[0,c.textContent]];new MutationObserver(()=>_said.push([v.currentTime,c.textContent])).observe(c,{childList:true});v.playbackRate=3}")
    pg.wait_for_function('v.ended', timeout=20000); got = [x for x in ev('_heard') if x[1] > 1]
    check(f'sounds at the times in NOTES.md {got}', [x[0] for x in got] == [b for _, b in SOUNDS] and all(-.01 <= t - a < .5 for (_, t), (a, _) in zip(got, SOUNDS)))
    said = ev('_said'); check(f'texts at the times in NOTES.md {said}', [x[1] for x in said] == [b for _, b in TEXTS] and all(-.01 <= t - a < .4 for (t, _), (a, _) in zip(said, TEXTS)))
    pg.wait_for_timeout(300); check('it stops on the last picture', ev("v.isConnected&&v.ended&&v.currentTime>15.6&&$('fcap').textContent.startsWith('3.')"))
    pg.reload(); third(pg); check('a refresh does not play it again: three still pictures', still(pg))
    pg.click('#next'); pg.wait_for_function("()=>S.step==='map'&&!document.querySelector('.trip')"); ev("go('home')"); pg.click('#switch'); login(pg, 'kim'); check('a nickname that comes back goes straight to the map', ev("S.step==='map'")); pg.wait_for_function("()=>!document.querySelector('.trip')")

    # leaving in the middle, then a new demo
    PLAYS = "()=>{const v=document.querySelector('#film video');return !!v&&v.currentTime>0&&!v.paused}"
    ev("go('home')"); pg.click('#switch'); pg.click('#demo'); third(pg); pg.wait_for_function(PLAYS); check('a new demo plays it', True)
    ev("()=>{window.v=document.querySelector('#film video');v.currentTime=14}"); pg.wait_for_function("()=>_heard.at(-1)[0]==='finished'"); ev('_cut.length=0'); pg.click('#next'); n = ev('_heard.length')
    check(f"leaving stops the film and its sounds {ev('_cut')}", ev("v.paused&&!v.getAttribute('src')&&_cut.includes('finished')")); pg.wait_for_timeout(500); check('and no film sound comes later', all(x[0] in ('click', 'page') for x in ev('_heard')[n:])); pg.wait_for_function("()=>S.step==='map'&&!document.querySelector('.trip')")
    ev("go('home')"); pg.click('#demo'); check('back to the same demo: the map', ev("S.step==='map'")); pg.wait_for_function("()=>!document.querySelector('.trip')")
    ev("go('home')"); login(pg, 'kim'); pg.wait_for_function("()=>S.step==='map'&&!document.querySelector('.trip')"); ev("go('home')"); pg.click('#switch'); pg.click('#demo'); third(pg); pg.wait_for_function(PLAYS); check('the next new demo plays it again', True)
    # a phone turns, or the window changes: the film goes on
    ev("()=>{window.v=document.querySelector('#film video');v.currentTime=6}"); pg.wait_for_timeout(300); pg.set_viewport_size({'width': 1280, 'height': 800} if h < 560 else {'width': 844, 'height': 390}); pg.wait_for_timeout(300)
    check('another window size: the same film goes on', ev("document.querySelector('#film video')===v&&!v.paused&&v.currentTime>6&&$('fcap').textContent.startsWith('2.')") and ev(IN)); pg.set_viewport_size({'width': w, 'height': h})
    # answer sounds off
    ev("()=>{S=fresh();S.set={sound:{fx:false}};N={};save();go('home')}"); login(pg, 'Quiet'); third(pg); pg.wait_for_function(PLAYS); ev("()=>{_heard.length=0;window.v=document.querySelector('#film video');v.currentTime=13.5}"); pg.wait_for_function('v.ended'); check('answer sounds off: the film is silent', ev('_heard.length') == 0); pg.close()

    pg = page('reduce'); login(pg, 'Kim'); third(pg); check('the computer asks for less motion: three still pictures, the film is not loaded', still(pg) and not pg.asked); pg.close()
    pg = page(); pg.evaluate("()=>{S.set.calm=true;save()}"); login(pg, 'Kim'); third(pg); check('Moving pictures off: the same', still(pg) and not pg.asked); pg.close()
    pg = page(broken=True); login(pg, 'Kim'); third(pg); check('the film can\'t load: three still pictures', still(pg)); pg.click('#next'); pg.wait_for_function("()=>S.step==='map'"); check('and the way to the map works', True); pg.close()
    check(f'no page errors {errors}', not errors)

def closed(browser, size):
    """Memory Palace is closed: older saved progress opens the map, and nothing the student made there is lost"""
    pg = browser.new_page(viewport={'width': size[0], 'height': size[1]}, reduced_motion='reduce'); pg.goto(URL); got = []
    for st in ('nhall', 'nroom'):
        pg.evaluate("s=>{S=fresh();N={};openSample();S.notes[0].pal={0:{0:{c:0,w:'my story'}}};S.notes[0].map={kids:{0:[{id:'b1',x:'my branch',c:[]}]},next:2};nav(s,{nt:0})}", st); pg.reload()
        got.append(pg.evaluate("S.step==='map'&&/my story/.test(JSON.stringify(S))&&/my branch/.test(JSON.stringify(S))"))
    ok = got == [True] * 2; print(('PASS ' if ok else 'FAIL ') + f'[{size[0]}] closed pages: old progress opens the map, nothing is lost')
    if not ok: failed.append('closed pages')
    pg.close()

def symbols(browser, size):
    """Signs from the Symbol and Wingdings fonts of a PDF: the real sign, not an empty box. Also in notes that were saved before."""
    pg = browser.new_page(viewport={'width': size[0], 'height': size[1]}, reduced_motion='reduce'); pg.set_default_timeout(10000)
    pg.route(re.compile('^https?://'), lambda r: r.abort()); pg.goto(URL); ev = pg.evaluate
    def check(name, got, want):
        ok = got == want; print(('PASS ' if ok else 'FAIL ') + f'[{size[0]}] signs: {name}' + ('' if ok else f' {got!r}'))
        if not ok: failed.append(name)
    p = lambda text, font=None: ev('([t,f])=>plain(t,f)', [text, font])
    check('the table has every place', ev('[SYMBOL.length,SYMBOL[0x3D-32],SYMBOL[0x70-32],SYMBOL[0xA3-32],SYMBOL[0xCE-32],SYMBOL[0xE5-32],SYMBOL[0xF2-32]]'), [211, '=', 'π', '≤', '∈', '∑', '∫'])
    check('Symbol', p('S \uf03d set, \uf070, \uf0e0', 'ABCDEF+SymbolMT'), 'S = set, π, ◊')
    check('Wingdings', p('state \uf0e0 action \uf0fc', 'ABCDEF+Wingdings-Regular'), 'state → action ✓')
    check('another font: no guess', p('a\uf03db', 'MT-Extra'), 'a b')
    check('normal words stay the same', p('Größe ≥ 5, π, 学习\nnext'), 'Größe ≥ 5, π, 学习\nnext')
    page = """async names=>{const p={getTextContent:async()=>({items:[{str:'S ',fontName:'a'},{str:'\uf03d',fontName:'b'},{str:' set',fontName:'a',hasEOL:true},{str:'\uf0e0',fontName:'c'}]}),getOperatorList:async()=>{},commonObjs:{get(id,f){if(!names)throw 0;f({name:{b:'X+Symbol',c:'X+Wingdings'}[id]})}}};return pageText(p)}"""
    check('a page with both fonts', ev(page, True), 'S = set\n→'); check('a page without font names', ev(page, False), 'S = set\n→')
    ev("()=>{S=fresh();N={};openSample();const q=S.notes[0].topics[0].recall[0];q.quote='S \uf03d set of possible states.';S.notes[0].pgText={1:'S \uf03d set'};S.nt=0;S.typing=false;S.step='nrecall';save()}")
    pg.reload(); check('saved notes are repaired', ev('[S.notes[0].topics[0].recall[0].quote,S.notes[0].pgText[1]]'), ['S = set of possible states.', 'S = set']); pg.close()

def skipped(browser, size):
    """The roadmap names the pages that gave no card or question."""
    pg = browser.new_page(viewport={'width': size[0], 'height': size[1]}, reduced_motion='reduce'); pg.set_default_timeout(10000)
    pg.route(re.compile('^https?://'), lambda r: r.abort()); pg.goto(URL); ev = pg.evaluate
    def check(name, got, want):
        ok = got == want; print(('PASS ' if ok else 'FAIL ') + f'[{size[0]}] skipped pages: {name}' + ('' if ok else f' {got!r}'))
        if not ok: failed.append(name)
    def line(n, js=''):
        ev("([n,js])=>{S=fresh();N={};openSample();const s=S.notes[0];s.topics=structuredClone(s.topics);s.pages=Array.from({length:n},(_,i)=>({n:i+1}));(0,eval)(js);S.step='notes';S.nt=-1;save();render()}", [n, js])
        return pg.inner_text('#nopages') if pg.locator('#nopages').count() else ''
    check('every page used: no line', line(6), '')
    check('one page', line(7), 'No questions from page 7. Check this one yourself.')
    check('a row of pages', line(9), 'No questions from pages 7 to 9. Check these yourself.')
    check('single pages and a row', line(12, 'S.notes[0].topics[2].pages=[6,8]'), 'No questions from pages 7 and 9 to 12. Check these yourself.')
    check('my own card and steps count', line(9, "S.notes[0].cards={0:{own:[{id:'m1',q:'a',a:'b',pg:8}],next:2}};S.notes[0].topics[0].steps.pages=[9]"), 'No questions from page 7. Check this one yourself.')
    t = line(60, 'S.notes[0].topics[2].pages=Array.from({length:30},(_,i)=>i*2+2)'); check('a long list stays short', t.endswith('29 and 15 more. Check these yourself.'), True)
    check('the main button is on screen', ev(ON_SCREEN, '#next'), True); pg.close()

def results(browser, size):
    """Own notes: the list of results after every question of a way to study, the hard cards again, and finished topics on the roadmap."""
    pg = browser.new_page(viewport={'width': size[0], 'height': size[1]}, reduced_motion='reduce'); pg.set_default_timeout(10000)
    errors = []; pg.on('pageerror', lambda e: errors.append(str(e))); pg.route(re.compile('^https?://'), lambda r: r.abort()); pg.goto(URL); ev = pg.evaluate
    def check(name, ok):
        print(('PASS ' if ok else 'FAIL ') + f'[{size[0]}] results: {name}')
        if not ok: failed.append(name)
    paper = lambda: ev("document.querySelector('.nb,.paper').innerText"); board = lambda: pg.inner_text('.rlist'); T = ev('SAMPLE.findIndex(t=>t.steps)'); t = ev('SAMPLE')[T]; R = t['recall']; Q = t['questions']; S = t['steps']['items']
    tags = lambda: pg.eval_on_selector_all('.rlist em', 'x=>x.map(e=>e.textContent)'); step = lambda: ev('S.step')
    def go(p): ev("([p,T])=>nav(p,{nt:T})", [p, T])
    warm = lambda: pg.inner_text('.fc')
    def rate(i, words='some words I typed'):
        if pg.locator('#t').count(): pg.fill('#t', words); pg.click('#open')
        else: pg.click('#card')
        pg.click(f'[data-r="{i}"]')
    ev("()=>{S=fresh();N={};openSample()}")

    # Recall
    ev('S.typing=true'); go('nrecall'); rate(1, 'my <b>typed</b> words'); pg.click('#exit')
    check('not finished: no results yet', step() == 'notes' and pg.locator('#lookb').count() == 0)
    ev("()=>nav('nres',{lw:0})"); check('not finished: the page cannot be opened', step() == 'notes')
    go('nrecall'); [rate(2 if k == 0 else 0) for k in range(len(R) - 1)]; rate(2)
    want = ['Not yet', 'Almost'] + ['Got it'] * (len(R) - 2)
    check('Recall ends on the list: every question, how it went', step() == 'nres' and tags() == want and all(q['question'] in board() for q in R) and f'You got {len(R) - 2} of {len(R)}' in paper())
    check('on screen: the score, the main button, the hard cards button', all(ev(ON_SCREEN, x) for x in ('.nb h1', '.stw svg', '#teach', '#retry')) and 'hard cards' in pg.inner_text('#retry'))
    pg.click('[data-k="0"]'); check('a question shows my words, the answer and the page', all(x in paper() for x in (R[0]['question'], 'my <b>typed</b> words', R[0]['answer'], R[0]['quote'])) and pg.locator('[data-k="0"][aria-pressed=true]').count() == 1)
    pg.click('#score'); check('back to the score', 'your results' in paper()); pg.reload(); check('a refresh stays on the results', step() == 'nres' and tags() == want)
    pg.click('#retry'); check('the hard cards only', 'Card 1 of 2' in pg.inner_text('#count') and R[0]['question'] in warm())
    pg.fill('#t', 'half an answer'); pg.reload(); check('a refresh keeps the short round and my text', 'Card 1 of 2' in pg.inner_text('#count') and pg.input_value('#t') == 'half an answer')
    rate(0); rate(0); check('then the full list again, all right', step() == 'nres' and tags() == ['Got it'] * len(R) and pg.inner_text('#retry') == 'Practise again')
    pg.click('#retry'); check('Practise again asks every card', f'Card 1 of {len(R)}' in pg.inner_text('#count')); ev('S.typing=false')
    ev("()=>nav('nres',{lw:0})")
    pg.click('#add'); pg.fill('#t', 'My new card?'); pg.fill('#a', 'Yes'); pg.click('#save'); check('a new card opens the warm-up again', step() == 'notes' and not ev('allDone(S.notes[0],S.nt)[0]'))
    ev("T=>{delete S.notes[0].cards;S.notes[0].prog[T].got={...S.notes[0].prog[T].got,0:2};save()}", T); ev("()=>nav('nres',{lw:0})"); pg.click('#retry'); pg.click('#add'); pg.fill('#t', 'My new card?'); pg.fill('#a', 'Yes'); pg.click('#save')
    check('a card made in the short round joins it', 'of 2' in pg.inner_text('#count')); rate(0); rate(0); check('and is in the list', step() == 'nres' and len(tags()) == len(R) + 1 and 'My new card?' in board())
    pg.click('.rlist button:has-text("My new card?")'); check('my own card has no quote from the notes', 'undefined' not in paper() and 'of your notes:' not in paper() and 'Yes' in paper()); ev("()=>{delete S.notes[0].cards;save()}")

    # Put in order: the first try counts
    go('norder'); n = len(S); [pg.click(f'[data-s="{i}"]') for i in [1, 0] + list(range(2, n))]; pg.click('#chk'); pg.click('#fix'); [pg.click(f'[data-s="{i}"]') for i in range(n)]; pg.click('#chk')
    check('Put in order: the last page leads to the results', 'results' in pg.inner_text('#res')); pg.click('#res')
    check('the right order, and what was fixed', tags() == ['Fixed'] * 2 + ['Right first time'] * (n - 2) and [x for x in board().split('\n') if x[3:] in S] == [f'{i + 1}. {x}' for i, x in enumerate(S)])
    pg.click('#retry'); [pg.click(f'[data-s="{i}"]') for i in range(n)]; pg.click('#ans'); pg.click('#popyes'); pg.click('#popno'); pg.click('#chk'); pg.click('#res')
    check('a new round has its own result, and says that the answer was opened', tags() == ['Right first time'] * n and 'opened the answer' in paper())

    # Teach Bob: tries are counted, also after a refresh
    go('nteach'); odd = 'zzz qqq www xxx yyy zzz qqq'; pg.fill('#t', odd); pg.click('#tell'); pg.reload(); pg.fill('#t', Q[0]['answer']); pg.click('#tell')
    check('while teaching, old questions are not buttons', pg.locator('.fch .nums button').count() == 0 and pg.locator('.fch .nums .ok').count() == 1); pg.click('#next')
    for i in range(1, len(Q)):
        if i == len(Q) - 1: pg.click('#ans'); pg.click('#popyes'); pg.click('#popno')
        pg.fill('#t', Q[i]['answer']); pg.click('#tell'); i < len(Q) - 1 and pg.click('#next')
    check('Teach Bob: the last page leads to the roof', 'roof' in pg.inner_text('#next') and ev(ON_SCREEN, '#next')); pg.click('#next'); check('and the roof is fixed', step() == 'house' and 'You fixed my roof' in paper())
    go('notes'); pg.click('#lookb')
    check('tries, and an answer that was opened', tags() == ['2 tries'] + ['First try'] * (len(Q) - 2) + ['Saw the answer'])
    pg.click(f'[data-k="{len(Q) - 1}"]'); check('the new situation: my words and the answer', 'New situation' in paper() and 'What you told Bob' in paper() and Q[-1]['answer'] in pg.inner_text('.rlist li:last-child .ra'))
    check('nothing is changed by looking', ev("T=>{const p=S.notes[0].prog[T];return p.done>0&&!p.draft&&Object.keys(p.words).length}", T) == len(Q))
    pg.click('#exit'); check('Back opens the topics, and the topic says Bob knows it', step() == 'notes' and pg.locator('.top3.t').count() == 1)
    pg.click('#lookb'); pg.click('#retry'); check('Teach Bob again starts the questions', step() == 'nteach')
    journal(pg, 'Statistics'); pg.click('[data-look]'); a = step(); pg.click('#exit'); check('Look back in the journal, and Back to the same page', a == 'nres' and step() == 'card')

    # topics finished before this page existed: no first try is made up
    ev("T=>{const p=S.notes[0].prog[T];delete p.tries;delete p.words;delete p.ord;delete p.peek;save()}", T); ev("()=>nav('nres',{lw:2})"); a = tags(); left = pg.inner_text('.nb .jp.l'); pg.click('[data-k="0"]'); c = paper(); ev("()=>nav('nres',{lw:1})")
    check('older notes: Taught and In order, nothing more', a == ['Taught'] * len(Q) and 'first' not in left.lower() and 'What you told Bob' not in c and tags() == ['In order'] * n and 'first' not in pg.inner_text('.nb .jp.l').lower())
    ev("T=>{S.notes[0].prog[T].first=S.notes[0].prog[T].done=Date.now()-40*864e5;save()}", T); go('notes'); check('time to teach again: no Look back, and the button starts the review', pg.locator('#lookb').count() == 0 and 'Review with Bob' in pg.inner_text('#next')); pg.click('#next'); check('the review is the new situation', step() == 'nteach' and ev('topicNow().questions[N.at].new_situation'))
    check('no page errors ' + '; '.join(errors), not errors); pg.close()

with sync_playwright() as p:
    browser = getattr(p, args.browser).launch()
    GROUPS = [run, serious, rest, cards, ask_bob, symbols, skipped, results, map_moves]
    # Memory Palace has had no button since 27 Dec 2026, and a refresh there opens the map (closed() checks that).
    # Its old checks run only by name. The ones that refresh the page or use the old buttons fail until the page is opened again
    if args.only == 'palace': GROUPS = [palace]
    else: GROUPS += [mind_map, closed, tour, film, all_topics, demo_order, calendar, first_sounds, first_fixes, bug_hunt]
    for size in [tuple(map(int, args.size.split('x')))] if args.size else [(844, 390), (1280, 800)]:
        for f in GROUPS:
            if args.only and f.__name__ != args.only: continue
            try:
                if f is map_moves: [f(browser, size, m) for m in ('no-preference', 'reduce')]
                else: f(browser, size)
            except Exception as e:   # one group that stops does not hide the others
                print(f'FAIL [{size[0]}] {f.__name__} stopped at line {[x.lineno for x in __import__("traceback").extract_tb(e.__traceback__) if x.filename.endswith("test_pages.py")][-1]}: {str(e)[:300]}'); failed.append(f.__name__)
    browser.close()

print(f'\n{len(failed)} failed' if failed else '\nAll checks passed')
sys.exit(1 if failed else 0)
