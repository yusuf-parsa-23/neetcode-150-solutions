# 01. Arrays & Hashing

**Progress:** NeetCode 150 `5 / 9` | Extra `7` | [← Back to Master List](../README.md)

## NeetCode 150 Problems

| # | Problem | Difficulty | Status | Solution | Complexity | Brief Approach |
| :-: | :--- | :-: | :-: | :-: | :-: | :--- |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Solved | [Python](./217-contains-duplicate/solution.py) | `O(n)` / `O(n)` | [Hash set check while scanning `nums`](./217-contains-duplicate/README.md) |
| 242 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Easy | Solved | [Python](./242-valid-anagram/solution.py) | `O(n)` / `O(k)` | [Compare character frequency dictionaries](./242-valid-anagram/README.md) |
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy | Solved | [Python](./1-two-sum/solution.py) | `O(n)` / `O(n)` | [One-pass hash map lookup for `target - num`](./1-two-sum/README.md) |
| 49 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Medium | Solved | [Python](./49-group-anagrams/solution.py) | `O(n*k log k)` / `O(n*k)` | [Group strings by sorted character key](./49-group-anagrams/README.md) |
| 347 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Medium | Pending | — | — | — |
| 238 | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | Medium | Solved | [Python](./238-product-of-array-except-self/solution.py) | `O(n)` / `O(1)` | [Two-pass prefix and suffix product accumulation](./238-product-of-array-except-self/README.md) |
| 36 | [Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) | Medium | Pending | — | — | — |
| 271 | [Encode and Decode Strings](https://leetcode.com/problems/encode-and-decode-strings/) | Medium | Pending | — | — | — |
| 128 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | Pending | — | — | — |

## Extra Problems

| # | Problem | Difficulty | Solution | Complexity | Brief Approach |
| :-: | :--- | :-: | :-: | :-: | :--- |
| 14 | [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/) | Easy | [Python](./14-longest-common-prefix/solution.py) | `O(S)` / `O(m)` | [Vertical scan across all strings by column](./14-longest-common-prefix/README.md) |
| 58 | [Length of Last Word](https://leetcode.com/problems/length-of-last-word/) | Easy | [Python](./58-length-of-last-word/solution.py) | `O(n)` / `O(n)` | [Strip whitespace and `rsplit(maxsplit=1)`](./58-length-of-last-word/README.md) |
| 485 | [Max Consecutive Ones](https://leetcode.com/problems/max-consecutive-ones/) | Easy | [Python](./485-max-consecutive-ones/solution.py) | `O(n)` / `O(1)` | [Track current and maximum streak of consecutive `1`s](./485-max-consecutive-ones/README.md) |
| 1295 | [Find Numbers with Even Number of Digits](https://leetcode.com/problems/find-numbers-with-even-number-of-digits/) | Easy | [Python](./1295-find-numbers-with-even-number-of-digits/solution.py) | `O(n*d)` / `O(d)` | [Convert `abs(num)` to string and count even lengths](./1295-find-numbers-with-even-number-of-digits/README.md) |
| 1480 | [Running Sum of 1d Array](https://leetcode.com/problems/running-sum-of-1d-array/) | Easy | [Python](./1480-running-sum-of-1d-array/solution.py) | `O(n)` / `O(n)` | [Maintain running prefix sum across array](./1480-running-sum-of-1d-array/README.md) |
| 1672 | [Richest Customer Wealth](https://leetcode.com/problems/richest-customer-wealth/) | Easy | [Python](./1672-richest-customer-wealth/solution.py) | `O(m*n)` / `O(1)` | [Take maximum row sum over all customers](./1672-richest-customer-wealth/README.md) |
| 1929 | [Concatenation of Array](https://leetcode.com/problems/concatenation-of-array/) | Easy | [Py 1](./1929-concatenation-of-array/solution_1.py) / [Py 2](./1929-concatenation-of-array/solution_2.py) | `O(n)` / `O(n)` | [List concat (`nums + nums`) or manual double-fill](./1929-concatenation-of-array/README.md) |
