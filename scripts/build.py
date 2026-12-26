"""Builds country time-zone, neighbour and summary tables from GeoNames and IANA tzdata files in archive/.
python3 scripts/build.py
"""
import collections, csv

OBSOLETE = {'CS', 'AN'}  # Serbia and Montenegro, Netherlands Antilles: no longer ISO 3166-1 codes
# GeoNames' raw offset for Namibia is still UTC+01:00; the country has been on UTC+02:00 all year since 2017 (IANA, and
# GeoNames' own January and July offsets).
RAW_FIX = {'Africa/Windhoek': 2.0}

ci = [l.rstrip('\n').split('\t') for l in open('archive/countryInfo.txt', encoding='utf-8') if not l.startswith('#')]
countries = {r[0]: {'iso3': r[1], 'numeric': r[2], 'name': r[4], 'capital': r[5], 'area_km2': r[6], 'continent': r[8],
                    'neighbours': [x for x in r[17].split(',') if x and x not in OBSOLETE]}
             for r in ci if r[0] not in OBSOLETE}
CONT = {'AF': 'Africa', 'AS': 'Asia', 'EU': 'Europe', 'NA': 'North America', 'OC': 'Oceania', 'SA': 'South America', 'AN': 'Antarctica'}

comments = {}
for l in open('archive/zone.tab', encoding='utf-8'):
    if l.startswith('#'):
        continue
    p = l.rstrip('\n').split('\t')
    comments[(p[0], p[2])] = p[3] if len(p) > 3 else ''

def fmt(h):
    sign = '+' if h >= 0 else '-'
    m = round(abs(h) * 60)
    return f'UTC{sign}{m // 60:02d}:{m % 60:02d}'

zones = collections.defaultdict(list)
rows = []
for l in list(open('archive/timeZones.txt', encoding='utf-8'))[1:]:
    c, z, jan, jul, raw = l.rstrip('\n').split('\t')
    if c in OBSOLETE:
        continue
    jan, jul, raw = float(jan), float(jul), float(raw)
    raw = RAW_FIX.get(z, raw)
    zones[c].append(raw)
    rows.append({'country_code': c, 'country': countries[c]['name'], 'time_zone': z,
                 'standard_offset': fmt(raw), 'standard_offset_hours': raw,
                 'offset_january': fmt(jan), 'offset_july': fmt(jul),
                 'offset_changes_jan_jul': 'true' if jan != jul else 'false', 'iana_comment': comments.get((c, z), '')})
rows.sort(key=lambda r: (r['country_code'], r['standard_offset_hours'], r['time_zone']))

pairs = sorted({(a, b) for a, v in countries.items() for b in v['neighbours'] if b in countries})
summary = []
for c, v in sorted(countries.items()):
    offs = sorted(set(zones.get(c, [])))
    summary.append({'country_code': c, 'iso3': v['iso3'], 'numeric': v['numeric'], 'country': v['name'],
                    'continent': CONT[v['continent']], 'capital': v['capital'],
                    'land_neighbours': sum(1 for p in pairs if p[0] == c),
                    'time_zone_ids': len(zones.get(c, [])), 'standard_offsets': len(offs),
                    'westernmost_offset': fmt(offs[0]) if offs else '', 'easternmost_offset': fmt(offs[-1]) if offs else ''})

def write(path, rs):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rs[0]), lineterminator='\n'); w.writeheader(); w.writerows(rs)

write('data/country-time-zones.csv', rows)
write('data/country-neighbours.csv', [{'country_code': a, 'country': countries[a]['name'], 'neighbour_code': b,
                                       'neighbour': countries[b]['name']} for a, b in pairs])
write('data/countries.csv', summary)
asym = [(a, b) for a, b in pairs if (b, a) not in set(pairs)]
print(len(rows), len(pairs), len(summary), 'asymmetric:', asym)
