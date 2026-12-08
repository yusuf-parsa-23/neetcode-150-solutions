# 25. Reverse Nodes in k-Group

- **Difficulty:** Hard
- **Topic:** Linked List (NeetCode 150)
- **LeetCode:** [Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/)
- **Solution:** [solution.py](./solution.py)

## Approach

Use a `dummy` node and `groupPrev` pointer. For each group, advance `k` steps with `getKth` (stopping if fewer than `k` nodes remain), reverse the `k` nodes in-place pointing the new tail to `groupNext`, then rewire `groupPrev.next` to `kth` and advance `groupPrev` to the reversed group's tail.

## Complexity

- **Time:** `O(n)`
- **Space:** `O(1)`
