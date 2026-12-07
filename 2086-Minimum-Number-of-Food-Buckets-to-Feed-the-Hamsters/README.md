# 2086. Minimum Number of Food Buckets to Feed the Hamsters

[![LeetCode](https://img.shields.io/badge/LeetCode-2086-FFA116?logo=leetcode&logoColor=white)](https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/description/)
![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-ffc01e)

You are given a 0-indexed string `hamsters` where `H` indicates a hamster and `.` indicates an empty index. Add food buckets to empty indices so that every hamster has at least one bucket immediately to its left or right.

Return the minimum number of food buckets needed, or `-1` if it is impossible to feed all the hamsters.

## Example 1

```text
Input: hamsters = "H..H"
Output: 2
```

**Explanation:** Place food buckets at indices `1` and `2`.

## Example 2

```text
Input: hamsters = ".H.H."
Output: 1
```

**Explanation:** Place one food bucket at index `2`.

## Example 3

```text
Input: hamsters = ".HHH."
Output: -1
```

**Explanation:** The hamster in the middle is adjacent to hamsters on both sides and cannot be fed.

## Constraints

- `1 <= hamsters.length <= 10^5`
- `hamsters[i]` is either `'H'` or `'.'`.
