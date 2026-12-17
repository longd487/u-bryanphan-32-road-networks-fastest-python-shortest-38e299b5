import os
from _heapq import heappush, heappop


def solve(data):
    a = list(map(int, data.split()))
    i = 1
    out = []
    for _ in range(a[0]):
        n = a[i]; m = a[i + 1]; s = a[i + 2]; i += 3
        adj = [[] for _ in range(n)]
        hubs = a[i:i + s]; i += s
        end = i + 3 * m
        while i < end:
            adj[a[i]].append((a[i + 1], a[i + 2]))
            i += 3
        INF = 1 << 62
        dist = [INF] * n
        heap = []
        for h in hubs:
            dist[h] = 0
            heap.append((0, h))
        # heap already valid: all keys 0
        push = heappush; pop = heappop
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        cnt = 0; total = 0
        for d in dist:
            if d != INF:
                cnt += 1; total += d
        out.append(f"{cnt} {total}")
    return "\n".join(out) + "\n"


def main():
    inp = os.listdir("/input")
    name = inp[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    res = solve(data)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "w") as f:
        f.write(res)


if __name__ == "__main__":
    main()
