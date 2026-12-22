t = int(input())
for _ in range(t):
    n = int(input())
    knights = list(map(int, input().split()))

    best = max(knights[0], knights[-1]) - 1
    for i in range(1, n-1):
        best = max(best, knights[i] - 2)

    print(best)