# Schedule: final 2026-12-16T01:00:00Z, blind rounds 3, paid places 10.
# Rank key: cpu_us trimmed mean, lower wins. One run per hidden test.
# Input /input/<id>.in, output /output/<id>.out, exact MST weight or -1.
import heapq
import os


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return -1
    n = nums[0]
    m = nums[1] if len(nums) > 1 else 0
    if n <= 1:
        return 0
    if m < n - 1:
        return -1
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    # Degree-0 fast path: a vertex touched by no edge disconnects the graph.
    if len(set(us) | set(vs)) < n:
        return -1
    parent = [-1] * n
    total = 0
    taken = 0
    need = n - 1

    # Small-weight graphs: counting sort by weight after a sample gate.
    sample = ws[::max(1, m // 256)]
    if max(sample) <= 8192 and max(ws) <= 8192:
        top = max(ws)
        buckets = [[] for _ in range(top + 1)]
        for u, v, w in zip(us, vs, ws):
            if u != v:
                buckets[w].append((u << 16) | v)
        for w, bucket in enumerate(buckets):
            for p in bucket:
                a = p >> 16
                b = p & 65535
                ra = a
                while parent[ra] >= 0:
                    ra = parent[ra]
                rb = b
                while parent[rb] >= 0:
                    rb = parent[rb]
                if ra != rb:
                    if parent[ra] > parent[rb]:
                        ra, rb = rb, ra
                    parent[ra] += parent[rb]
                    parent[rb] = ra
                    total += w
                    taken += 1
                    if taken == need:
                        return total
        return -1

    # Packed edges: one int per edge, sort orders by weight first.
    edges = [(w << 32) | (u << 16) | v for u, v, w in zip(us, vs, ws) if u != v]

    if m > 25 * n:
        # Filter-Kruskal: sample a threshold keeping roughly 8n edges,
        # run Kruskal on the light part, heap the rest only if needed.
        stride = max(1, m // 2048)
        probe = sorted(ws[::stride])
        keep = 8 * n
        idx = min(len(probe) - 1, max(0, keep * len(probe) // m))
        limit = (probe[idx] + 1) << 32
        light = [p for p in edges if p < limit]
        heavy = [p for p in edges if p >= limit]
        light.sort()
        stream = light
        rest = heavy
    else:
        edges.sort()
        stream = edges
        rest = None

    for p in stream:
        a = (p >> 16) & 65535
        b = p & 65535
        ra = a
        while parent[ra] >= 0:
            ra = parent[ra]
        rb = b
        while parent[rb] >= 0:
            rb = parent[rb]
        if ra != rb:
            if parent[ra] > parent[rb]:
                ra, rb = rb, ra
            parent[ra] += parent[rb]
            parent[rb] = ra
            total += p >> 32
            taken += 1
            if taken == need:
                return total
    if rest:
        heapq.heapify(rest)
        while rest:
            p = heapq.heappop(rest)
            a = (p >> 16) & 65535
            b = p & 65535
            ra = a
            while parent[ra] >= 0:
                ra = parent[ra]
            rb = b
            while parent[rb] >= 0:
                rb = parent[rb]
            if ra != rb:
                if parent[ra] > parent[rb]:
                    ra, rb = rb, ra
                parent[ra] += parent[rb]
                parent[rb] = ra
                total += p >> 32
                taken += 1
                if taken == need:
                    return total
    return -1


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    ans = solve(data)
    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + stem + ".out", "w") as f:
        f.write(str(ans) + "\n")


if __name__ == "__main__":
    main()
