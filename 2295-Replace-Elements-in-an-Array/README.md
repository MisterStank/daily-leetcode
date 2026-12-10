# 2295. Replace Elements in an Array

[![LeetCode](https://img.shields.io/badge/LeetCode-2295-FFA116?logo=leetcode&logoColor=white)](https://leetcode.com/problems/replace-elements-in-an-array/description/)
![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-ffc01e)

You are given a 0-indexed array `nums` consisting of distinct integers. For each operation `[old, new]`, replace the element whose value is `old` in `nums` with `new`. The operations are performed sequentially. It is guaranteed that `old` exists in `nums` at the time of its operation.

Return the final array.

## Example 1

```text
Input: nums = [1,2,4,6], operations = [[1,3],[4,7],[3,6]]
Output: [6,2,7,6]
```

**Explanation:** Replace `1` with `3`, then `4` with `7`, then `3` with `6`. The final array is `[6,2,7,6]`.

## Constraints

- `1 <= nums.length <= 10^5`
- `1 <= nums[i] <= 10^9`
- All the integers in `nums` are distinct.
- `1 <= operations.length <= 10^5`
- `operations[i].length == 2`
- `1 <= operations[i][0], operations[i][1] <= 10^9`
- `operations[i][0] != operations[i][1]`
