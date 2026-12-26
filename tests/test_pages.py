"""The pages test_flow.py does not walk: every button, review dates, Recall, Teach Bob from notes, the map, Reset, copy log.
  python tests/test_pages.py                  phone sideways (844 x 390), then computer (1280 x 800)
  python tests/test_pages.py --size 568x320   one size only
  add --browser firefox or --browser webkit for another browser (first: python -m playwright install firefox webkit)
Runs the local file with the internet blocked.
"""
import argparse, pathlib, re, sys
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser(); ap.add_argument('--size'); ap.add_argument('--browser', default='chromium', choices=['chromium', 'firefox', 'webkit']); args = ap.parse_args()
URL = (pathlib.Path(__file__).resolve().parent.parent / 'index.html').as_uri()
TEXT = 'The default inner merge drops students with no submission, so keep all students with a left join on student_id.'
CASE = dict(pre={'0': 0, '1': 1}, guess='g', clues=[0, 1], diag=1, conf=3, text=TEXT, log=[{'what': 'guess', 'val': 'g'}])
PLANTS = dict(pre={'0': 0, '1': 2}, guess='g', locked=True, clues=[2], diag=None, conf=3, a='', b='', explain=False, apply=False, remember=False, tries=dict(teach=0, apply=0, remember=0),
              text='The dim lamp keeps sugar low. The heat makes them use sugar faster than they make it.')
