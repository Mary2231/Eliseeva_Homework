import sys


def main():
    data = list(map(int, sys.stdin.read().split()))
    nums = []
    for x in data:
        if x == 0:
            break
        nums.append(x)

    if not nums:
        return

    # Итеративная постройка BST: массивы значений и индексов детей.
    vals = [nums[0]]
    left = [-1]
    right = [-1]

    for x in nums[1:]:
        idx = 0
        while True:
            if x < vals[idx]:
                if left[idx] == -1:
                    vals.append(x)
                    left.append(-1)
                    right.append(-1)
                    left[idx] = len(vals) - 1
                    break
                idx = left[idx]
            elif x > vals[idx]:
                if right[idx] == -1:
                    vals.append(x)
                    left.append(-1)
                    right.append(-1)
                    right[idx] = len(vals) - 1
                    break
                idx = right[idx]
            else:
                # дубликат — просто пропускаем
                break

    # Симметричный обход (iterative) — сразу в порядке возрастания.
    result = []
    stack = []
    cur = 0
    while stack or cur != -1:
        while cur != -1:
            stack.append(cur)
            cur = left[cur]
        cur = stack.pop()
        l, r = left[cur], right[cur]
        if (l == -1) != (r == -1):   # ровно один ребёнок
            result.append(vals[cur])
        cur = right[cur]

    sys.stdout.write("\n".join(map(str, result)))


if __name__ == "__main__":
    main()
