# Shows, page by page, the lines on which two readers differ. usage: python compare.py A B
import difflib
import io
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')


def pages(path):
    out, key = {}, None
    for line in io.open(path, encoding='utf-8').read().split('\n'):
        if line.startswith('== '):
            key = line[3:].strip()
            out.setdefault(key, [])
        elif key and line.strip():
            out[key].append(line.strip())
    return out


def norm(s):
    return re.sub(r'\[\?\]', '', s).replace(':', '.').replace('  ', ' ').strip()


a, b = pages(sys.argv[1]), pages(sys.argv[2])
for k in sorted(set(a) | set(b)):
    x, y = a.get(k, []), b.get(k, [])
    print('=====', k, len(x), len(y))
    sm = difflib.SequenceMatcher(a=[norm(s) for s in x], b=[norm(s) for s in y], autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        for i in range(i1, i2):
            print('  A%02d %s' % (i + 1, x[i]))
        for j in range(j1, j2):
            print('  B%02d %s' % (j + 1, y[j]))
        print()
