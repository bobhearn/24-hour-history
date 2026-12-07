import importlib.util, json, datetime
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('d', ROOT / 'data' / 'marks.py'); d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
def age(dob, start):
    if len(dob) < 10 or len(start) < 10: return None
    b = datetime.date.fromisoformat(dob); s = datetime.date.fromisoformat(start)
    return s.year - b.year - ((s.month, s.day) < (b.month, b.day))
marks = []
for x in d.M:
    n, nat, dob = d.A[x['a']]
    marks.append(dict(a=x['a'], sex=x['sex'], cats=x['cats'], km=x['km'], mi=round(x['km'] / 1.609344, 3), start=x['start'],
                      place=x['place'], ev=x.get('event', ''), surf=x['surface'], st=x['status'], note=x['note'], age=age(dob, x['start'])))
ath = {k: dict(name=v[0], nat=v[1], dob=v[2], duv=d.DUV.get(k, '')) for k, v in d.A.items()}
data = json.dumps(dict(marks=marks, ath=ath, updated=datetime.date.today().strftime('%-d %b %Y')), ensure_ascii=False, separators=(',', ':'))
html = open(ROOT / 'src' / 'page.html').read().replace('/*DATA*/null', data)
(ROOT / 'site').mkdir(exist_ok=True); open(ROOT / 'site' / 'index.html', 'w').write(html)
print(len(marks), 'marks', len(html), 'bytes')
