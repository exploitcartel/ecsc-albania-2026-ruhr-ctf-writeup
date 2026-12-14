"""Check the fast solution against a slow reference (iterative data-flow dominator sets) on random graphs, then time the maximum size."""
import random, sys, time
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from dominator import solve
def slow(n, edges, root):
    succ = [[] for _ in range(n + 1)]
    for u, v in edges: succ[u].append(v)
    seen = {root}; st = [root]
    while st:
        u = st.pop()
        for v in succ[u]:
            if v not in seen: seen.add(v); st.append(v)
    total = 0
    for d in seen:                                   # d dominates x if x becomes unreachable after removing d
        if d == root: total += len(seen); continue
        s2 = {root}; st = [root]
        while st:
            u = st.pop()
            for v in succ[u]:
                if v != d and v not in s2: s2.add(v); st.append(v)
        total += len(seen) - len(s2)                  # d itself and everything it dominates
    return total
random.seed(7); bad = 0
for t in range(300):
    n = random.randint(2, 14); m = random.randint(1, 40)
    e = [(random.randint(1, n), random.randint(1, n)) for _ in range(m)]
    if solve(n, e, 1)[0] != slow(n, e, 1): bad += 1
print(f'random graphs checked: 300, mismatches: {bad}')
n = 50000; e = [(random.randint(1, i - 1) if i > 1 else 1, i) for i in range(2, n + 1)]
e += [(random.randint(1, n), random.randint(1, n)) for _ in range(100000)]
t = time.time(); r = solve(n, e, 1)[0]; print(f'V=50000 E={len(e)} sum of subtree sizes={r} in {time.time() - t:.2f} s')