# is the middle of this element really on screen, not scrolled away inside the board or the paper?
ON_SCREEN = """s=>{const e=[...document.querySelectorAll(s)].at(-1);if(!e)return false;const r=e.getBoundingClientRect(),x=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return !!x&&(e.contains(x)||x.contains(e)&&x.closest('.board,.in')===e.closest('.board,.in'))}"""
failed = []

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
            p=document.documentElement,go=document.querySelector('.box .go')?.getBoundingClientRect();
            return[...new Set(a.filter((x,i)=>a.indexOf(x)<i))].map(x=>'two elements share the ID '+x)
             .concat([...document.querySelectorAll('button')].filter(b=>b.offsetParent&&!b.disabled&&!b.onclick).map(b=>'no action: '+b.textContent))
             .concat(p.scrollWidth>innerWidth||p.scrollHeight>innerHeight?['the page scrolls']:[],go&&go.bottom>innerHeight?['main button off screen']:[])}""")]
        pg.click('#tut'); title = pg.inner_text('#poph'); pg.click('#popno')
        if step != 'home' and title == 'Home' or pg.locator('#pop').count(): bad.append(step + ': tutorial')
    check('every page: buttons, IDs, tutorial, fit ' + '; '.join(bad), not bad)
    if ev('phone()'):
        ev("go('home')"); pg.click('#tut'); check('phone tutorial speaks of the menu, not tabs', 'tabs' not in pg.inner_text('.tl')); pg.click('#popno')

    # the result of a click must be on screen, also on a phone
    start(step='pre'); pg.click('#q1 button >> nth=0'); seen('basics check, note for question 2', '#f1')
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
    ev("()=>{Object.defineProperty(navigator,'clipboard',{value:{writeText:async()=>{}},configurable:true})}"); pg.click('#copy'); pg.wait_for_selector('#msg p'); seen('log copied', '#msg p')
    ev("()=>{Object.defineProperty(navigator,'clipboard',{value:{writeText:()=>Promise.reject()},configurable:true})}"); pg.click('#copy'); pg.wait_for_selector('#msg textarea'); seen('copying blocked: the log as text', '#msg textarea')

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
    start(step='house', explain=True, apply=True, due=True); seen('Bob\'s Home: the state of the roof now', '.st.on span')
    ev("()=>{S.ok18=true;job={file:'a.pdf',bad:[2],topics:SAMPLE,pages:[1,2],thumbs:[1,2].map(n=>({n,img:'data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7'}))};go('upload')}")
    check('the page Bob cannot read stays inside its card', ev("(()=>{const c=document.querySelector('.pg.no');return c.scrollHeight<=c.clientHeight+1})()")); ev('job=null')

    # an island opens where the student stopped
    for saved, sel, want in [(dict(pre={'0': 0}), '#start', 'pre'), (dict(pre={'0': 0, '1': 1}), '#start', 'guess'), ({**CASE, 'diag': None}, '#start', 'case'), ({**CASE, 'conf': 0}, '#start', 'read'), (CASE, '#start', 'teach'),
                             (dict(CASE, explain=True, apply=True), '#start', 'pre'), (dict(pl=PLANTS), '#plants', 'pcase'), (dict(pl={**PLANTS, 'diag': 1}), '#plants', 'pteach')]:
        start(**saved, step='map'); pg.click(sel); got = ev('S.step'); check(f'island goes on at {want}', got == want)
    start(**CASE, step='card', last='case'); pg.click('#go'); check('Go to the case goes on where you stopped', ev('S.step') == 'teach')

    # no notes ready: the sample file opens from the upload page, without the tick box, and nothing is sent
    start(step='upload'); sent = []; pg.on('request', lambda r: sent.append(r.url)); seen('upload: Try a sample file', '#sample'); pg.click('#sample')
    check('upload: the sample opens, labelled, nothing is sent', ev('S.step') == 'notes' and 'Sample file' in pg.inner_text('#app') and not [u for u in sent if '/api/' in u or u.startswith('http')])
    ev("go('upload')"); pg.click('#sample'); check('upload: the sample is added only once', ev('S.notes.filter(x=>x.sample).length') == 1)

    # Recall, both ways: "Not yet" comes back once, and Bob only promises that when it is true
    for way, name in enumerate(['flashcards', 'typing']):
        sample('nrecall'); pg.click(f'#app [data-w="{way}"]'); says = []; asked = 0
        while pg.locator('#open').count():
            if way: pg.fill('#t', 'I remember something')
            pg.click('#open')
            if not asked: seen(f'{name}: how much did you remember', '#app [data-r="2"]')
            pg.click(f'#app [data-r="{2 if asked in (0, 3) else 0}"]'); says.append((pg.inner_text('#next'), 'again at the end' in pg.inner_text('.say'))); pg.click('#next'); asked += 1
        check(f'{name}: Not yet comes back once', asked == 4 and 'All 3 done, 2 remembered, 1 to try again' in pg.inner_text('#count'))
        check(f'{name}: no empty promise on the last card', says[0][1] and says[3] == ('Finish', False))

    # Teach Bob from notes, in words she does not know
    sample('nteach'); odd = 'zzz qqq www xxx yyy zzz qqq'
    pg.fill('#t', odd); pg.click('#tell'); seen('what Bob heard', '#app [data-own]'); pg.click('#app [data-own] >> nth=0'); check('own words are accepted', pg.locator('#next').count() == 1)
    while 'roadmap' not in pg.inner_text('#next'):
        pg.click('#next'); pg.fill('#t', odd); pg.click('#tell')
        while not pg.locator('#next').count(): pg.click('#app [data-own] >> nth=0')
    check('own words: topic taught, and no mix-up mark', ev('S.notes[0].prog[0].done>0&&!mixups().some(x=>x.set)'))
    ev("nav('nteach')"); pg.fill('#t', odd); pg.click('#tell'); check('an answer that stays wrong is a mix-up', ev('mixups().filter(x=>x.set)[0]?.n') == 1)

    # rename, island, remove
    sample('notes', -1); pg.click('#ren'); pg.fill('#nm', '<b>Stats</b>'); pg.click('#nmok'); check('rename, shown as plain text', '<b>Stats</b>' in pg.inner_text('.board'))
    pg.click('#isle'); pg.click('#pop [data-l="3"]'); pg.click('#popno'); check('island changed', ev('S.notes[0].theme') == 'snow' and 'snow' in pg.get_attribute('#isle img', 'src'))
    pg.click('#del'); pg.click('#popno'); kept = ev('S.notes.length'); pg.click('#del'); pg.click('#popyes'); check('remove asks first', kept == 1 and ev('S.notes.length===0&&S.step==="map"'))

    # 7 sets of notes, the last one is due
    ev("()=>{S.notes=[...Array(7)].map((_,i)=>({id:'k'+i,name:'Set '+(i+1),theme:'',prog:{},topics:SAMPLE,pages:[{n:1,t:'x'}]}));S.notes[6].prog[0]={got:{},order:false,at:0,done:Date.now()-4*DAY};mapAt=0;go('map')}")
    pg.click('#mynotes'); due = ev("!document.querySelector('[data-set=\"6\"]').closest('.pan').inert"); check('My notes opens where the due notes are', due)
    if not due: pg.click('#sr')
    pg.click('#app [data-set="6"]'); check('island 7 opens set 7', ev('noteSet().name') == 'Set 7')

    # review dates and exam
    start(step='card', explain=True, apply=True, last='case', doneAt=ev('Date.now()')); pg.click('#dates')
    rows = lambda: pg.eval_on_selector_all('.rv span', 'x=>x.map(y=>y.textContent)')
    pg.click('#p0'); later = rows()[0]; pg.click('#m0'); pg.click('#m0'); check('move a review date', [later, rows()[0]] == ['In 4 days', 'In 2 days'])
    pg.click('#addx'); pg.click('#xp'); pg.reload(); check('exam saved, later reviews stop', rows()[2:] == ['None, your exam is over by then', 'In 11 days'])
    pg.click('#delx'); check('exam removed', rows()[2:] == ['In 14 days', 'No date yet'])
    pg.click('#back'); check('Back to my journal', ev('S.step') == 'card')
    ev("go('map')"); pg.click('#stuckbtn'); pg.click('#back'); check('Back to the island map', ev('S.step') == 'map')
    if ev('phone()'):
        for path, first in [(['papply', 'pteach', 'pread', 'pdiag', 'pcase', 'pguess', 'ppre', 'map'], 'plants'), (['remember', 'card', 'apply', 'teach', 'read', 'diag', 'case', 'guess', 'pre', 'map'], 'case')]:
            start(**CASE, explain=True, apply=True, step=path[0], last=first, pl={**PLANTS, 'diag': 1, 'explain': True}); got = path[:1]
            while pg.locator('#back').is_visible() and len(got) < 12: pg.click('#back'); got.append(ev('S.step'))
            check(f'phone Back goes one step at a time: {first}', got == path)

    # reset: asks first, clears the answers, keeps the notes
    sample('map'); ev("()=>{S.explain=true;S.exam=1;S.dates={case:[1,2,3]};S.notes[0].prog[0]={got:{},done:1};go('map')}")
    pg.click('#reset'); pg.click('#popno'); kept = ev('S.explain'); pg.click('#reset'); pg.click('#popyes'); pg.reload()
    check('reset asks first, keeps the notes', kept and ev('!S.explain&&!S.exam&&!S.dates&&S.notes.length===1&&!Object.keys(S.notes[0].prog).length'))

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
    ev("localStorage.setItem(KEY,JSON.stringify({step:'diag',diag:9}))"); pg.reload(); check('damaged progress opens the first page', ev('S.step') == 'home' and pg.locator('#explore').count() == 1)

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

def map_moves(browser, size, motion):
    """The island map has two layers, background and islands. Opened from another page it stands still at once; on the map both layers slide together."""
    pg = browser.new_page(viewport={'width': size[0], 'height': size[1]}, reduced_motion=motion); pg.set_default_timeout(10000)
    errors = []; pg.on('pageerror', lambda e: errors.append(str(e)))
    pg.route(re.compile('^https://'), lambda r: r.abort()); pg.goto(URL)
    def press(setup, sel):   # press the button like a person does (it has the focus), then look at once: how many layers slide, and are they in the same place
        pg.evaluate("s=>{S=fresh();N={};mapAt=0;openSample();(0,eval)(s);document.getAnimations().forEach(a=>{try{a.finish()}catch{}})}", setup)
        if sel == '#navMap' and not pg.is_visible(sel): pg.click('#menu')
        return pg.evaluate("""s=>{const b=document.querySelector(s);b.focus();b.click();const T=[...document.querySelectorAll('main .track')],x=T.map(t=>Math.round(new DOMMatrix(getComputedStyle(t).transform).m41));
            return{step:S.step,at:mapAt,slides:document.getAnimations().filter(a=>a.transitionProperty==='transform'&&T.includes(a.effect.target)).length,together:x.length===2&&x[0]===x[1],moved:x[0]<0}}""", sel)
    name = lambda t: f'[{size[0]}{", less motion" if motion == "reduce" else ""}] map: {t}'
    def check(t, ok):
        print(('PASS ' if ok else 'FAIL ') + name(t))
        if not ok: failed.append(name(t))
    for t, setup, sel in [('Go to my notes in the journal', "S.last='notes';go('card')", '#go'), ('Go to the islands on Home', "mapAt=1;go('home')", '#explore'), ('Back from My mix-ups', "mapAt=1;nav('stuck',{back:'map'})", '#back'),
                          ('Island Map tab', "mapAt=1;go('card')", '#navMap'), ('Island Map tab from the notes', "mapAt=1;openSet(S.notes[0])", '#navMap')]:
        check(t + ': the notes islands are there at once', press(setup, sel) == dict(step='map', at=1, slides=0, together=True, moved=True))
    for t, at, sel in [('My notes island', 0, '#mynotes'), ('right arrow', 0, '#sr'), ('left arrow', 1, '#sl')]:
        r = press(f"mapAt={at};go('map')", sel)
        check(t + (': no slide' if motion == 'reduce' else ': both layers slide together'), r['together'] and r['at'] == 1 - at and r['slides'] == (0 if motion == 'reduce' else 2))
    check('no page errors', not errors); pg.close()

with sync_playwright() as p:
    browser = getattr(p, args.browser).launch()
    for size in [tuple(map(int, args.size.split('x')))] if args.size else [(844, 390), (1280, 800)]:
        run(browser, size)
        for motion in ('no-preference', 'reduce'): map_moves(browser, size, motion)
    browser.close()

print(f'\n{len(failed)} failed' if failed else '\nAll checks passed')
sys.exit(1 if failed else 0)
