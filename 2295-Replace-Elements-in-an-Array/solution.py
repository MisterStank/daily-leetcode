class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {x: i for i, x in enumerate(nums)}
        for e in operations:
            idx = pos[e[0]]
            nums[idx] = e[1]
            pos[e[1]] = idx
        return nums