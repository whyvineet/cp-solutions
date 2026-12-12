# https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        high = 10 ** 5
        nums.sort()

        case1 = abs(nums[0] * nums[-1])
        case2 = abs(nums[0] * nums[1])
        case3 = abs(nums[-1] * nums[-2])

        return max(case1, case2, case3) * high