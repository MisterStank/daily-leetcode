# 2033. Minimum Operations to Make a Uni-Value Grid

[![LeetCode](https://img.shields.io/badge/LeetCode-2033-FFA116?logo=leetcode&logoColor=white)](https://leetcode.com/problems/minimum-operations-to-make-a-uni-value-grid/)
![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-ffc01e)

Given an integer grid and an integer `x`, one operation adds `x` to or subtracts `x` from any grid element. Return the fewest operations needed to make every element equal, or `-1` if that is impossible.

## Example 1

```text
Input: grid = [[2,4],[6,8]], x = 2
Output: 4
```

**Explanation:** Make every element `4`: add `x` once to `2`, subtract `x` once from `6`, and subtract `x` twice from `8`.

## Example 2

```text
Input: grid = [[1,5],[2,3]], x = 1
Output: 5
```

**Explanation:** Make every element equal to `3`.

## Example 3

```text
Input: grid = [[1,2],[3,4]], x = 2
Output: -1
```

**Explanation:** It is impossible to make every element equal.

## Constraints

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 10^5`
- `1 <= m * n <= 10^5`
- `1 <= x, grid[i][j] <= 10^4`
