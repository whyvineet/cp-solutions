# https://leetcode.com/problems/replace-elements-in-an-array

class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        
        mpp = defaultdict(int)
        n = len(nums)
        for i in range(n):
            mpp[nums[i]] = i
        
        for prev, curr in operations:
            nums[mpp[prev]] = curr
            mpp[curr] = mpp[prev]

        return nums