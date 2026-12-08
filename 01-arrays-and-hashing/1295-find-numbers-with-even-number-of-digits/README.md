# 1295. Find Numbers with Even Number of Digits

- **Difficulty:** Easy
- **Topic:** Arrays & Hashing (Extra)
- **LeetCode:** [Find Numbers with Even Number of Digits](https://leetcode.com/problems/find-numbers-with-even-number-of-digits/)
- **Solution:** [solution.py](./solution.py)

## Approach

Iterate through each number in `nums`, convert `abs(num)` to a string to get its digit count, and increment `count` whenever the number of digits is even (`digits % 2 == 0`).

## Complexity

- **Time:** `O(n * d)` where `n` is the length of `nums` and `d` is the number of digits per element (`O(n)` under the problem constraint `nums[i] <= 10^5`).
- **Space:** `O(d)` for the temporary string representation (`O(1)` under the problem constraints).
