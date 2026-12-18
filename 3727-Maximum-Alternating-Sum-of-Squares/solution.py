class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        sqr = [num*num for num in nums]
        sqr.sort()
        n = len(sqr)
        return sum(sqr[n//2:])-sum(sqr[:n//2])