# https://leetcode.com/problems/longest-subarray-of-1s-after-deleting-one-element/

class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        
        n = len(nums)
        
        l = 0
        z = 0

        result = 0
        for r in range(n):
            if nums[r] == 0:
                z += 1
            
            while z > 1:
                if nums[l] == 0:
                    z -= 1
                l += 1

            result = max(result, r - l)
        
        return result