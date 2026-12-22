# 3545. Minimum Deletions for At Most K Distinct Characters

[![LeetCode](https://img.shields.io/badge/LeetCode-3545-FFA116?logo=leetcode&logoColor=white)](https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/description/)
![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-00b8a3)

Given a lowercase string `s` and an integer `k`, delete the fewest characters so that the resulting string contains at most `k` distinct characters.

## Example 1

```text
Input: s = "abc", k = 2
Output: 1
```

**Explanation:** Delete all occurrences of any one character, such as `'c'`, to leave at most two distinct characters.

## Example 2

```text
Input: s = "aabb", k = 2
Output: 0
```

**Explanation:** The string already contains only two distinct characters, so no deletions are needed.

## Example 3

```text
Input: s = "yyyzz", k = 1
Output: 2
```

**Explanation:** Delete both occurrences of `'z'` to leave a string with one distinct character.

## Constraints

- `1 <= s.length <= 16`
- `1 <= k <= 16`
- `s` consists only of lowercase English letters.
