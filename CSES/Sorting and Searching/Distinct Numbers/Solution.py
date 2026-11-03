n = int(input())

nums = list(map(int, input().split()))
nums.sort()

prev = nums[0]
count = 1
for i in range(1, n):
    if nums[i] != prev:
        count += 1
    prev = nums[i]

print(count)