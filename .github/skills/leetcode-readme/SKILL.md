---
name: leetcode-readme
description: Add or update a LeetCode problem README and register the problem in the repository progress table. Use when a user provides a LeetCode problem URL or asks to add README documentation for a problem solution.
---

# LeetCode README

Use this skill when adding README documentation for a LeetCode solution in this repository.

## Workflow

1. Identify the problem from the supplied URL or details, then locate its solution folder. Inspect `solution.py` only if needed to disambiguate the folder.
2. Use details supplied by the user when sufficient; otherwise consult the problem page for accurate metadata, examples, and constraints. Summarize the statement rather than copying it.
3. Create or update `<solution-folder>/README.md` using the format below.
4. Add the problem to the root `README.md` progress table if it is not already listed, following the table's existing style and ordering. Link the problem title to `./<solution-folder>/README.md` using a relative Markdown link. Confirm the target README exists and that the displayed problem number and title match the selected solution folder.
5. Check that progress-table links resolve to existing README files, review the result for accuracy, and run `git diff --check`.

## README format

Use this as a guide; include examples and constraints when available:

````markdown
# <problem number>. <problem title>

[![LeetCode](https://img.shields.io/badge/LeetCode-<problem number>-FFA116?logo=leetcode&logoColor=white)](<LeetCode problem description URL>)
![Difficulty: <Easy|Medium|Hard>](<difficulty badge URL>)

<Short restatement of the problem statement.>

## Example 1

```text
Input: ...
Output: ...
```

**Explanation:** <Summarize the explanation if one is provided.>

## Constraints

- `<constraint>`
````

Number additional examples sequentially.

Preserve important follow-up requirements or definitions in the README when present.

## Metadata and badges

- Easy: `![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-00b8a3)`
- Medium: `![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-ffc01e)`
- Hard: `![Difficulty: Hard](https://img.shields.io/badge/Difficulty-Hard-ff6b6b)`

Do not copy copyrighted text unnecessarily. Keep any included examples and constraints accurate.
