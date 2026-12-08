# 239. Sliding Window Maximum

- **Difficulty:** Hard
- **Topic:** Sliding Window (NeetCode 150)
- **LeetCode:** [Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/)
- **Solution:** [solution.py](./solution.py)

## Approach

Maintain a monotonic decreasing deque `q` of indices as the sliding window `[l, r]` moves across `nums`. Before appending `r`, pop smaller elements from the back so `q[0]` always holds the index of the current window maximum. Evict `q[0]` from the front if it falls left of `l`, and once the window reaches size `k`, record `nums[q[0]]` and advance `l`.

## Complexity

- **Time:** `O(n)` — each index is pushed and popped from the deque at most once.
- **Space:** `O(k)` for the deque (excluding the output array).
