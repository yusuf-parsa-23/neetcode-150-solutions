# 704. Binary Search

- **Difficulty:** Easy
- **Topic:** Binary Search (NeetCode 150)
- **LeetCode:** [Binary Search](https://leetcode.com/problems/binary-search/)
- **Solution:** [solution.py](./solution.py)

## Approach

Use standard iterative binary search over `[start, end]`. Compare `nums[mid]` with `target`, narrow to the right half if `nums[mid] < target` or left half if `nums[mid] > target`, and return `-1` if the search space becomes empty.

## Complexity

- **Time:** `O(log n)`
- **Space:** `O(1)`
