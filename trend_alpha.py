"""Trend Alpha: auditable, local-first product trend experiment (standard library only)."""
import argparse
import csv
import hashlib
import json
import math
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

VERSION = '0.1.0'
FIELDS = ['product_id','product_name','snapshot_date','china_metric','china_prior_7d','china_recent_7d','china_evidence','local_panel','local_sellers','local_evidence']
OUTCOME_FIELDS = ['product_id','snapshot_date','local_panel','local_sellers','local_evidence']


def digest(data):
    return hashlib.sha256(data).hexdigest()


def canonical(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode('utf-8')


def read_rows(path, fields):
    with Path(path).open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != fields:
            raise ValueError(f'Expected exact CSV headers: {fields}')
        rows = list(reader)
    ids = set()
    for r in rows:
        if any(v is None or not v.strip() for v in r.values()):
            raise ValueError('Missing field; unknown observations must not be represented by zero.')
        if r['product_id'] in ids:
            raise ValueError('Duplicate product ID: ' + r['product_id'])
        ids.add(r['product_id'])
        date.fromisoformat(r['snapshot_date'])
        for field in ('china_prior_7d','china_recent_7d','local_sellers'):
            if field in r:
                r[field] = int(r[field])
                if r[field] < 0:
                    raise ValueError(f'Negative {field}')
    return rows


def score(r):
    # Exploratory heuristic, not a fitted model or probability.
    growth = (r['china_recent_7d'] - r['china_prior_7d']) / (r['china_prior_7d'] + 10)
    return max(0, growth) / (1 + r['local_sellers'])


def freeze(source, output, demo=False):
    rows = read_rows(source, FIELDS)
    n, k = (6, 2) if demo else (100, 20)
    if len(rows) != n:
        raise ValueError(f'Expected exactly {n} unique candidate products.')
    for f in ('snapshot_date','china_metric','local_panel'):
        if len({r[f] for r in rows}) != 1:
            raise ValueError(f'All candidates must use the same {f}.')
    day = date.fromisoformat(rows[0]['snapshot_date'])
    today = datetime.now(timezone.utc).date()
    if not demo and day != today:
        raise ValueError('Live freeze requires a same-day UTC snapshot; no backdating.')
    ranked = sorted(rows, key=lambda r: (-score(r), r['product_id']))
    if score(ranked[k-1]) <= 0:
        raise ValueError('Not enough positive China-growth candidates; report feasibility failure.')
    baseline = sorted(rows, key=lambda r: (-r['local_sellers'], r['product_id']))
    body = {'version': VERSION, 'demo': demo, 'created_utc': datetime.now(timezone.utc).isoformat(),
            'snapshot_date': day.isoformat(), 'due_date': (day + timedelta(days=30)).isoformat(),
            'source_sha256': digest(Path(source).read_bytes()),
            'trend_ids': [r['product_id'] for r in ranked[:k]],
            'baseline_ids': [r['product_id'] for r in baseline[:k]],
            'rows': sorted(rows, key=lambda r: r['product_id'])}
    envelope = {'sha256': digest(canonical(body)), 'body': body}
    with Path(output).open('x', encoding='utf-8') as f:
        json.dump(envelope, f, indent=2, ensure_ascii=False)
    return envelope


def evaluate(frozen, outcomes):
    envelope = json.loads(Path(frozen).read_text(encoding='utf-8'))
    b = envelope['body']
    if digest(canonical(b)) != envelope['sha256']:
        raise ValueError('Registry hash mismatch.')
    if not b['demo'] and datetime.now(timezone.utc).date() < date.fromisoformat(b['due_date']):
        raise ValueError('Outcome window is not complete.')
    obs = read_rows(outcomes, OUTCOME_FIELDS)
    rows = {r['product_id']:r for r in b['rows']}
    panel = b['rows'][0]['local_panel']
    if any(r['snapshot_date'] != b['due_date'] or r['local_panel'] != panel or r['product_id'] not in rows for r in obs):
        raise ValueError('Outcome rows must match the frozen panel, product IDs and due date.')
    counts = {r['product_id']:r['local_sellers'] for r in obs}
    def summarize(ids):
        hits = sum(counts[i] - rows[i]['local_sellers'] >= 3 for i in ids if i in counts)
        missing = sum(i not in counts for i in ids)
        return {'hits':hits,'missing':missing,'n':len(ids), 'hit_rate_lower':hits/len(ids), 'hit_rate_upper':(hits+missing)/len(ids)}
    a, c = summarize(b['trend_ids']), summarize(b['baseline_ids'])
    complete = a['missing'] == c['missing'] == 0
    delta = a['hit_rate_lower']-c['hit_rate_lower'] if complete else None
    return {'demo':b['demo'], 'trend':a, 'baseline':c, 'overlap':len(set(b['trend_ids']) & set(b['baseline_ids'])),
            'difference':delta,'pilot_gate_met': complete and a['hits']-c['hits'] >= math.ceil(.15*a['n']) and a['hit_rate_lower'] >= .30,
            'note':'Seller adoption proxy only; exploratory, not proof of consumer demand or profitability.'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='command',required=True)
    f = sub.add_parser('freeze'); f.add_argument('source'); f.add_argument('output'); f.add_argument('--demo',action='store_true')
    e = sub.add_parser('evaluate'); e.add_argument('registry'); e.add_argument('outcomes')
    args = p.parse_args()
    try:
        result = freeze(args.source,args.output,args.demo) if args.command=='freeze' else evaluate(args.registry,args.outcomes)
        if args.command=='freeze':
            result = {k:result['body'][k] for k in ('demo','due_date','trend_ids','baseline_ids')} | {'sha256':result['sha256']}
        print(json.dumps(result,indent=2))
    except (ValueError, OSError, KeyError) as exc:
        p.exit(2, f'Error: {exc}\n')

if __name__ == '__main__':
    main()
