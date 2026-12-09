"""Read-only source comparison; does not modify the existing report."""
import csv
import json
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path
from analyzer import read_sheet

def day(value):
    for fmt in ('%Y-%m-%d', '%d.%m.%Y'):
        try:
            return datetime.strptime(value.strip(), fmt).date()
        except ValueError:
            pass
    raise ValueError(value)

raw = read_sheet(Path('credentials.json'), Path('token.json'))
Path('raport/audyt-zrodlo.json').write_text(json.dumps(raw, ensure_ascii=False, indent=2), encoding='utf-8')
header = raw[0]
groups = defaultdict(list)
excluded = []
days = set()
targets = sorted({(r[header.index('Trasa')].strip().upper(), day(r[header.index('Data wylotu')])) for r in raw[1:]}, key=lambda item: (item[1], item[0]))
for number, values in enumerate(raw[1:], 2):
    row = dict(zip(header, values))
    route = row.get('Trasa', '').strip().upper()
    try:
        leg = (route, day(row.get('Data wylotu', '')))
        observed = day(row.get('Data odczytu', ''))
        days.add(observed)
        price = Decimal(''.join(row.get('Cena łącznie', '').split()).removesuffix('zł').replace(',', '.'))
        if row.get('Waluta', '').strip().upper() != 'PLN' or not price.is_finite() or price <= 0:
            raise ValueError('niepoprawna cena lub waluta')
        groups[observed, leg].append((price, number))
    except Exception as error:
        excluded.append((number, 'niepoprawne dane: ' + str(error), row))

expected = []
current = min(days)
while current <= max(days):
    prices = [min(groups[current, route])[0] if groups[current, route] else None for route in targets]
    expected.append([current, *prices, sum(prices) if all(p is not None for p in prices) else None])
    current += timedelta(days=1)
with open('raport/ceny-dzienne.csv', encoding='utf-8', newline='') as stream:
    reader = csv.reader(stream)
    next(reader)
    actual = [[day(r[0]), *[Decimal(p) if p else None for p in r[1:]]] for r in reader]
print('SOURCE_ROWS', len(raw)-1)
print('SOURCE_ROUTES', dict(Counter(r[header.index('Trasa')] for r in raw[1:] if len(r)>header.index('Trasa'))))
print('CSV_MATCH', actual == expected)
print('EXCLUDED', json.dumps(excluded, ensure_ascii=False))
print('DUPLICATES', [(str(d), route, offers, min(offers)) for (d, route), offers in groups.items() if len(offers)>1])
for col, label in enumerate([*targets, 'Suma wszystkich lotów'], 1):
    series = [(r[0], r[col]) for r in expected if r[col] is not None]
    low = min(p for _, p in series)
    print(label, 'FIRST', series[0], 'LAST', series[-1], 'MIN', low, 'MIN_DATES', [str(d) for d,p in series if p==low], 'MAX', max(p for _,p in series), 'CHANGE', series[-1][1]-series[0][1], 'GAPS', [str(r[0]) for r in expected if r[col] is None])
print('DAILY', expected)
