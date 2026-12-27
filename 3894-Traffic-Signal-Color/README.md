# 3894. Traffic Signal Color

[![LeetCode](https://img.shields.io/badge/LeetCode-3894-FFA116?logo=leetcode&logoColor=white)](https://leetcode.com/problems/traffic-signal-color/description/)
![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-00b8a3)

Given the remaining time `timer` on a traffic signal, return `"Green"` when it is `0`, `"Orange"` when it is `30`, or `"Red"` when it is greater than `30` and at most `90`. Return `"Invalid"` for any other value.

## Example 1

```text
Input: timer = 60
Output: "Red"
```

**Explanation:** `60` is greater than `30` and at most `90`, so the signal is `"Red"`.

## Example 2

```text
Input: timer = 5
Output: "Invalid"
```

**Explanation:** `5` does not satisfy any of the signal conditions.

## Constraints

- `0 <= timer <= 1000`
