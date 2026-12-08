# 4. Median of Two Sorted Arrays

- **Difficulty:** Hard
- **Topic:** Binary Search (NeetCode 150)
- **LeetCode:** [Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/)
- **Solution:** [solution.py](./solution.py)

## Approach

Binary search the partition index `i` on the smaller array `A` and derive the complementary partition `j = half - i - 2` in `B`. When `Aleft <= Bright` and `Bleft <= Aright`, the combined left half holds the smallest `half` elements, yielding the median directly from `min(Aright, Bright)` (odd total) or `(max(Aleft, Bleft) + min(Aright, Bright)) / 2` (even total).

## Complexity

- **Time:** `O(log(min(m, n)))`
- **Space:** `O(1)`
