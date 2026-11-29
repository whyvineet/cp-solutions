n = int(input())
last = 0
while n >= 5:
    last += n // 5
    n = n // 5
print(last)