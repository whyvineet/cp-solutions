class Solution:
    def minLights(self, lights: list[int]) -> int:
        
        n = len(lights)
        ignite = [False] * n
        ignite[0] = True if lights[0] != 0 else False
        curr = lights[0]
        i = 1
        while i < n:
            if lights[i] != 0 and curr < lights[i] + 1:
                curr = lights[i] + 1
            if curr > 0:
                ignite[i] = True
                curr -= 1
            i += 1
        i = n-1
        while i >= 0:
            if lights[i] != 0 and curr < lights[i] + 1:
                curr = lights[i] + 1
            if curr > 0:
                ignite[i] = True
                curr -= 1
            i -= 1
        
        print(ignite)
        i = 0
        result = 0
        while i < n:
            cnt = 0
            while i < n and not ignite[i]:
                cnt += 1
                i += 1
            i += 1
            print(cnt)
            if cnt == 0:
                continue
            result += cnt // 3
            if cnt % 3 != 0:
                result += 1
        
        return result