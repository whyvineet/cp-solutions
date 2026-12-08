# https://leetcode.com/problems/minimum-number-of-moves-to-seat-everyone/

class Solution:
    def minMovesToSeat(self, seats: list[int], students: list[int]) -> int:
        
        n = len(seats)
        seats.sort()
        students.sort()

        result = 0
        for i in range(n):
            result += abs(seats[i] - students[i])
        
        return result