# 238. Product of Array Except Self

- **Difficulty:** Medium
- **Topic:** Arrays & Hashing (NeetCode 150)
- **LeetCode:** [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/)
- **Solution:** [solution.py](./solution.py)

## Approach

Perform two passes over `nums` using `ans` directly: first pass left-to-right stores the running prefix product `left` in `ans[i]`, and second pass right-to-left multiplies `ans[i]` by the running suffix product `right` without using division.

## Complexity

- **Time:** `O(n)`
- **Space:** `O(1)` auxiliary space (excluding the output array `ans`).
