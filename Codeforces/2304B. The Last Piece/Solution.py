def solve(s):
    n = len(s)
    size = 1
    for i in range(n-1, -1, -1):
        if s[i] == 'S':
            size = (size * 2) + 1
        else:
            if size == 1:
                return -1
            size = size + 1
    return size


t = int(input())
for _ in range(t):
    s = input()
    print(solve(s))