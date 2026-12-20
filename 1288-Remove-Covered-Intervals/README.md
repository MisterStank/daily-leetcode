# 1288. Remove Covered Intervals

[![LeetCode](https://img.shields.io/badge/LeetCode-1288-FFA116?logo=leetcode&logoColor=white)](https://leetcode.com/problems/remove-covered-intervals/)
![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-ffc01e)

Given intervals of the form `[l, r)`, remove every interval covered by another interval. An interval `[a, b)` is covered by `[c, d)` when `c <= a` and `b <= d`. Return the number of intervals left.

## Example 1

```text
Input: intervals = [[1,4],[3,6],[2,8]]
Output: 2
```

**Explanation:** `[3,6]` is covered by `[2,8]`, so it is removed.

## Example 2

```text
Input: intervals = [[1,4],[2,3]]
Output: 1
```

## Constraints

- `1 <= intervals.length <= 1000`
- `intervals[i].length == 2`
- `0 <= l_i < r_i <= 10^5`
- All intervals are unique.
