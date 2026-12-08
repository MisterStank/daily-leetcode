class Solution:
    def minMoves2(self, nums: list[int]) -> int:
        nums.sort()
        mid = len(nums) // 2
        median = nums[mid]
        move = 0
        for num in nums:
            move += abs(num-median)
        return move