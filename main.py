import os

indir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
outdir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
f, = os.listdir(indir)
a = list(map(int, open(os.path.join(indir, f), 'rb').read().split()))
n, m = a[0], a[1]
need = n - 1
us, vs, ws = a[2::3], a[3::3], a[4::3]
# Sort edge indices by weight (C-speed key); too few edges, or one vertex,
# settles the answer without sorting at all.
order = sorted(range(m), key=ws.__getitem__) if m >= need > 0 else []
parent = list(range(n))
size = [1] * n
total = 0
taken = 0
for i in order:
    u = us[i]
    v = vs[i]
    while parent[u] != u:
        parent[u] = parent[parent[u]]
        u = parent[u]
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    if u != v:
        if size[u] < size[v]:
            u, v = v, u
        parent[v] = u
        size[u] += size[v]
        total += ws[i]
        taken += 1
        if taken == need:
            break
open(os.path.join(outdir, f[:-2] + 'out'), 'w').write(str(total if taken == need else -1) + '\n')
