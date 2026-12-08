# 1768. Merge Strings Alternately

- **Difficulty:** Easy
- **Topic:** Two Pointers (Extra)
- **LeetCode:** [Merge Strings Alternately](https://leetcode.com/problems/merge-strings-alternately/)
- **Solution:** [solution.py](./solution.py)

## Approach

Copy characters of `word1` and `word2` into `list1` and `list2`, then iterate up to `max(len(word1), len(word2))`, appending `list1[i]` and `list2[i]` whenever each index is in bounds.

## Complexity

- **Time:** `O(m + n)` (up to `O((m + n)^2)` worst-case due to repeated string concatenation), where `m = len(word1)` and `n = len(word2)`.
- **Space:** `O(m + n)` for the character lists and merged result string.
