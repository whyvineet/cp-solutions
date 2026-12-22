def solve(n, s):
    mn = n * (n + 1) // 2
    if s < mn:
        return []

    extra = s - mn
    select = extra // n
    rem = extra % n

    nums = [0] * n
    for i in range(1, n + 1):
        nums[i - 1] = select + i
        if i > n - rem:
            nums[i - 1] += 1
    
    return nums

t = int(input())
for _ in range(t):
    n, s = map(int, input().split())
    result = solve(n, s)
    if not result:
        print(-1)
    else:
        print(*result)