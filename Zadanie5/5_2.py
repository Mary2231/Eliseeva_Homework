import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return

    n = data[0]
    m = data[1]

    INF = 10**15
    dist = [[INF] * (n + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        dist[i][i] = 0

    idx = 2
    for _ in range(m):
        u = data[idx]
        v = data[idx + 1]
        w = data[idx + 2]
        idx += 3

        if w < dist[u][v]:
            dist[u][v] = w
            dist[v][u] = w

    # Флойд–Уоршелл
    for k in range(1, n + 1):
        dk = dist[k]
        for i in range(1, n + 1):
            dik = dist[i][k]
            if dik == INF:
                continue
            di = dist[i]
            for j in range(1, n + 1):
                nd = dik + dk[j]
                if nd < di[j]:
                    di[j] = nd

    best_vertex = 1
    best_radius = INF

    for i in range(1, n + 1):
        mx = 0
        for j in range(1, n + 1):
            if dist[i][j] > mx:
                mx = dist[i][j]

        if mx < best_radius:
            best_radius = mx
            best_vertex = i

    print(best_vertex)


if __name__ == "__main__":
    main()
