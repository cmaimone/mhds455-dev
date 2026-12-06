"""Rebuild color_scale_lab.html from template.html, the PLACES CSV, and the county TopoJSON.

Run from this folder:  python3 build_lab.py
Inputs:
  ../PLACES_county_2025_subset.csv   (CDC PLACES 2025 county data, dataset i46a-9kgh; only the *_adjprev point estimates are used)
  counties-albers-10m.json           (npm package @severo_bo/us-atlas-2023, 2023 Census boundaries)
  template.html                      (the tool; data and geometry are injected at the two placeholders)
Output:
  ../color_scale_lab.html
To add a measure: add it to MEASURES below, to the MEASURES object in template.html, and to the CSV download.
"""
import csv, json, pathlib
here = pathlib.Path(__file__).parent
MEASURES = ['diabetes', 'obesity', 'csmoking', 'depression', 'access2', 'checkup', 'colon_screen', 'teethlost']
rows = list(csv.DictReader(open(here.parent / 'PLACES_county_2025_subset.csv', encoding='utf-8')))
out = {'fips': [], 'name': [], 'st': [], 'pop18': [], 'm': {m: {'v': []} for m in MEASURES}}
for r in rows:
    out['fips'].append(r['countyfips']); out['name'].append(r['countyname'])
    out['st'].append(r['stateabbr']); out['pop18'].append(int(r['totalpop18plus']))
    for m in MEASURES:
        d = out['m'][m]; v = r[m + '_adjprev']
        if v == '':
            d['v'].append(None); continue
        # stored as integers in tenths of a percentage point
        d['v'].append(round(float(v) * 10))
data = json.dumps(out, separators=(',', ':'))
topo = (here / 'counties-albers-10m.json').read_text(encoding='utf-8')
html = (here / 'template.html').read_text(encoding='utf-8')
html = html.replace('/*__TOPO__*/null', topo).replace('/*__DATA__*/null', data)
(here.parent / 'color_scale_lab.html').write_text(html, encoding='utf-8')
print('wrote', here.parent / 'color_scale_lab.html')
