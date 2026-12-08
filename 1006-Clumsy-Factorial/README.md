# 1006. Clumsy Factorial

[![LeetCode](https://img.shields.io/badge/LeetCode-1006-FFA116?logo=leetcode&logoColor=white)](https://leetcode.com/problems/clumsy-factorial/)
![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-ffc01e)

Given an integer `n`, compute the clumsy factorial. Process the integers from `n` down to `1`, cycling through multiplication, division, addition, and subtraction in that order. Apply multiplication and division from left to right before addition and subtraction, and use floor division.

## Example 1

```text
Input: n = 4
Output: 7
```

**Explanation:** `7 = 4 * 3 / 2 + 1`

## Example 2

```text
Input: n = 10
Output: 12
```

**Explanation:** `12 = 10 * 9 / 8 + 7 - 6 * 5 / 4 + 3 - 2 * 1`

## Constraints

- `1 <= n <= 10^4`
