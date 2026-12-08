# 1480. Running Sum of 1d Array

- **Difficulty:** Easy
- **Topic:** Arrays & Hashing (Extra)
- **LeetCode:** [Running Sum of 1d Array](https://leetcode.com/problems/running-sum-of-1d-array/)
- **Solution:** [solution.py](./solution.py)

## Approach

Allocate `res` of length `len(nums)` and maintain a running `prefix` initialized to `nums[0]`. Store `prefix` at index `i` and add `nums[i + 1]` at each step, then assign the final `prefix` to the last position.

## Complexity

- **Time:** `O(n)`
- **Space:** `O(n)` for the output array.
