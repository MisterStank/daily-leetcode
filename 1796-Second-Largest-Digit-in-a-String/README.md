# 1796. Second Largest Digit in a String

[![LeetCode](https://img.shields.io/badge/LeetCode-1796-FFA116?logo=leetcode&logoColor=white)](https://leetcode.com/problems/second-largest-digit-in-a-string/)
![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-00b8a3)

Given a string containing lowercase English letters and digits, return the second-largest numerical digit in the string. If fewer than two distinct digits appear, return `-1`.

## Example 1

```text
Input: s = "dfa12321afd"
Output: 2
```

The distinct digits are `1`, `2`, and `3`; the second-largest is `2`.

## Example 2

```text
Input: s = "abc1111"
Output: -1
```

Only one distinct digit appears, so there is no second-largest digit.

## Constraints

- `1 <= s.length <= 500`
- `s` consists of only lowercase English letters and/or digits.
