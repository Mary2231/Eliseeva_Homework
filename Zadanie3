import sys


def main():
    s = sys.stdin.readline().strip()

    deleted = 0
    balance = 0

    for ch in s:
        if ch == '(':
            balance += 1
        elif ch == ')':
            if balance > 0:
                balance -= 1
            else:
                deleted += 1

    # все оставшиеся "открытые" скобки придётся удалить
    deleted += balance

    print(deleted)


if __name__ == "__main__":
    main()
