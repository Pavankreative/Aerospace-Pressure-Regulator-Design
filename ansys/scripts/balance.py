"""Read signed outward-normal Fluent flux exports, kg/s."""
import sys,csv,math
rows=list(csv.DictReader(open(sys.argv[1])))
if not rows:raise ValueError('empty history')
for row in rows:
    i,o=float(row['inlet']),float(row['outlet'])
    if not math.isfinite(i+o) or not i<0<o:raise ValueError('use outward signs')
    print(row['iteration'],abs(i+o)/abs(i))
