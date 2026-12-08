# 7. Reverse Integer

- **Difficulty:** Medium
- **Topic:** Bit Manipulation (NeetCode 150)
- **LeetCode:** [Reverse Integer](https://leetcode.com/problems/reverse-integer/)
- **Solution:** [solution.py](./solution.py)

## Approach

Extract the sign of `x` and work with `abs(x)`. Pop digits from the right using `x % 10` and `x //= 10`, and build the reversed integer `rev`. Before pushing each digit, check `rev > (limit - digit) // 10` against the 32-bit signed integer bound (`2^31 - 1` for positive, `2^31` for negative) and return `0` if appending the digit would overflow.

## Complexity

- **Time:** `O(log10 |x|)` — proportional to the number of digits in `x` (at most 10 iterations for a 32-bit integer, effectively `O(1)`).
- **Space:** `O(1)`.
