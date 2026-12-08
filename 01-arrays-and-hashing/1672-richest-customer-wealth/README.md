# 1672. Richest Customer Wealth

- **Difficulty:** Easy
- **Topic:** Arrays & Hashing (Extra)
- **LeetCode:** [Richest Customer Wealth](https://leetcode.com/problems/richest-customer-wealth/)
- **Solution:** [solution.py](./solution.py)

## Approach

Iterate through each customer's account list in `accounts`, compute its total via `sum(customer)`, and track the maximum sum seen.

## Complexity

- **Time:** `O(m * n)` where `m` is the number of customers and `n` is the number of banks.
- **Space:** `O(1)`
