# 1. Two Sum

- **Difficulty:** Easy
- **Topic:** Arrays & Hashing (NeetCode 150)
- **LeetCode:** [Two Sum](https://leetcode.com/problems/two-sum/)
- **Solution:** [solution.py](./solution.py)

## Approach

Traverse `nums` once while storing visited values and their indices in a hash map `seen`. For each element `num`, compute `complement = target - num` and return `[seen[complement], i]` immediately if `complement` is already in `seen`.

## Complexity

- **Time:** `O(n)`
- **Space:** `O(n)` for the hash map `seen`.
