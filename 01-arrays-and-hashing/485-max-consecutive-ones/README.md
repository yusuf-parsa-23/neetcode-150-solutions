# 485. Max Consecutive Ones

- **Difficulty:** Easy
- **Topic:** Arrays & Hashing (Extra)
- **LeetCode:** [Max Consecutive Ones](https://leetcode.com/problems/max-consecutive-ones/)
- **Solution:** [solution.py](./solution.py)

## Approach

Scan `nums` while maintaining a running streak `count` of consecutive `1`s and the best streak `maximum`. Increment `count` and update `maximum` on each `1`, and reset `count` to `0` whenever a `0` is encountered.

## Complexity

- **Time:** `O(n)`
- **Space:** `O(1)`
