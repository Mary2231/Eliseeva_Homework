import sys


def main():
    data = list(map(int, sys.stdin.read().split()))
    nums = []
    for x in data:
        if x == 0:
            break
        nums.append(x)

    if not nums:
        print("YES")
        return

    # Постройка BST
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
                break

    n = len(vals)
    height = [0] * n        # высота поддерева (0 для пустого)
    balanced = [True] * n   # сбалансировано ли поддерево

    # Итеративный post-order: в стеке пары (узел, обработан_ли_дети)
    stack = [(0, False)]
    while stack:
        node, visited = stack.pop()
        if visited:
            l, r = left[node], right[node]
            hl = height[l] if l != -1 else 0
            hr = height[r] if r != -1 else 0
            height[node] = 1 + max(hl, hr)
            balanced[node] = (
                abs(hl - hr) <= 1
                and (balanced[l] if l != -1 else True)
                and (balanced[r] if r != -1 else True)
            )
        else:
            stack.append((node, True))
            if left[node] != -1:
                stack.append((left[node], False))
            if right[node] != -1:
                stack.append((right[node], False))

    print("YES" if balanced[0] else "NO")


if __name__ == "__main__":
    main()
