"""Build a compact review queue without changing or deleting raw evidence."""
import json
import re
from datetime import date, timedelta


def build(base, day, rows, sofc=False):
    end = date.fromisoformat(day)
    start = (end - timedelta(days=14)).isoformat()
    yesterday = (end - timedelta(days=1)).isoformat()
    out = dict(day=day, sources=len(rows), parsed=0, total=0, skipped=0,
               missing=[], gaps=[], issues=[], review=[])
    seen = {}
    for row in rows:
        name = row['name']
        if re.search('潍柴|weichai', name, re.I):
            continue
        key = str(row['id']).zfill(2) if sofc else name
        path = ('spiders/' if sofc else '') + key + '.json'
        try:
            data = json.loads((base / path).read_text(encoding='utf-8'))
            items = data['items']
            if row.get('error') or not isinstance(items, list):
                raise ValueError()
        except (OSError, ValueError, KeyError, TypeError):
            out['missing'].append(name)
            continue
        if row.get('parsed'):
            out['parsed'] += 1
        else:
            out['gaps'].append(name)
        if row.get('issues') or data.get('issues'):
            out['issues'].append(name)
        for i, x in enumerate(items):
            out['total'] += 1
            event = x.get('event')
            dates = [str(v)[:10] for v in (x.get('published'), x.get('date')) if v]
            recent = any(start <= d <= day for d in dates)
            current = any(yesterday <= d <= day for d in dates)
            title = x.get('detail_title') or x.get('heading') or x.get('title') or ''
            hit = x.get('topic') or re.search(
                r'SOFC|SOEC|solid.oxide|固体氧化物|全固态|全固体|전고체|all.solid|Solstice|QSE-5|MOBIUS|电驱桥|电动驱动桥|e.axle|eaxle|eAchse|電動アクスル', title, re.I)
            if event in ('known', 'baseline', 'reference_baseline') and not (
                    current or (recent and hit) or (not dates and hit and x.get('check') != 'parsed')):
                out['skipped'] += 1
                continue
            rank = 0 if current else 1 if event in ('changed','body_changed','retitled','candidate','new_candidate') else 2 if hit or recent else 3
            signature = (name, x.get('url') or (path, i), event, tuple(dates))
            if signature in seen:
                out['skipped'] += 1
                continue
            seen[signature] = True
            out['review'].append([rank, key, i, event, dates, x.get('check'), title[:80]])
    out['review'].sort(key=lambda x: x[0])
    (base / 'brief.json').write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')


def publish(*args):
    try:
        build(*args)
    except Exception as exc:
        print('Review index unavailable:', type(exc).__name__)
