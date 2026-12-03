import sys
import heapq


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return

    it = iter(data)
    n = next(it)
    m = next(it)
    k = next(it)
    c = next(it)

    cities = [next(it) for _ in range(k)]

    adj = [[] for _ in range(n + 1)]

    for _ in range(m):
        u = next(it)
        v = next(it)
        w = next(it)
        adj[u].append((v, w))
        adj[v].append((u, w))

    INF = 10**18
    dist = [INF] * (n + 1)
    dist[c] = 0

    pq = [(0, c)]

    while pq:
        d, u = heapq.heappop(pq)
        if d != dist[u]:
            continue

        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))

    result = [(dist[city], city) for city in cities]

    # Сортируем по времени прибытия.
    # При равенстве времени — по номеру города для определённости.
    result.sort(key=lambda x: (x[0], x[1]))

    out = "\n".join(f"{city} {time}" for time, city in result)
    sys.stdout.write(out)


if __name__ == "__main__":
    main()
