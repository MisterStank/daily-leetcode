# 2053. Kth Distinct String in an Array

[![LeetCode](https://img.shields.io/badge/LeetCode-2053-FFA116?logo=leetcode&logoColor=white)](https://leetcode.com/problems/kth-distinct-string-in-an-array/description/)
![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-00b8a3)

Given an array of strings and an integer `k`, return the `k`th string that appears exactly once, preserving the array's order. Return an empty string if fewer than `k` distinct strings exist.

## Example 1

```text
Input: arr = ["d","b","c","b","c","a"], k = 2
Output: "a"
```

**Explanation:** The strings that appear exactly once are `"d"` and `"a"`, in that order.

## Example 2

```text
Input: arr = ["aaa","aa","a"], k = 1
Output: "aaa"
```

**Explanation:** Each string appears exactly once, so the first distinct string is `"aaa"`.

## Example 3

```text
Input: arr = ["a","b","a"], k = 3
Output: ""
```

**Explanation:** Only `"b"` appears exactly once, so there is no third distinct string.

## Constraints

- `1 <= k <= arr.length <= 1000`
- `1 <= arr[i].length <= 5`
- `arr[i]` consists of lowercase English letters.
