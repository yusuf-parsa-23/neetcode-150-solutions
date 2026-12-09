# 49. Group Anagrams

- **Difficulty:** Medium
- **Topic:** Arrays & Hashing (NeetCode 150)
- **LeetCode:** [Group Anagrams](https://leetcode.com/problems/group-anagrams/)
- **Solution:** [solution.py](./solution.py)

## Approach

Use a `defaultdict(list)` keyed by the sorted character string `"".join(sorted(word))` so all anagrams map to the same canonical key. Append each word to its group and return `list(groups.values())`.

## Complexity

- **Time:** `O(n * k log k)` where `n` is the number of strings and `k` is the maximum string length.
- **Space:** `O(n * k)` to store the grouped strings and keys.
