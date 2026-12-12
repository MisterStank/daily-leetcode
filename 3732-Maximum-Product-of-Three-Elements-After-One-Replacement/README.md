# 3732. Maximum Product of Three Elements After One Replacement

[![LeetCode](https://img.shields.io/badge/LeetCode-3732-FFA116?logo=leetcode&logoColor=white)](https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/description/)
![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-ffc01e)

You are given an integer array `nums`. Replace exactly one element with any integer from `-10^5` through `10^5`, inclusive, then return the maximum possible product of three elements at distinct indices.

## Example 1

```text
Input: nums = [-5,7,0]
Output: 3500000
```

**Explanation:** Replacing `0` with `-10^5` gives `[-5,7,-10^5]`, whose product is `3500000`.

## Example 2

```text
Input: nums = [-4,-2,-1,-3]
Output: 1200000
```

**Explanation:** Replacing an appropriate negative element with `10^5` gives a product of `(-4) * 10^5 * (-3) = 1200000`.

## Example 3

```text
Input: nums = [0,10,0]
Output: 0
```

**Explanation:** No replacement can remove all zeros, so every product of three elements is `0`.

## Constraints

- `3 <= nums.length <= 10^5`
- `-10^5 <= nums[i] <= 10^5`
