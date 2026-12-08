# 42. Trapping Rain Water

- **Difficulty:** Hard
- **Topic:** Two Pointers (NeetCode 150)
- **LeetCode:** [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/)
- **Solution:** [solution.py](./solution.py)

## Approach

Place two pointers `l` and `r` at both ends of `height` while tracking running maxima `leftMax` and `rightMax`. Always advance the pointer on the side with the smaller max boundary, update that side's max, and add `maxBoundary - height[ptr]` to the trapped water total.

## Complexity

- **Time:** `O(n)`
- **Space:** `O(1)`
