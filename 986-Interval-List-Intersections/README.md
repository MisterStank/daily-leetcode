# 986. Interval List Intersections

[![LeetCode](https://img.shields.io/badge/LeetCode-986-FFA116?logo=leetcode&logoColor=white)](https://leetcode.com/problems/interval-list-intersections/)
![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-ffc01e)

Given two sorted lists of pairwise disjoint closed intervals, return the intervals representing their intersections. A closed interval `[a, b]` contains every real number `x` such that `a <= x <= b`.

## Example 1

```text
Input: firstList = [[0,2],[5,10],[13,23],[24,25]], secondList = [[1,5],[8,12],[15,24],[25,26]]
Output: [[1,2],[5,5],[8,10],[15,23],[24,24],[25,25]]
```

## Example 2

```text
Input: firstList = [[1,3],[5,9]], secondList = []
Output: []
```

## Constraints

- `0 <= firstList.length, secondList.length <= 1000`
- `firstList.length + secondList.length >= 1`
- `0 <= start_i < end_i <= 10^9`
- `end_i < start_(i + 1)`
- `0 <= start_j < end_j <= 10^9`
- `end_j < start_(j + 1)`
