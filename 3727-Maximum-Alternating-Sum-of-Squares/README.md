# 4078. Maximum Alternating Sum of Squares

[![LeetCode](https://img.shields.io/badge/LeetCode-4078-FFA116?logo=leetcode&logoColor=white)](https://leetcode.com/problems/maximum-alternating-sum-of-squares/description/)
![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-ffc01e)

Given an integer array `nums`, rearrange its elements in any order to maximize the score `nums[0]^2 - nums[1]^2 + nums[2]^2 - nums[3]^2 + ...`. Return the maximum possible score.

## Example 1

```text
Input: nums = [1,2,3]
Output: 12
```

**Explanation:** The rearrangement `[2,1,3]` gives `2^2 - 1^2 + 3^2 = 12`.

## Example 2

```text
Input: nums = [1,-1,2,-2,3,-3]
Output: 16
```

**Explanation:** The rearrangement `[-3,-1,-2,1,3,2]` gives `9 - 1 + 4 - 1 + 9 - 4 = 16`.

## Constraints

- `1 <= nums.length <= 10^5`
- `-4 * 10^4 <= nums[i] <= 4 * 10^4`
