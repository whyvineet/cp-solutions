# https://leetcode.com/problems/first-matching-character-from-both-ends/description/

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        
        n = len(s)

        for i in range(n):
            if i > n-i-1:
                break

            if s[i] == s[n-i-1]:
                return i

        return -1