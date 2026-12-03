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

    if not t:
        print(" ".join(map(str, range(len(s) + 1))))
        return

    pi = prefix_function(t)
    result = []
    j = 0

    for i, ch in enumerate(s):
        while j > 0 and ch != t[j]:
            j = pi[j - 1]

        if ch == t[j]:
            j += 1

        if j == len(t):
            result.append(i - len(t) + 1)
            j = pi[j - 1]

    sys.stdout.write(" ".join(map(str, result)))


if __name__ == "__main__":
    main()
