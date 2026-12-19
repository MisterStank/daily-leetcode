class Solution:
    def minOperations(self, grid: list[list[int]], x: int) -> int:
        arr = [x for y in grid for x in y]
        arr.sort()
        mid = arr[len(arr)//2]
        count = 0
        for num in arr:
            if abs(num-mid) % x != 0:
                return -1
            else:
                count += abs(num-mid) // x
        return count