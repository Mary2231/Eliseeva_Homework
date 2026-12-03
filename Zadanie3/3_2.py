import sys


def main():
    data = sys.stdin.read().split()
    if not data:
        return

    n = int(data[0])
    a = list(map(int, data[1:1 + n]))

    ans = [-1] * n
    stack = []  # индексы, значения по ним строго возрастают снизу вверх

    for i in range(n - 1, -1, -1):
        # выкидываем всё, что >= a[i] — они не могут быть ближайшим строго меньшим
        while stack and a[stack[-1]] >= a[i]:
            stack.pop()

        ans[i] = stack[-1] if stack else -1
        stack.append(i)

    sys.stdout.write(" ".join(map(str, ans)))


if __name__ == "__main__":
    main()
