# 1791. Find Center of Star Graph

[![LeetCode](https://img.shields.io/badge/LeetCode-1791-FFA116?logo=leetcode&logoColor=white)](https://leetcode.com/problems/find-center-of-star-graph/description/?envType=daily-question&envId=2026-12-31)
![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-00b8a3)

Given the edges of a valid star graph with nodes labeled from `1` to `n`, return the node connected to every other node.

## Example 1

```text
Input: edges = [[1,2],[2,3],[4,2]]
Output: 2
```

Node `2` is connected to every other node, so it is the center.

## Example 2

```text
Input: edges = [[1,2],[5,1],[1,3],[1,4]]
Output: 1
```

## Constraints

- `3 <= n <= 10^5`
- `edges.length == n - 1`
- `edges[i].length == 2`
- `1 <= ui, vi <= n`
- `ui != vi`
- The edges represent a valid star graph.
