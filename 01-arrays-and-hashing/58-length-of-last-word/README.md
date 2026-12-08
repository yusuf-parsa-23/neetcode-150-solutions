# 58. Length of Last Word

- **Difficulty:** Easy
- **Topic:** Arrays & Hashing (Extra)
- **LeetCode:** [Length of Last Word](https://leetcode.com/problems/length-of-last-word/)
- **Solution:** [solution.py](./solution.py)

## Approach

Strip leading and trailing whitespace with `s.strip()`, split at most once from the right using `rsplit(maxsplit=1)` to isolate the final word, and return its length.

## Complexity

- **Time:** `O(n)`
- **Space:** `O(n)` for the stripped string and extracted word.
