n = int(input())
nums = list(map(int, input().split()))

tail = [nums[0]]
for i in range(1, n):
    if nums[i] > tail[-1]:
        tail.append(nums[i])
    else:
        lo, hi = 0, len(tail)-1
        while lo <= hi:
            mid = lo + (hi - lo) // 2
            if tail[mid] >= nums[i]:
                hi = mid - 1
            else:
                lo = mid + 1
        tail[lo] = nums[i]

print(len(tail))