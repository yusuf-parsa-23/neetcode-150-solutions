# 242. Valid Anagram

- **Difficulty:** Easy
- **Topic:** Arrays & Hashing (NeetCode 150)
- **LeetCode:** [Valid Anagram](https://leetcode.com/problems/valid-anagram/)
- **Solution:** [solution.py](./solution.py)

## Approach

Return `False` immediately if `s` and `t` have different lengths. Otherwise, build character frequency dictionaries `s_map` and `t_map` for each string and return whether `s_map == t_map`.

## Complexity

- **Time:** `O(n)` where `n` is the length of `s` and `t`.
- **Space:** `O(k)` for the frequency maps, where `k` is the number of distinct characters (`O(1)` for fixed lowercase English letters).
