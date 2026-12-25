"""Build graphify-out/ for this repo:  python tools/graph.py

graphify cannot read the script inside index.html, so this copies it out first
(same line numbers), then adds links graphify does not know: pages, navigation,
pictures, docs, prompts, tables and commits. No AI is used and nothing is sent anywhere.
Every added link comes from a text match, so a name mentioned in passing counts too.
"""
import json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'graphify-out'

try:
    import graphify  # noqa: F401
except ImportError:
    # graphify usually lives in its own pipx or uv environment: run again with that Python
    homes = [subprocess.run([shutil.which('pipx'), 'environment', '--value', 'PIPX_LOCAL_VENVS'],
                            capture_output=True, text=True).stdout.strip()] if shutil.which('pipx') else []
    if shutil.which('uv'):
        homes.append(subprocess.run(['uv', 'tool', 'dir'], capture_output=True, text=True).stdout.strip())
    found = [p for h in homes if h for p in (Path(h, 'graphifyy/Scripts/python.exe'), Path(h, 'graphifyy/bin/python')) if p.exists()]
    if not found or os.environ.get('GRAPH_RERUN'):
        sys.exit('graphify not found. Install it with: pipx install graphifyy')
    sys.exit(subprocess.run([str(found[0]), __file__], env={**os.environ, 'GRAPH_RERUN': '1'}).returncode)

from graphify.analyze import god_nodes, suggest_questions, surprising_connections
from graphify.build import build_from_json
from graphify.cluster import cluster, score_all
from graphify.diagnostics import diagnose_extraction
from graphify.export import to_json
from graphify.extract import extract
from graphify.report import generate


def git(*a):
    return subprocess.run(['git', *a], cwd=ROOT, capture_output=True, text=True, encoding='utf-8', check=True).stdout


files = [f for f in git('ls-files', '-co', '--exclude-standard').splitlines() if (ROOT / f).exists()]
text = {f: (ROOT / f).read_text(encoding='utf-8') for f in files if f.endswith(('.html', '.js', '.mjs', '.py', '.md', '.sql'))}
lines = text['index.html'].split('\n')
start, end = lines.index('<script>'), len(lines) - 1 - lines[::-1].index('</script>')

# 1. Functions and calls, from graphify itself
with tempfile.TemporaryDirectory() as t:
    t = Path(t).resolve()
    code = {'index.js': '\n'.join([''] * (start + 1) + lines[start + 1:end])}
    code.update({f: s for f, s in text.items() if f.endswith(('.js', '.mjs', '.py'))})
    for f, s in code.items():
        (t / f).parent.mkdir(parents=True, exist_ok=True)
        (t / f).write_text(s, encoding='utf-8')
    got = extract([t / f for f in code], cache_root=t / 'cache', root=t)

nodes, edges = {}, []
for n in got['nodes']:
    f = str(n.get('source_file') or '').replace('\\', '/')
    n['source_file'] = 'index.html' if f == 'index.js' else f
    if n['label'] == 'index.js':
        n['label'] = 'index.html'
    nodes[n['id']] = n
for e in got['edges']:
    if e.get('source_file') == 'index.js':
        e['source_file'] = 'index.html'
    if e['source'] in nodes and e['target'] in nodes:
        edges.append(e)


def node(i, label, kind, f, line=1):
    nodes.setdefault(i, dict(id=i, label=label, file_type=kind, source_file=f, source_location=f'L{line}'))
    return i


seen = {(e['source'], e['target']) for e in edges}


def link(a, b, rel, f, line=1):
    if a != b and (a, b) not in seen and (b, a) not in seen:  # the graph keeps one link per pair
        seen.add((a, b))
        edges.append(dict(source=a, target=b, relation=rel, confidence='EXTRACTED',
                          source_file=f, source_location=f'L{line}', weight=1.0))


# 2. One node per file
at = {}
for f in files:
    own = [i for i, n in nodes.items() if n['source_file'] == f and n['label'] == Path(f).name]
    kind = 'image' if f.endswith(('.webp', '.svg', '.png')) else 'code' if f in text and not f.endswith('.md') else 'document'
    at[f] = own[0] if own else node('file:' + f, f, kind, f)

# 3. Pages, and what each block of the script opens, calls and shows
script = range(start + 1, end)
pages = {m[1]: n for n in script if (m := re.match(r'V\.(\w+)\s*=', lines[n]))}
for p, n in pages.items():
    node('page:' + p, 'V.' + p, 'code', 'index.html', n + 1)
    link(at['index.html'], 'page:' + p, 'contains', 'index.html', n + 1)
