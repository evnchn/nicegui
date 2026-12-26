import glob
import os
import sys

GRACE = 2.0
folder = sys.argv[1]
total = late_examples = 0
for path in sorted(glob.glob(f'{folder}/*.checked')):
    name = os.path.basename(path)[:-8]
    checked = float(open(path).read())
    start = float(open(f'{folder}/{name}.start').read())
    first: dict = {}
    for row in open(f'{folder}/{name}.lines'):
        t, where, func = row.rstrip('\n').split(' ', 2)
        first[where, func] = min(float(t), first.get((where, func), 9e99))
    late = sorted((t - checked, w, f) for (w, f), t in first.items() if checked + GRACE < t < start + 14.8)
    total += 1
    late_examples += bool(late)
    print(f'{name}: checked {checked - start:.1f}s after start, {len(first)} lines ran, {len(late)} new after {GRACE:.0f}s')
    for t, w, f in late[:12]:
        print(f'    +{t:.1f}s {w} {f}')
print(f'TOTAL {total} examples, {late_examples} with new lines after {GRACE:.0f}s')
