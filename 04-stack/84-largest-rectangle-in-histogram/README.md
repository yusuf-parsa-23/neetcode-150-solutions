# 84. Largest Rectangle in Histogram

- **Difficulty:** Hard
- **Topic:** Stack (NeetCode 150)
- **LeetCode:** [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/)
- **Solution:** [solution.py](./solution.py)

## Approach

Maintain a monotonic increasing stack of `(start_index, height)` pairs. Whenever a shorter bar `h` arrives, pop taller bars to finalize their maximum rectangle areas and carry the earliest popped index back as `start` for `h`. After the scan, compute remaining rectangle areas extending to the end of `heights`.

## Complexity

- **Time:** `O(n)` — each bar is pushed and popped at most once.
- **Space:** `O(n)` for the stack.
