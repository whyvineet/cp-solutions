# https://leetcode.com/problems/check-if-number-is-a-sum-of-powers-of-three/description/

class Solution:
    def checkPowersOfThree(self, n: int) -> bool:
        
        i = 0
        while 3 ** i <= n:
            i += 1

        while i >= 0:
            if 3 ** i <= n:
                n -= (3 ** i)
            i -= 1
        
        return n == 0