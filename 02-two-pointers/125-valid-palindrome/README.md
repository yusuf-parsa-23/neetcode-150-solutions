# 125. Valid Palindrome

- **Difficulty:** Easy
- **Topic:** Two Pointers (NeetCode 150)
- **LeetCode:** [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/)
- **Solution:** [solution.py](./solution.py)

## Approach

Lowercase the string and move two pointers (`left` and `right`) inward from both ends. Skip non-alphanumeric characters, return `False` on any mismatch, and return `True` if the pointers meet.

## Complexity

- **Time:** `O(n)`
- **Space:** `O(n)` for the lowercased string `a`.
