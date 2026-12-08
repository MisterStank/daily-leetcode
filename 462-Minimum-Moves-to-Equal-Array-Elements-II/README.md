# 462. Minimum Moves to Equal Array Elements II

[![LeetCode](https://img.shields.io/badge/LeetCode-462-FFA116?logo=leetcode&logoColor=white)](https://leetcode.com/problems/minimum-moves-to-equal-array-elements-ii/)
![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-ffc01e)

Given an integer array `nums`, return the minimum number of moves required to make all array elements equal. In one move, you can increment or decrement an element by `1`.

## Example 1

```text
Input: nums = [1,2,3]
Output: 2
```

**Explanation:** Only two moves are needed:

`[1,2,3] => [2,2,3] => [2,2,2]`

## Example 2

```text
Input: nums = [1,10,2,9]
Output: 16
```

## Constraints

- `n == nums.length`
- `1 <= nums.length <= 10^5`
- `-10^9 <= nums[i] <= 10^9`
