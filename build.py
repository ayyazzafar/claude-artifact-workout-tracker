#!/usr/bin/env python3
"""Build a Workout Tracker artifact page from template.html and a plan file.

Usage: python3 build.py --plan plan.json --out out/index.html

The plan file holds everything personal (exercises, dumbbells, rules, goal, notes).
Copy plan.example.json to plan.json (git-ignored) and edit it. Bump VERSION when the
template changes, then rebuild and republish every tracker you own.
"""
import argparse, html, json, pathlib

here = pathlib.Path(__file__).parent
version = (here / 'VERSION').read_text().split()[0] if (here / 'VERSION').exists() else 'dev'
p = argparse.ArgumentParser()
p.add_argument('--plan', required=True, help='plan JSON file (see plan.example.json)')
p.add_argument('--out', required=True, help='where to write the built page')
a = p.parse_args()

plan = json.loads(pathlib.Path(a.plan).read_text())
for key in ('dumbbells', 'warmup', 'supersets'):
    if key not in plan:
        raise SystemExit(f'plan is missing "{key}"')
ids = [x['id'] for x in plan['warmup']] + [e['id'] for g in plan['supersets'] for e in g['exercises']]
if plan.get('finisher'):
    ids.append(plan['finisher']['id'])
dupes = {i for i in ids if ids.count(i) > 1}
if dupes:
    raise SystemExit(f'exercise ids must be unique: {sorted(dupes)}')

page = (here / 'template.html').read_text()
data = json.dumps(plan, ensure_ascii=False).replace('<', '\\u003c')
page = page.replace('/*PLAN*/null/*END*/', data, 1)
page = page.replace('{{PAGE_TITLE}}', html.escape(plan.get('pageTitle', 'Workout Tracker')), 1)
page = page.replace('{{VERSION}}', version, 1)
out = pathlib.Path(a.out)
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(page)
print(f'built {out} (v{version}, {len(ids)} exercises)')
