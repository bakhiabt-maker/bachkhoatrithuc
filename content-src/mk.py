# Ghi bài viết từ dữ liệu Python sang Markdown (dùng khi biên tập viết tay hàng loạt)
import json, re, os, unicodedata, datetime
from urllib.parse import unquote
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ART = os.path.join(ROOT, 'src/content/articles')

def slugify(s):
    s = unicodedata.normalize('NFD', s.lower()).replace('đ', 'd')
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')[:80].rstrip('-')

def q(s):
    return json.dumps(s, ensure_ascii=False)

def W(name):
    """Nguồn Wikipedia tiếng Việt"""
    return ('Wikipedia – ' + unquote(name).replace('_', ' '), 'https://vi.wikipedia.org/wiki/' + name)

def E(name):
    """Nguồn Wikipedia tiếng Anh"""
    return ('Wikipedia (English) – ' + unquote(name).replace('_', ' '), 'https://en.wikipedia.org/wiki/' + name)

def write(items, start_date, per_day=3):
    d = datetime.date.fromisoformat(start_date)
    n = 0
    for i, a in enumerate(items):
        date = d - datetime.timedelta(days=i // per_day)
        slug = a.get('slug') or slugify(a['t'])
        path = os.path.join(ART, slug + '.md')
        if os.path.exists(path):
            print('BỎ QUA (đã có):', slug)
            continue
        fm = [f"title: {q(a['t'])}", f"description: {q(a['d'])}", f"date: {date.isoformat()}",
              f"category: {a['c']}", f"imageQuery: {q(a['img'])}", 'tags:']
        fm += [f"  - {q(t)}" for t in a['tags']]
        fm += ['sources:']
        for name, url in a['src']:
            fm += [f"  - name: {q(name)}", f"    url: {q(url)}"]
        with open(path, 'w') as fh:
            fh.write('---\n' + '\n'.join(fm) + '\n---\n\n' + a['b'].strip() + '\n')
        n += 1
    total = len([f for f in os.listdir(ART) if f.endswith('.md')])
    print(f'Đã ghi {n} bài. Tổng: {total}')
