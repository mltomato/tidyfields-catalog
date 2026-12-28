"""Run python examples/specs.py lighting-records.csv on the published extract."""
import csv
import sys
from collections import defaultdict
from lighting import summarize

key = ['brand_name', 'model_number']
specs = ['base_type', 'brightness_lumens', 'energy_used_watts']
with open(sys.argv[1], encoding='utf-8-sig', newline='') as source:
    rows = list(csv.DictReader(source))
groups = defaultdict(list)
for row in rows:
    pair = tuple(row[k].strip() for k in key)
    if all(pair):
        groups[pair].append(row)
shared = [group for group in groups.values() if len(group) > 1]
print('Repeated pairs', len(shared))
different = set()
for field in specs:
    indices = {i for i, group in enumerate(shared)
               if len({r[field].strip() for r in group} - {''}) > 1}
    print(field, len(indices))
    different.update(indices)
print('Any difference', len(different))
print('Five fields: distinct, repeated groups, shared rows, incomplete rows',
      summarize(rows, key + specs))
