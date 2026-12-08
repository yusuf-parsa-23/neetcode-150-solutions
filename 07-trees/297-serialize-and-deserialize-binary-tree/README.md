# 297. Serialize and Deserialize Binary Tree

- **Difficulty:** Hard
- **Topic:** Trees (NeetCode 150)
- **LeetCode:** [Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/)
- **Solution:** [solution.py](./solution.py)

## Approach

Serialize the tree using preorder DFS, emitting `"N"` markers for `None` children and joining values with commas. Deserialize by consuming the comma-split token iterator in the same preorder DFS sequence, returning `None` on `"N"` and recursively rebuilding `left` and `right` subtrees.

## Complexity

- **Time:** `O(n)` for both `serialize` and `deserialize`.
- **Space:** `O(n)` for the serialized output / recursion stack.
