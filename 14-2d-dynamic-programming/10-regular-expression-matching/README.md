# 10. Regular Expression Matching

- **Difficulty:** Hard
- **Topic:** 2-D Dynamic Programming (NeetCode 150)
- **LeetCode:** [Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/)
- **Solution:** [solution.py](./solution.py)

## Approach

Use space-optimized bottom-up dynamic programming where `dp[j]` tracks whether `s[i:]` matches `p[j:]` and `prev_diag` carries `dp[i + 1][j + 1]`. Pre-fill the empty-string row for trailing `x*` pairs, then iterate backward over `s` and `p`, handling `*` via zero occurrences (`dp[j + 2]`) or one-or-more occurrences (`first_match and dp[i + 1][j]`), and standard characters via `first_match and prev_diag`.

## Complexity

- **Time:** `O(m * n)` where `m = len(s)` and `n = len(p)`.
- **Space:** `O(n)` using a single 1-D DP row.
