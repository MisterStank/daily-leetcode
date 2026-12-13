# 1844. Replace All Digits with Characters

[![LeetCode](https://img.shields.io/badge/LeetCode-1844-FFA116?logo=leetcode&logoColor=white)](https://leetcode.com/problems/replace-all-digits-with-characters/)
![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-00b8a3)

Given a 0-indexed string containing lowercase English letters at even indices and digits at odd indices, replace each digit with the character obtained by shifting the preceding letter forward by that digit.

## Example 1

```text
Input: s = "a1c1e1"
Output: "abcdef"
```

**Explanation:** The digits are replaced with `b`, `d`, and `f`.

## Example 2

```text
Input: s = "a1b2c3d4e"
Output: "abbdcfdhe"
```

**Explanation:** The digits are replaced by shifting `a` by 1, `b` by 2, `c` by 3, and `d` by 4.

## Constraints

- `1 <= s.length <= 100`
- `s` consists only of lowercase English letters and digits.
- `shift(s[i - 1], s[i]) <= 'z'` for all odd indices `i`.
