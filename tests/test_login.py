"""Accounts: log in, save online, log out, two computers. Supabase is replaced by a small stand-in, so nothing is sent.
  python tests/test_login.py                  the three sizes
  python tests/test_login.py --size 568x320   one size only
  python tests/test_login.py --shots DIR      also saves pictures of the pages
"""
import argparse, json, pathlib, re, sys
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser(); ap.add_argument('--size'); ap.add_argument('--shots'); args = ap.parse_args()
URL = (pathlib.Path(__file__).resolve().parent.parent / 'index.html').as_uri()
failed = []

class Fake:
    """as much of Supabase as the game uses"""
    def __init__(self): self.users, self.saves, self.off, self.lose, self.ended, self.confirm, self.sent = {}, {}, False, False, False, False, []
    def __call__(self, route):
        q = route.request; path = q.url.split('supabase.test')[1]; body = json.loads(q.post_data) if q.post_data else {}
        head = {'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*'}
        def say(status, d=None): route.fulfill(status=status, headers=head, content_type='application/json', body='' if d is None else json.dumps(d))
        if q.method == 'OPTIONS': return say(200)
        if self.off: return route.abort()
        self.sent.append((q.method, path, q.post_data or ''))
        def session(mail): return dict(access_token='t:' + mail, refresh_token='r:' + mail, expires_in=3600, user=dict(id='id-' + mail, email=mail, user_metadata=self.users[mail][1]))
        if path.startswith('/auth/v1/signup'):
            if body['email'] in self.users: return say(422, dict(error_code='user_already_exists'))
            self.users[body['email']] = (body['password'], body['data']); return say(200, dict(id='x') if self.confirm else session(body['email']))
        if 'grant_type=password' in path:
            return say(200, session(body['email'])) if self.users.get(body['email'], [0])[0] == body['password'] else say(400, dict(error_code='invalid_credentials'))
        if 'grant_type=refresh_token' in path: return say(400, dict(error_code='refresh_token_not_found')) if self.ended else say(200, session(body['refresh_token'][2:]))
        if path.startswith('/auth/v1/logout'): return say(204)
        mail = q.headers.get('authorization', '')[len('Bearer t:'):]; uid = 'id-' + mail
        if mail not in self.users: return say(401, dict(code='PGRST301'))
        if path.endswith('/delete_me'): self.users.pop(mail); self.saves.pop(uid, None); return say(204)
        if q.method == 'GET': return say(200, [self.saves[uid]] if uid in self.saves else [])
        if q.method == 'POST':
            if uid in self.saves: return say(409, dict(code='23505'))
            self.saves[uid] = body; return say(201)
        if uid not in self.saves or f"rev=eq.{self.saves[uid]['rev']}&" not in path: return say(200, [])
        self.saves[uid] = body
        if self.lose: self.lose = False; return route.abort()
        say(200, [dict(rev=body['rev'])])

