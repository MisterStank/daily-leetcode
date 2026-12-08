class Solution:
    def clumsy(self, n: int) -> int:
        if n <= 3:
            return [0, 1, 2, 6][n]
        result = 0
        for i in range(n,3,-4):
            print(i)
            group = i * (i-1) // (i-2) 
            if i == n:
                result += group 
                result += (i-3)
            else:
                result -= group
                result += (i-3)
        result -= [0, 1, 2, 6][n % 4]
        return result