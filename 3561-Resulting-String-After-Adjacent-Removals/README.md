# 3561. Resulting String After Adjacent Removals

[![LeetCode](https://img.shields.io/badge/LeetCode-3561-FFA116?logo=leetcode&logoColor=white)](https://leetcode.com/problems/resulting-string-after-adjacent-removals/description/)
![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-ffc01e)

Given a string consisting of lowercase English letters, repeatedly remove the leftmost pair of adjacent characters that are consecutive in the alphabet, in either order. The alphabet is circular, so `a` and `z` are consecutive. Return the string left after no more removals are possible.

## Example 1

```text
Input: s = "abc"
Output: "c"
```

**Explanation:** Remove `"ab"` from the string, leaving `"c"`. No further operations are possible.

## Example 2

```text
Input: s = "adcb"
Output: ""
```

**Explanation:** Remove `"dc"` from `"adcb"`, leaving `"ab"`, then remove `"ab"` and return an empty string.

## Example 3

```text
Input: s = "zadb"
Output: "db"
```

**Explanation:** Remove `"za"` from the string, leaving `"db"`. No further operations are possible.

## Constraints

- `1 <= s.length <= 10^5`
- `s` consists only of lowercase English letters.
