class Solution:
    def addMinimum(self, word: str) -> int:
        
        n = len(word)
        if n == 1:
            return 2
        
        count = 0
        for i in range(1, n):
            diff = ord(word[i]) - ord(word[i-1])
            
            if diff == -1 or diff == 2:
                count += 1
            if diff == 0:
                count += 2
        
        if word[0] == 'b':
            count += 1
        elif word[0] == 'c':
            count += 2
        
        if word[n-1] == 'a':
            count += 2
        elif word[n-1] == 'b':
            count += 1

        return count
