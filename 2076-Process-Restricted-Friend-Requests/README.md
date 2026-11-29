# 2076. Process Restricted Friend Requests

[![LeetCode](https://img.shields.io/badge/LeetCode-2076-FFA116?logo=leetcode&logoColor=white)](https://leetcode.com/problems/process-restricted-friend-requests/description/)
![Difficulty: Hard](https://img.shields.io/badge/Difficulty-Hard-ff6b6b)

You are given `n` people labeled from `0` to `n - 1`. Restrictions specify pairs that cannot become friends, directly or indirectly. You are also given friend requests in order.

A request is successful if the two people can become friends without violating any restriction. If successful, they become directly connected, and indirect friendships are formed through the network. Already direct friends can still receive a successful request.

Return whether each request is successful.

## Example 1

```text
Input: n = 3, restrictions = [[0,1]], requests = [[0,2],[2,1]]
Output: [true,false]
```

**Explanation:**

The first request joins persons `0` and `2`. The second request would make persons `0` and `1` indirectly friends through `2`, so it is rejected.

## Example 2

```text
Input: n = 3, restrictions = [[0,1]], requests = [[1,2],[0,2]]
Output: [true,false]
```

**Explanation:**

The first request joins persons `1` and `2`. The second request would make persons `0` and `1` indirectly friends through `2`, so it is rejected.

## Example 3

```text
Input: n = 5, restrictions = [[0,1],[1,2],[2,3]], requests = [[0,4],[1,2],[3,1],[3,4]]
Output: [true,false,true,false]
```

**Explanation:**

The requests join persons `0` and `4`, reject `1` and `2` due to their direct restriction, join `3` and `1`, and reject `3` and `4` because they would indirectly connect persons `0` and `1`.

## Constraints

- `2 <= n <= 1000`
- `0 <= restrictions.length <= 1000`
- `restrictions[i].length == 2`
- `0 <= x_i, y_i <= n - 1`
- `x_i != y_i`
- `1 <= requests.length <= 1000`
- `requests[j].length == 2`
- `0 <= u_j, v_j <= n - 1`
- `u_j != v_j`
