# 1929. Concatenation of Array

- **Difficulty:** Easy
- **Topic:** Arrays & Hashing (Extra)
- **LeetCode:** [Concatenation of Array](https://leetcode.com/problems/concatenation-of-array/)
- **Solutions:** [solution_1.py](./solution_1.py) | [solution_2.py](./solution_2.py)

## Approaches

- **Solution 1 (`solution_1.py`):** Concatenate `nums` with itself using Python list addition (`nums + nums`).
- **Solution 2 (`solution_2.py`):** Explicitly copy `nums` into a duplicate array, allocate an output array of size `2 * n`, and populate the first and second halves manually.

## Complexity

- **Time:** `O(n)` for both solutions.
- **Space:** `O(n)` for the returned `2n` array (and auxiliary `duplicate` array in Solution 2).
