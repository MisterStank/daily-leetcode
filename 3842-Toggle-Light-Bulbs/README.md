# 3842. Toggle Light Bulbs

[![LeetCode](https://img.shields.io/badge/LeetCode-3842-FFA116?logo=leetcode&logoColor=white)](https://leetcode.com/problems/toggle-light-bulbs/description/)
![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-00b8a3)

Initially, all 100 numbered bulbs are off. For each number in `bulbs`, toggle that bulb's state. Return the numbers of bulbs that remain on, sorted in ascending order.

## Example 1

```text
Input: bulbs = [10,30,20,10]
Output: [20,30]
```

**Explanation:** Bulb 10 is toggled twice and ends off; bulbs 20 and 30 are toggled once and remain on.

## Example 2

```text
Input: bulbs = [100,100]
Output: []
```

**Explanation:** Bulb 100 is toggled twice and ends off, so no bulbs remain on.

## Constraints

- `1 <= bulbs.length <= 100`
- `1 <= bulbs[i] <= 100`
