# 23. Merge k Sorted Lists

- **Difficulty:** Hard
- **Topic:** Linked List (NeetCode 150)
- **LeetCode:** [Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/)
- **Solution:** [solution.py](./solution.py)

## Approach

Use bottom-up divide-and-conquer pairwise merging. In each round, double `interval` and merge pairs `lists[i]` with `lists[i + interval]` using a standard two-list merge until all `k` lists are combined into `lists[0]`.

## Complexity

- **Time:** `O(N log k)` where `N` is the total number of nodes and `k` is the number of lists.
- **Space:** `O(1)` auxiliary space.
