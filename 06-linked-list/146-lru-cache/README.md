# 146. LRU Cache

- **Difficulty:** Medium
- **Topic:** Linked List (NeetCode 150)
- **LeetCode:** [LRU Cache](https://leetcode.com/problems/lru-cache/)
- **Solution:** [solution.py](./solution.py)

## Approach

Combine a hash map (`key -> Node`) with a doubly linked list bounded by sentinel `left` (LRU) and `right` (MRU) nodes. On `get` or `put` of an existing key, unlink and re-insert the node right before `right`. On inserting a new key beyond capacity, evict `left.next` from both the list and hash map.

## Complexity

- **Time:** `O(1)` for both `get` and `put`.
- **Space:** `O(capacity)` for the hash map and doubly linked list nodes.
