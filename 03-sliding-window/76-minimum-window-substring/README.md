# 76. Minimum Window Substring

- **Difficulty:** Hard
- **Topic:** Sliding Window (NeetCode 150)
- **LeetCode:** [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/)
- **Solution:** [solution.py](./solution.py)

## Approach

Build a frequency map `countT` for characters in `t` and slide a window `[l, r]` across `s` while tracking `window` counts and how many distinct required characters are satisfied (`have == need`). Whenever the window is valid, update the shortest range `[l, r]` and shrink from the left until the window is no longer valid.

## Complexity

- **Time:** `O(|s| + |t|)` — each pointer visits each character in `s` at most once.
- **Space:** `O(|s| + |t|)` for the frequency hash maps (`O(1)` bounded by the ASCII alphabet size).
