# 217. Contains Duplicate

- **Difficulty:** Easy
- **Topic:** Arrays & Hashing (NeetCode 150)
- **LeetCode:** [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/)
- **Solution:** [solution.py](./solution.py)

## Approach

Maintain a hash set `ans` of previously seen elements while iterating through `nums`. Return `True` as soon as an element is already in `ans`; otherwise add it and return `False` after the loop.

## Complexity

- **Time:** `O(n)`
- **Space:** `O(n)` for the hash set `ans`.
