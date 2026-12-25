"""Run after a scan check (docs/SCAN_CHECK_PLAN.md). Names of persons in a unit's documents LO to HI that no entry of
reference/people.yml or the long list finds, marked NEW where the German before the check (commit BASE) lacked the
word; and the register mentions gained and lost since BASE.

    python pipeline/review/names_after_check.py oe1bu9454 213 279 054890319
"""
import io, sys, re, glob, json, yaml, subprocess, collections
sys.path[:0] = ['pipeline/build', 'pipeline', '.']
import entities
UNIT, LO, HI, BASE = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
P = entities.load_people()


def hits(t):
    return [s for s, d, rx in P if rx.search(t)]


def show(p):
    return subprocess.run(['git', 'show', f'{BASE}:{p}'], capture_output=True).stdout.decode('utf-8')


GEN = re.compile(r'^(König|Kayser|Fürst|Ewr|Ewer|Euer|Ew |Se|Sr|Prinz|Pr\[|K |K\[|Cur|Herz|herz|Queen|Justiz|Staats|Gnädig|Souver|Rus|A:|B$|N$|Fr\.|R Kay|B\.)')
out = {}
for f in sorted(glob.glob(f'site/_data/translations/{UNIT}-*.yml')):
    k = f.replace('\\', '/').split('-')[-1][:-4]
    n = int(re.match(r'\d+', k).group())
    if not LO <= n <= HI:
        continue
    old = show(f'dataset/text/{UNIT}-{k.lstrip(chr(48))}.txt').replace('ſ', 's')
    for s in yaml.safe_load(io.open(f, encoding='utf-8'))['segments']:
        for x in s.get('names') or []:
            de = x['de'].replace('ſ', 's')
            if x.get('kind') == 'person' and not hits(x['de']) and not hits(x['en']) and not GEN.match(x['de']):
                out.setdefault(x['en'], []).append((k, x['de'], 'NEW' if de not in old else 'old'))
print('--- unregistered')
for a, b in out.items():
    print(a, '|', b)


def ment(txt):
    r = set()
    for e in json.loads(txt):
        for m in e['mentions']:
            u = m['uid']
            q = re.match(UNIT + r'-(\d+)', u)
            if q and LO <= int(q.group(1)) <= HI:
                r.add((e['entity'], u.split('-')[1]))
    return r


a = ment(show('dataset/index/people.json'))
b = ment(io.open('dataset/index/people.json', encoding='utf-8').read())
print('--- gained', sorted(b - a))
print('--- lost', sorted(a - b))
