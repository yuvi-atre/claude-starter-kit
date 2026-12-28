import re, sys
base = sys.argv[1]
log = open(base + '.log').read()
rs = [(float(a), float(n)) for a, n in re.findall(r'RBULL avail=([\d.]+)pt\s*nat=([\d.]+)pt', log)]
tex = open(base + '.tex').read()
texts = re.findall(r'\\rbull\{(.+)\}', tex)
print("ratios:", len(rs), " bullets:", len(texts))
for (a, n), t in zip(rs, texts):
    r = n / a
    flag = "  <-- WRAPS" if r > 1.0005 else ""
    mark = ">" if r > 0.965 else " "
    print(f"{mark} {r:.3f}{flag}  {t[:100]}")
print("max:", round(max(n/a for a,n in rs), 3), " wrapped:", sum(1 for a,n in rs if n/a > 1.0005))