def run(browser, w, h):
    def check(name, ok):
        print(('PASS ' if ok else 'FAIL ') + f'[{w}] ' + name)
        if not ok: failed.append(name)
    errors = []
    def computer(fake, on=True):
        pg = browser.new_context(viewport={'width': w, 'height': h}, reduced_motion='reduce', device_scale_factor=2 if args.shots else 1).new_page(); pg.set_default_timeout(8000); pg.on('pageerror', lambda e: errors.append(str(e)))
        pg.route('https://**', lambda r: r.abort()); pg.route('https://supabase.test/**', fake)
        pg.route('**/index.html', lambda r: r.fulfill(content_type='text/html; charset=utf-8', body=PAGE if on else OFF))
        pg.goto(URL); return pg
    def shot(pg, name):
        if args.shots: pg.wait_for_timeout(300); pg.screenshot(path=f'{args.shots}/{name}-{w}.png')
    def fill(pg, mail, word, nick=None):
        if nick is not None: pg.fill('#lnick', nick)
        pg.fill('#lmail', mail); pg.fill('#lpass', word); pg.click('#lgo')
    def login(pg, mail, word): pg.click('#login'); fill(pg, mail, word)
    def saved(pg): pg.evaluate('T.push()'); pg.wait_for_function('!T.auth().dirty')
    FITS = "()=>{const b=document.querySelector('#pop>div').getBoundingClientRect(),p=document.querySelector('#pop>div'),d=document.documentElement;return b.top>=0&&b.left>=0&&b.bottom<=innerHeight&&b.right<=innerWidth&&p.scrollHeight<=p.clientHeight+1&&d.scrollHeight<=innerHeight&&d.scrollWidth<=innerWidth}"

    # switched off: nothing about accounts, nothing is sent
    fake = Fake(); pg = computer(fake, on=False); check('switched off: no login button', pg.locator('#login').count() == 0 and pg.locator('#demo').count() == 1)
    pg.fill('#user', 'Kim'); pg.click('#begin'); pg.click('#skip'); pg.evaluate('settings(1)'); check('switched off: Settings has no account row', pg.locator('#lin, #delme').count() == 0 and not fake.sent); pg.context.close()

    # a new account from the first page
    pg = computer(fake); ev = pg.evaluate; shot(pg, 'home')
    check('first page: nickname, demo and log in fit', ev("()=>['#begin','#demo','#login'].every(s=>{const r=document.querySelector(s).getBoundingClientRect(),x=document.elementFromPoint(r.left+r.width/2,r.bottom-4);return r.bottom<=innerHeight&&x&&x.closest('button')===document.querySelector(s)})&&document.documentElement.scrollHeight<=innerHeight"))
    pg.click('#login'); check('the login window fits', ev(FITS)); shot(pg, 'login'); pg.click('#lother'); check('the new account window fits', ev(FITS)); shot(pg, 'create')
    check('it says what is saved online', 'Not your file' in pg.inner_text('#lsay')); n = len(fake.sent)
    fill(pg, 'kim@example.com', 'longenough', ''); a = pg.inner_text('#lsay'); fill(pg, 'kim', 'longenough', 'Kim'); b = pg.inner_text('#lsay'); fill(pg, 'kim@example.com', 'short', 'Kim'); c = pg.inner_text('#lsay')
    check('missing nickname, wrong email, short password: a clear message, nothing sent', 'nickname' in a and 'email' in b and '8 letters' in c and len(fake.sent) == n)
    fake.off = True; fill(pg, 'kim@example.com', 'longenough', 'Kim'); pg.wait_for_function("/internet/.test($('lsay').textContent)"); check('no internet: a clear message, and nobody is logged in', not ev('S.acct') and ev('T.auth()===null')); fake.off = False
    pg.click('#lgo'); pg.wait_for_selector('#skip'); pg.click('#skip'); saved(pg)
    check('a new account opens an empty house and is saved online', ev("S.name==='Kim'&&S.acct==='id-kim@example.com'") and fake.saves['id-kim@example.com']['rev'] >= 1)
    # notes: what goes online and what does not
    ev("""()=>{S.notes=[{id:'n1',name:'My notes',theme:'',pages:[{n:1,img:'data:PICTURE'}],topics:JSON.parse(JSON.stringify(sampleSet().topics)),prog:{},pgText:{1:'SECRET WORDS'}}];save()}""" if ev("typeof sampleSet==='function'") else
       """()=>{openSample();const n=JSON.parse(JSON.stringify(S.notes[0]));n.id='n1';n.name='My notes';delete n.sample;delete n.demo;n.pages=[{n:1,img:'data:PICTURE'}];n.pgText={1:'SECRET WORDS'};S.notes=[n];go('map');save()}""")
    saved(pg); body = json.dumps(fake.saves['id-kim@example.com']); everything = ''.join(x[2] for x in fake.sent)
    check('the notes are online, the page pictures and words are not', 'My notes' in body and 'PICTURE' not in everything and 'SECRET' not in everything)
    pg.reload(); check('a refresh keeps the login', ev("S.acct&&S.notes.length===1")); ev('settings(1)'); check('Settings says who is logged in, and that it is online', 'logged in as Kim' in pg.inner_text('#spane') and 'Saved online' in pg.inner_text('#spane')); shot(pg, 'settings')
    pg.click('#popx')
    def journal(): ev("go('card')"); pg.locator('#app button:visible', has_text='My notes').first.click(); pg.wait_for_timeout(300); return pg.inner_text('#app')
    a = journal(); shot(pg, 'journal'); check('My journal tells a logged-in student what is saved online', 'saved online' in a and 'this browser only' not in a and 'keeps no copy' not in a); ev("go('map')"); saved(pg)

    # a second computer
    two = computer(fake); login(two, 'kim@example.com', 'wrongpass'); two.wait_for_function("/Wrong email or password.*Create an account/.test($('lsay').textContent)"); check('wrong password: a clear message that fits', two.evaluate(FITS))
    two.fill('#lpass', 'longenough'); two.click('#lgo'); two.wait_for_function("S.step==='map'"); check('another computer finds the same notes', two.evaluate("S.name==='Kim'&&S.notes[0].name==='My notes'"))
    two.evaluate("S.notes[0].name='Changed on two';save()"); saved(two); pg.reload(); pg.wait_for_function("S.notes[0].name==='Changed on two'")
    check('the first computer takes the newer work, and still has its pictures and words', ev("S.notes[0].pages[0].img==='data:PICTURE'&&S.notes[0].pgText[1]==='SECRET WORDS'"))
    # both changed something
    two.evaluate("S.notes[0].name='Two again';save()"); saved(two); ev("go('map');S.notes[0].name='One again';save();T.push()"); pg.wait_for_selector('#popyes'); check('both changed: the game asks, and overwrites nothing', fake.saves['id-kim@example.com']['data']['notes'][0]['name'] == 'Two again'); check('the question fits', ev(FITS)); shot(pg, 'both')
    pg.click('#popno'); pg.wait_for_function('!T.auth().dirty'); check('keep the one in this browser', fake.saves['id-kim@example.com']['data']['notes'][0]['name'] == 'One again')
    two.evaluate("go('map');S.notes[0].name='Two third';save();T.push()"); two.wait_for_selector('#popyes'); two.click('#popyes'); check('keep the one saved online', two.evaluate("S.notes[0].name==='One again'"))
    fake.lose = True; ev("S.notes[0].name='Lost reply';save();T.push()"); ev("T.push()"); pg.wait_for_function('!T.auth().dirty'); check('the reply gets lost: no wrong question', pg.locator('#popyes').count() == 0 and fake.saves['id-kim@example.com']['data']['notes'][0]['name'] == 'Lost reply')

    # the demo in between
    ev("T.enter(true)"); pg.wait_for_function('S.demo'); ev("go('home')"); pg.click('#login'); check('from the demo back to the account', ev("S.acct&&!S.demo&&S.notes[0].name==='Lost reply'")); saved(pg); check('the demo never goes online', not fake.saves['id-kim@example.com']['data'].get('demo'))
    # reset keeps the account
    ev('settings(1)'); pg.click('#reset'); pg.click('#popyes'); check('Reset stays in the account', ev("S.acct&&S.name==='Kim'&&S.notes.length===1")); saved(pg)

    # logging out
    fake.off = True; ev("S.guess='unsaved';save()"); ev("go('home')"); pg.click('#switch'); pg.wait_for_function("/Not saved online yet/.test($('poph')?.textContent)"); check('log out without internet: a warning first', True); pg.click('#popno'); check('stay logged in: nothing is lost', ev("S.acct&&S.guess==='unsaved'"))
    BIG = "bigDo('readonly',o=>o.count()).then(r=>r?.result??r)"
    ev("bigDo('readwrite',o=>{o.put('x',['n1',1])})"); before = ev(BIG)
    fake.off = False; pg.click('#switch'); pg.wait_for_selector('#user'); check('logged out: the work is online, and no trace stays in this browser', before == 1 and ev(BIG) == 0 and fake.saves['id-kim@example.com']['data']['guess'] == 'unsaved' and ev("!JSON.stringify(localStorage).includes('kim@')&&!JSON.stringify(localStorage).includes('Lost reply')"))

    # a nickname's progress moves into a new account
    pg.fill('#user', 'Lee'); pg.click('#begin'); pg.click('#skip'); ev("S.guess='from before';save();settings(1)"); check('the row in Settings', pg.locator('#lin').count() == 1); shot(pg, 'settings-nick'); pg.click('#lin'); pg.click('#lother'); check('the nickname is filled in', pg.input_value('#lnick') == 'Lee')
    fill(pg, 'kim@example.com', 'longenough', 'Lee'); pg.wait_for_function("/has an account/.test($('lsay').textContent)"); check('this email is taken: a clear message', True)
    pg.fill('#lmail', 'lee@example.com'); pg.click('#lgo'); pg.wait_for_function("S.acct"); saved(pg); check('the progress moves into the account', fake.saves['id-lee@example.com']['data']['guess'] == 'from before' and ev("localStorage.getItem('remembered-v1-own:lee')===null"))
    # the login ends
    fake.ended = True; ev("T.setAuth({exp:0});S.guess='later';save();T.push()"); pg.wait_for_function('T.auth().out'); ev('settings(1)'); check('the login ended: Settings asks to log in again, the work stays', 'login has ended' in pg.inner_text('#spane') and ev("S.guess==='later'"))
    fake.ended = False; pg.click('#lin'); fill(pg, 'lee@example.com', 'longenough'); pg.wait_for_function('!T.auth().out&&!T.auth().dirty'); check('after that the work goes online', fake.saves['id-lee@example.com']['data']['guess'] == 'later')
    # delete
    ev('settings(1)'); pg.click('#delme'); check('the delete question fits', ev(FITS)); pg.click('#popyes'); pg.wait_for_function('!S.acct'); check('deleted online, the progress stays here under the nickname', 'lee@example.com' not in fake.users and 'id-lee@example.com' not in fake.saves and ev("S.name==='Lee'&&S.guess==='later'&&T.auth()===null"))
    # an email that must be confirmed first
    pg.click('#popx'); ev("T.switchPlayer()"); fake.confirm = True; pg.click('#login'); pg.click('#lother'); fill(pg, 'sam@example.com', 'longenough', 'Sam'); pg.wait_for_function("/Open the email/.test($('lsay').textContent)"); check('an email to confirm: the game says so', not ev('S.acct'))
    fake.confirm = False; pg.click('#lother'); fill(pg, 'sam@example.com', 'longenough'); pg.wait_for_function("S.acct"); check('then the login works, with the nickname', ev("S.name==='Sam'"))
    # window closed while waiting
    check('only the publishable key is used, no Gemini', all('/api/' not in x[1] for x in fake.sent)); check(f'no page errors {errors}', not errors)
    pg.context.close(); two.context.close()

PAGE = pathlib.Path(__file__).resolve().parent.parent.joinpath('index.html').read_text(encoding='utf-8')
# the address of the stand-in goes in the place of the real one, and T lets the tests call the parts that are inside the block
PAGE, n = re.subn(r'let CLOUD=\{url:"[^"]*",key:"[^"]*"\},', 'let CLOUD={url:"https://supabase.test",key:"sb_publishable_test"},', PAGE); assert n == 1
PAGE, n = re.subn(r'\nsetTimeout\(meet\);', '\nwindow.T={auth,setAuth,push,enter,switchPlayer};setTimeout(meet);', PAGE); assert n == 1
OFF = PAGE.replace('url:"https://supabase.test",key:"sb_publishable_test"', 'url:"",key:""')
with sync_playwright() as p:
    b = p.chromium.launch()
    for s in ([args.size] if args.size else ['1280x800', '844x390', '568x320']): run(b, *map(int, s.split('x')))
    b.close()
print(f"\n{len(failed)} failed: {failed}" if failed else '\nAll checks passed'); sys.exit(bool(failed))