fn = {n['label'][:-2]: i for i, n in nodes.items() if n['source_file'] == 'index.html' and n['label'].endswith('()')}
owner = at['index.html']
for n in script:
    s = lines[n]
    if m := re.match(r'V\.(\w+)\s*=', s):
        owner = 'page:' + m[1]
    elif m := re.match(r'(?:async\s+)?function\s+(\w+)', s):
        owner = fn.get(m[1], at['index.html'])
    elif re.match(r'(?:const|let|var)\s', s):
        owner = at['index.html']
    for p in re.findall(r'\b(?:go|nav)\(\s*["\'](\w+)["\']', s):
        if p in pages:
            link(owner, 'page:' + p, 'opens', 'index.html', n + 1)
    if owner.startswith('page:'):
        for c in set(re.findall(r'(?<![\w.])(\w+)\(', s)) & fn.keys():
            link(owner, fn[c], 'calls', 'index.html', n + 1)
    for f in files:
        if f.startswith('art/') and Path(f).name in s:
            link(owner, at[f], 'shows', 'index.html', n + 1)
    if '/api/notes' in s and 'fetch(' in s:
        link(owner, at['api/notes.js'], 'requests', 'index.html', n + 1)
for n, s in enumerate(lines[:start + 1]):
    for f in files:
        if f.startswith('art/') and f in s:
            link(at['index.html'], at[f], 'loads', 'index.html', n + 1)

# 4. Tables
for f in [f for f in text if f.endswith('.sql')]:
    for n, s in enumerate(text[f].split('\n')):
        if m := re.match(r'\s*create table (?:if not exists )?(?:public\.)?(\w+)', s, re.I):
            link(at[f], node('table:' + m[1], 'table ' + m[1], 'code', f, n + 1), 'contains', f, n + 1)

# 5. Docs and prompts: files, pages and functions they name in `code`
names = {**{'V.' + p: 'page:' + p for p in pages}, **{p: 'page:' + p for p in pages}, **{c + '()': i for c, i in fn.items()}}
for f in [f for f in text if f.endswith('.md')]:
    for n, s in enumerate(text[f].split('\n')):
        for g in files:
            if g != f and re.search(r'(?<![\w/.-])' + re.escape(g) + r'(?![\w-])', s):
                link(at[f], at[g], 'mentions', f, n + 1)
        for c in re.findall(r'`([^`]+)`', s):
            if c in names:
                link(at[f], names[c], 'mentions', f, n + 1)

# 6. Commits and the files they changed
for block in git('log', '--no-merges', '--name-only', '--format=%x00%h%x09%ad%x09%s', '--date=short').split('\0')[1:]:
    head, *changed = block.strip().split('\n')
    h, day, subject = head.split('\t', 2)
    c = node('commit:' + h, f'{h} {subject}', 'document', 'git log', 1)
    nodes[c]['date'] = day
    for f in changed:
        if f in at:
            link(c, at[f], 'changed', f)

data = dict(nodes=list(nodes.values()), edges=edges, hyperedges=[], input_tokens=0, output_tokens=0)
bad = [e for e in edges if e['source'] not in nodes or e['target'] not in nodes]
assert not bad, bad[:3]
lost = {p for s in lines for p in re.findall(r'\b(?:go|nav)\(\s*["\'](\w+)["\']', s)} - pages.keys()
assert not lost, f'index.html opens pages that do not exist: {lost}'

G = build_from_json(data, root=str(ROOT))
groups = cluster(G)
degree = dict(G.degree())
labels = {c: 'Around ' + G.nodes[max(m, key=degree.get)].get('label', str(c)) for c, m in groups.items()}
OUT.mkdir(exist_ok=True)
to_json(G, groups, str(OUT / 'graph.json'), force=True, community_labels=labels)
detected = dict(total_files=len(files), total_words=sum(len(s.split()) for s in text.values()), files={}, skipped_sensitive=[])
(OUT / 'GRAPH_REPORT.md').write_text(
    generate(G, groups, score_all(G, groups), labels, god_nodes(G), surprising_connections(G, groups),
             detected, dict(input=0, output=0), '.', suggested_questions=suggest_questions(G, groups, labels)), encoding='utf-8')
(OUT / '.graphify_labels.json').write_text(json.dumps({str(k): v for k, v in labels.items()}), encoding='utf-8')
subprocess.run([sys.executable, '-m', 'graphify', 'export', 'html'], cwd=ROOT, check=True)
health = diagnose_extraction(data, directed=False, root=str(ROOT))
print({k: v for k, v in health.items() if k.endswith('_edges') and isinstance(v, int)})
print(f'{G.number_of_nodes()} nodes, {G.number_of_edges()} links, {len(pages)} pages, {len(groups)} groups -> graphify-out/graph.html')
