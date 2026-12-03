import sys


def prefix_function(p):
    n = len(p)
    pi = [0] * n
    for i in range(1, n):
        j = pi[i - 1]
        while j > 0 and p[i] != p[j]:
            j = pi[j - 1]
        if p[i] == p[j]:
            j += 1
        pi[i] = j
    return pi


def main():
    data = sys.stdin.read().splitlines()
    if len(data) < 2:
        return

    s = data[0].strip()
    t = data[1].strip()

    n = len(s)

    if len(t) != n:
        print(-1)
        return

    if n == 0:
        print(0 if s == t else -1)
        return

    pi = prefix_function(t)

    combined = s + s
    j = 0
    answer = None

    for i, ch in enumerate(combined):
        while j > 0 and ch != t[j]:
            j = pi[j - 1]

        if ch == t[j]:
            j += 1

        if j == n:
            start = i - n + 1

            if start < n:
                shift = (n - start) % n
                if answer is None or shift < answer:
                    answer = shift

            j = pi[j - 1]

    print(-1 if answer is None else answer)


if __name__ == "__main__":
    main()
