"""Pumpwerk-Engpass: dominator tree (Lengauer-Tarjan, fully iterative) and the sum of all subtree sizes.
Input: first line "V E root", then E lines "u v" (directed edges, vertices 1..V)."""
import sys

def solve(n, edges, root):
    succ = [[] for _ in range(n + 1)]; pred = [[] for _ in range(n + 1)]
    for u, v in edges: succ[u].append(v); pred[v].append(u)
    # 1) iterative DFS numbering
    dfn = [0] * (n + 1); vertex = [0]; parent = [0] * (n + 1); cnt = 0
    stack = [(root, 0)]; dfn[root] = 1; vertex.append(root); cnt = 1
    while stack:
        u, i = stack.pop()
        if i < len(succ[u]):
            stack.append((u, i + 1)); v = succ[u][i]
            if not dfn[v]:
                cnt += 1; dfn[v] = cnt; vertex.append(v); parent[v] = u; stack.append((v, 0))
    semi = list(range(n + 1)); anc = [0] * (n + 1); label = list(range(n + 1))
    idom = [0] * (n + 1); bucket = [[] for _ in range(n + 1)]
    for v in range(1, n + 1): semi[v] = dfn[v]
    def compress(v):                       # iterative path compression
        path = []
        while anc[anc[v]]: path.append(v); v = anc[v]
        for w in reversed(path):
            a = anc[w]
            if semi[label[a]] < semi[label[w]]: label[w] = label[a]
            anc[w] = anc[a]
    def evaluate(v):
        if not anc[v]: return v
        compress(v); return label[v]
    for i in range(cnt, 1, -1):
        w = vertex[i]
        for v in pred[w]:
            if dfn[v]:
                u = evaluate(v)
                if semi[u] < semi[w]: semi[w] = semi[u]
        bucket[vertex[semi[w]]].append(w)
        p = parent[w]; anc[w] = p
        for v in bucket[p]:
            u = evaluate(v); idom[v] = u if semi[u] < semi[v] else p
        bucket[p] = []
    for i in range(2, cnt + 1):
        w = vertex[i]
        if idom[w] != vertex[semi[w]]: idom[w] = idom[idom[w]]
    # subtree sizes in reverse DFS order (children always have a larger dfs number than their idom)
    size = [0] * (n + 1)
    for i in range(cnt, 0, -1):
        w = vertex[i]; size[w] += 1
        if w != root: size[idom[w]] += size[w]
    return sum(size[vertex[i]] for i in range(1, cnt + 1)), idom, size

if __name__ == '__main__':
    data = sys.stdin.read().split(); n, m, r = int(data[0]), int(data[1]), int(data[2])
    e = [(int(data[3 + 2 * i]), int(data[4 + 2 * i])) for i in range(m)]
    print(solve(n, e, r)[0])
