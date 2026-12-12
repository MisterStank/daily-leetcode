class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        abs_nums = [abs(i) for i in nums]
        abs_nums.sort()
        return abs_nums[-1] * abs_nums[-2] * 100000