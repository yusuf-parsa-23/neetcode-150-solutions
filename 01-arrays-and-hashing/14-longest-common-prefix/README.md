# 14. Longest Common Prefix

- **Difficulty:** Easy
- **Topic:** Arrays & Hashing (Extra)
- **LeetCode:** [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/)
- **Solution:** [solution.py](./solution.py)

## Approach

Perform vertical scanning column by column using `strs[0]` as the reference. At each character index `i`, check every string in `strs`; return `ans` immediately if any string ends or differs at `i`, otherwise append `strs[0][i]` to `ans`.

## Complexity

- **Time:** `O(S)` where `S` is the sum of all characters in `strs`.
- **Space:** `O(m)` for the result string `ans`, where `m` is the length of the longest common prefix.
