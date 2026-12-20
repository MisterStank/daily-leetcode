class Solution:
    def removeCoveredIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort()
        count = 0
        for i,(x,y) in enumerate(intervals):
            if i > 0 and intervals[i-1][0] <= x and y <= intervals[i-1][1]:
                intervals[i][0], intervals[i][1] = intervals[i-1][0], intervals[i-1][1]
                count += 1
            elif i > 0 and intervals[i-1][0] >= x and y >= intervals[i-1][1]:
                intervals[i-1][0], intervals[i-1][1] = intervals[i][0], intervals[i][1]
                count += 1
        return len(intervals) -  count