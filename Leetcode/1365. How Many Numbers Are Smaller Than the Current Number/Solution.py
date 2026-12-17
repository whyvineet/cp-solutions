# https://leetcode.com/problems/how-many-numbers-are-smaller-than-the-current-number

class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        
        n = len(nums)
        s = sorted(nums)

        result = []
        for i in range(n):
            for j in range(n):
                if s[j] >= nums[i]:
                    break
            result.append(j)

        return result