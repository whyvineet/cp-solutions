def solve(n, k, s):
  last = len(s) - 1
  while last >= 0 and s[last] != 'l':
    last -= 1

  result = 0
  count = 0
  for j in range(1, n - 1):
    if s[j - 1] == 'o':
      count += 1

    w = 0
    if s[j] != 'w':
        w += 1
    
    l = 0
    if j >= last:
        l += 1

    rem = k - w - l

    if rem >= 0:
      total = min(j, count + rem)
      if total >= 1:
        result = max(result, total + 2)

  return result


t = int(input())
for _ in range(t):
  n, k = map(int, input().split())
  s = input()
  print(solve(n, k, s))