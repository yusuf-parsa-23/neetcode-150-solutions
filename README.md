# NeetCode 150 Solutions

A structured, concise collection of LeetCode DSA solutions and brief approaches organized around the **NeetCode 150** roadmap — plus **Extra** practice problems grouped by matching pattern.

## Progress

**Total Solved:** `26` (`NeetCode 150: 18 / 150` | `Extra: 8`)
**NeetCode 150 Breakdown:** Easy `5 / 28` | Medium `4 / 101` | Hard `9 / 21`

| # | Topic | NeetCode 150 | Extra |
| :-: | :--- | :-: | :-: |
| 01 | [Arrays & Hashing](./01-arrays-and-hashing/) | `5 / 9` | `7` |
| 02 | [Two Pointers](./02-two-pointers/) | `2 / 5` | `1` |
| 03 | [Sliding Window](./03-sliding-window/) | `2 / 6` | `0` |
| 04 | [Stack](./04-stack/) | `1 / 7` | `0` |
| 05 | [Binary Search](./05-binary-search/) | `2 / 7` | `0` |
| 06 | [Linked List](./06-linked-list/) | `3 / 11` | `0` |
| 07 | [Trees](./07-trees/) | `1 / 15` | `0` |
| 08 | [Tries](./08-tries/) | `0 / 3` | `0` |
| 09 | [Heap / Priority Queue](./09-heap-priority-queue/) | `0 / 7` | `0` |
| 10 | [Backtracking](./10-backtracking/) | `0 / 9` | `0` |
| 11 | [Graphs](./11-graphs/) | `0 / 13` | `0` |
| 12 | [Advanced Graphs](./12-advanced-graphs/) | `0 / 6` | `0` |
| 13 | [1-D Dynamic Programming](./13-1d-dynamic-programming/) | `0 / 12` | `0` |
| 14 | [2-D Dynamic Programming](./14-2d-dynamic-programming/) | `1 / 11` | `0` |
| 15 | [Greedy](./15-greedy/) | `0 / 8` | `0` |
| 16 | [Intervals](./16-intervals/) | `0 / 6` | `0` |
| 17 | [Math & Geometry](./17-math-and-geometry/) | `0 / 8` | `0` |
| 18 | [Bit Manipulation](./18-bit-manipulation/) | `1 / 7` | `0` |
| — | [Extra (Other Topics)](./extra/) | — | `0` |

## Repository Structure

```text
neetcode-150-solutions/
├── README.md
├── 01-arrays-and-hashing/
│   ├── README.md
│   └── 1-two-sum/                      # NeetCode 150 & extra topic problems live here
│       ├── solution.<ext>
│       └── README.md                   # Brief approach & complexity
├── 02-two-pointers/
├── ...
├── 18-bit-manipulation/
└── extra/                              # Extra problems outside the 18 NeetCode 150 topics
    └── README.md
```

> **Adding extra problems:** If a problem fits one of the 18 NeetCode 150 topics, place its `<id>-<slug>/` folder inside that topic directory and list it under **Extra Problems** in both that topic's `README.md` and the table at the bottom of this file. For anything outside those 18 topics, place it inside [`extra/`](./extra/).

## NeetCode 150 Checklist

### 01. Arrays & Hashing

| # | Problem | Difficulty | Status | Solution | Approach |
| :-: | :--- | :-: | :-: | :-: | :--- |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Solved | [Python](./01-arrays-and-hashing/217-contains-duplicate/solution.py) | [Hash set duplicate check](./01-arrays-and-hashing/217-contains-duplicate/README.md) |
| 242 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Easy | Solved | [Python](./01-arrays-and-hashing/242-valid-anagram/solution.py) | [Character frequency map comparison](./01-arrays-and-hashing/242-valid-anagram/README.md) |
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy | Solved | [Python](./01-arrays-and-hashing/1-two-sum/solution.py) | [One-pass complement hash map](./01-arrays-and-hashing/1-two-sum/README.md) |
| 49 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Medium | Solved | [Python](./01-arrays-and-hashing/49-group-anagrams/solution.py) | [Sorted-word grouping with `defaultdict`](./01-arrays-and-hashing/49-group-anagrams/README.md) |
| 347 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Medium | Pending | — | — |
| 238 | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | Medium | Solved | [Python](./01-arrays-and-hashing/238-product-of-array-except-self/solution.py) | [Prefix & suffix product two-pass](./01-arrays-and-hashing/238-product-of-array-except-self/README.md) |
| 36 | [Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) | Medium | Pending | — | — |
| 271 | [Encode and Decode Strings](https://leetcode.com/problems/encode-and-decode-strings/) | Medium | Pending | — | — |
| 128 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | Pending | — | — |

### 02. Two Pointers

| # | Problem | Difficulty | Status | Solution | Approach |
| :-: | :--- | :-: | :-: | :-: | :--- |
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy | Solved | [Python](./02-two-pointers/125-valid-palindrome/solution.py) | [Two pointers skipping non-alphanumerics](./02-two-pointers/125-valid-palindrome/README.md) |
| 167 | [Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | Medium | Pending | — | — |
| 15 | [3Sum](https://leetcode.com/problems/3sum/) | Medium | Pending | — | — |
| 11 | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Medium | Pending | — | — |
| 42 | [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | Hard | Solved | [Python](./02-two-pointers/42-trapping-rain-water/solution.py) | [Two pointers tracking running left/right max](./02-two-pointers/42-trapping-rain-water/README.md) |

### 03. Sliding Window

| # | Problem | Difficulty | Status | Solution | Approach |
| :-: | :--- | :-: | :-: | :-: | :--- |
| 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | Pending | — | — |
| 3 | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Medium | Pending | — | — |
| 424 | [Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) | Medium | Pending | — | — |
| 567 | [Permutation in String](https://leetcode.com/problems/permutation-in-string/) | Medium | Pending | — | — |
| 76 | [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) | Hard | Solved | [Python](./03-sliding-window/76-minimum-window-substring/solution.py) | [Sliding window with frequency counts (`have == need`)](./03-sliding-window/76-minimum-window-substring/README.md) |
| 239 | [Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) | Hard | Solved | [Python](./03-sliding-window/239-sliding-window-maximum/solution.py) | [Monotonic decreasing deque of indices](./03-sliding-window/239-sliding-window-maximum/README.md) |

### 04. Stack

| # | Problem | Difficulty | Status | Solution | Approach |
| :-: | :--- | :-: | :-: | :-: | :--- |
| 20 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Easy | Pending | — | — |
| 155 | [Min Stack](https://leetcode.com/problems/min-stack/) | Medium | Pending | — | — |
| 150 | [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | Medium | Pending | — | — |
| 22 | [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) | Medium | Pending | — | — |
| 739 | [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | Medium | Pending | — | — |
| 853 | [Car Fleet](https://leetcode.com/problems/car-fleet/) | Medium | Pending | — | — |
| 84 | [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) | Hard | Solved | [Python](./04-stack/84-largest-rectangle-in-histogram/solution.py) | [Monotonic increasing stack of `(start, height)`](./04-stack/84-largest-rectangle-in-histogram/README.md) |

### 05. Binary Search

| # | Problem | Difficulty | Status | Solution | Approach |
| :-: | :--- | :-: | :-: | :-: | :--- |
| 704 | [Binary Search](https://leetcode.com/problems/binary-search/) | Easy | Solved | [Python](./05-binary-search/704-binary-search/solution.py) | [Iterative binary search](./05-binary-search/704-binary-search/README.md) |
| 74 | [Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) | Medium | Pending | — | — |
| 875 | [Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) | Medium | Pending | — | — |
| 153 | [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) | Medium | Pending | — | — |
| 33 | [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | Medium | Pending | — | — |
| 981 | [Time Based Key-Value Store](https://leetcode.com/problems/time-based-key-value-store/) | Medium | Pending | — | — |
| 4 | [Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/) | Hard | Solved | [Python](./05-binary-search/4-median-of-two-sorted-arrays/solution.py) | [Binary search partition on smaller array](./05-binary-search/4-median-of-two-sorted-arrays/README.md) |

### 06. Linked List

| # | Problem | Difficulty | Status | Solution | Approach |
| :-: | :--- | :-: | :-: | :-: | :--- |
| 206 | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | Easy | Pending | — | — |
| 21 | [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | Easy | Pending | — | — |
| 143 | [Reorder List](https://leetcode.com/problems/reorder-list/) | Medium | Pending | — | — |
| 19 | [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | Medium | Pending | — | — |
| 138 | [Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) | Medium | Pending | — | — |
| 2 | [Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) | Medium | Pending | — | — |
| 141 | [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) | Easy | Pending | — | — |
| 287 | [Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/) | Medium | Pending | — | — |
| 146 | [LRU Cache](https://leetcode.com/problems/lru-cache/) | Medium | Solved | [Python](./06-linked-list/146-lru-cache/solution.py) | [Hash map + doubly linked list with sentinels](./06-linked-list/146-lru-cache/README.md) |
| 23 | [Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | Hard | Solved | [Python](./06-linked-list/23-merge-k-sorted-lists/solution.py) | [Divide-and-conquer pairwise list merging](./06-linked-list/23-merge-k-sorted-lists/README.md) |
| 25 | [Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/) | Hard | Solved | [Python](./06-linked-list/25-reverse-nodes-in-k-group/solution.py) | [In-place k-node group reversal with dummy head](./06-linked-list/25-reverse-nodes-in-k-group/README.md) |

### 07. Trees

| # | Problem | Difficulty | Status | Solution | Approach |
| :-: | :--- | :-: | :-: | :-: | :--- |
| 226 | [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) | Easy | Pending | — | — |
| 104 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Easy | Pending | — | — |
| 543 | [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) | Easy | Pending | — | — |
| 110 | [Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/) | Easy | Pending | — | — |
| 100 | [Same Tree](https://leetcode.com/problems/same-tree/) | Easy | Pending | — | — |
| 572 | [Subtree of Another Tree](https://leetcode.com/problems/subtree-of-another-tree/) | Easy | Pending | — | — |
| 235 | [Lowest Common Ancestor of a Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) | Medium | Pending | — | — |
| 102 | [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) | Medium | Pending | — | — |
| 199 | [Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) | Medium | Pending | — | — |
| 1448 | [Count Good Nodes in Binary Tree](https://leetcode.com/problems/count-good-nodes-in-binary-tree/) | Medium | Pending | — | — |
| 98 | [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) | Medium | Pending | — | — |
| 230 | [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) | Medium | Pending | — | — |
| 105 | [Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | Medium | Pending | — | — |
| 124 | [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) | Hard | Pending | — | — |
| 297 | [Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/) | Hard | Solved | [Python](./07-trees/297-serialize-and-deserialize-binary-tree/solution.py) | [Preorder DFS with `"N"` null markers](./07-trees/297-serialize-and-deserialize-binary-tree/README.md) |

### 08. Tries

| # | Problem | Difficulty | Status | Solution | Approach |
| :-: | :--- | :-: | :-: | :-: | :--- |
| 208 | [Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) | Medium | Pending | — | — |
| 211 | [Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) | Medium | Pending | — | — |
| 212 | [Word Search II](https://leetcode.com/problems/word-search-ii/) | Hard | Pending | — | — |

### 09. Heap / Priority Queue

| # | Problem | Difficulty | Status | Solution | Approach |
| :-: | :--- | :-: | :-: | :-: | :--- |
| 703 | [Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) | Easy | Pending | — | — |
| 1046 | [Last Stone Weight](https://leetcode.com/problems/last-stone-weight/) | Easy | Pending | — | — |
| 973 | [K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) | Medium | Pending | — | — |
| 215 | [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | Medium | Pending | — | — |
| 621 | [Task Scheduler](https://leetcode.com/problems/task-scheduler/) | Medium | Pending | — | — |
| 355 | [Design Twitter](https://leetcode.com/problems/design-twitter/) | Medium | Pending | — | — |
| 295 | [Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) | Hard | Pending | — | — |

### 10. Backtracking

| # | Problem | Difficulty | Status | Solution | Approach |
| :-: | :--- | :-: | :-: | :-: | :--- |
| 78 | [Subsets](https://leetcode.com/problems/subsets/) | Medium | Pending | — | — |
| 39 | [Combination Sum](https://leetcode.com/problems/combination-sum/) | Medium | Pending | — | — |
| 46 | [Permutations](https://leetcode.com/problems/permutations/) | Medium | Pending | — | — |
| 90 | [Subsets II](https://leetcode.com/problems/subsets-ii/) | Medium | Pending | — | — |
| 40 | [Combination Sum II](https://leetcode.com/problems/combination-sum-ii/) | Medium | Pending | — | — |
| 79 | [Word Search](https://leetcode.com/problems/word-search/) | Medium | Pending | — | — |
| 131 | [Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/) | Medium | Pending | — | — |
| 17 | [Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) | Medium | Pending | — | — |
| 51 | [N-Queens](https://leetcode.com/problems/n-queens/) | Hard | Pending | — | — |

### 11. Graphs

| # | Problem | Difficulty | Status | Solution | Approach |
| :-: | :--- | :-: | :-: | :-: | :--- |
| 200 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium | Pending | — | — |
| 695 | [Max Area of Island](https://leetcode.com/problems/max-area-of-island/) | Medium | Pending | — | — |
| 133 | [Clone Graph](https://leetcode.com/problems/clone-graph/) | Medium | Pending | — | — |
| 286 | [Walls and Gates](https://leetcode.com/problems/walls-and-gates/) | Medium | Pending | — | — |
| 994 | [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | Medium | Pending | — | — |
| 417 | [Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/) | Medium | Pending | — | — |
| 130 | [Surrounded Regions](https://leetcode.com/problems/surrounded-regions/) | Medium | Pending | — | — |
| 207 | [Course Schedule](https://leetcode.com/problems/course-schedule/) | Medium | Pending | — | — |
| 210 | [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | Medium | Pending | — | — |
| 261 | [Graph Valid Tree](https://leetcode.com/problems/graph-valid-tree/) | Medium | Pending | — | — |
| 323 | [Number of Connected Components in an Undirected Graph](https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/) | Medium | Pending | — | — |
| 684 | [Redundant Connection](https://leetcode.com/problems/redundant-connection/) | Medium | Pending | — | — |
| 127 | [Word Ladder](https://leetcode.com/problems/word-ladder/) | Hard | Pending | — | — |

### 12. Advanced Graphs

| # | Problem | Difficulty | Status | Solution | Approach |
| :-: | :--- | :-: | :-: | :-: | :--- |
| 332 | [Reconstruct Itinerary](https://leetcode.com/problems/reconstruct-itinerary/) | Hard | Pending | — | — |
| 1584 | [Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) | Medium | Pending | — | — |
| 743 | [Network Delay Time](https://leetcode.com/problems/network-delay-time/) | Medium | Pending | — | — |
| 778 | [Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/) | Hard | Pending | — | — |
| 269 | [Alien Dictionary](https://leetcode.com/problems/alien-dictionary/) | Hard | Pending | — | — |
| 787 | [Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) | Medium | Pending | — | — |

### 13. 1-D Dynamic Programming

| # | Problem | Difficulty | Status | Solution | Approach |
| :-: | :--- | :-: | :-: | :-: | :--- |
| 70 | [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | Easy | Pending | — | — |
| 746 | [Min Cost Climbing Stairs](https://leetcode.com/problems/min-cost-climbing-stairs/) | Easy | Pending | — | — |
| 198 | [House Robber](https://leetcode.com/problems/house-robber/) | Medium | Pending | — | — |
| 213 | [House Robber II](https://leetcode.com/problems/house-robber-ii/) | Medium | Pending | — | — |
| 5 | [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/) | Medium | Pending | — | — |
| 647 | [Palindromic Substrings](https://leetcode.com/problems/palindromic-substrings/) | Medium | Pending | — | — |
| 91 | [Decode Ways](https://leetcode.com/problems/decode-ways/) | Medium | Pending | — | — |
| 322 | [Coin Change](https://leetcode.com/problems/coin-change/) | Medium | Pending | — | — |
| 152 | [Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) | Medium | Pending | — | — |
| 139 | [Word Break](https://leetcode.com/problems/word-break/) | Medium | Pending | — | — |
| 300 | [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) | Medium | Pending | — | — |
| 416 | [Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) | Medium | Pending | — | — |

### 14. 2-D Dynamic Programming

| # | Problem | Difficulty | Status | Solution | Approach |
| :-: | :--- | :-: | :-: | :-: | :--- |
| 62 | [Unique Paths](https://leetcode.com/problems/unique-paths/) | Medium | Pending | — | — |
| 1143 | [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) | Medium | Pending | — | — |
| 309 | [Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/) | Medium | Pending | — | — |
| 518 | [Coin Change II](https://leetcode.com/problems/coin-change-ii/) | Medium | Pending | — | — |
| 494 | [Target Sum](https://leetcode.com/problems/target-sum/) | Medium | Pending | — | — |
| 97 | [Interleaving String](https://leetcode.com/problems/interleaving-string/) | Medium | Pending | — | — |
| 329 | [Longest Increasing Path in a Matrix](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/) | Hard | Pending | — | — |
| 115 | [Distinct Subsequences](https://leetcode.com/problems/distinct-subsequences/) | Hard | Pending | — | — |
| 72 | [Edit Distance](https://leetcode.com/problems/edit-distance/) | Medium | Pending | — | — |
| 312 | [Burst Balloons](https://leetcode.com/problems/burst-balloons/) | Hard | Pending | — | — |
| 10 | [Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/) | Hard | Solved | [Python](./14-2d-dynamic-programming/10-regular-expression-matching/solution.py) | [Space-optimized bottom-up DP (1-D row)](./14-2d-dynamic-programming/10-regular-expression-matching/README.md) |

### 15. Greedy

| # | Problem | Difficulty | Status | Solution | Approach |
| :-: | :--- | :-: | :-: | :-: | :--- |
| 53 | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | Medium | Pending | — | — |
| 55 | [Jump Game](https://leetcode.com/problems/jump-game/) | Medium | Pending | — | — |
| 45 | [Jump Game II](https://leetcode.com/problems/jump-game-ii/) | Medium | Pending | — | — |
| 134 | [Gas Station](https://leetcode.com/problems/gas-station/) | Medium | Pending | — | — |
| 846 | [Hand of Straights](https://leetcode.com/problems/hand-of-straights/) | Medium | Pending | — | — |
| 1899 | [Merge Triplets to Form Target Triplet](https://leetcode.com/problems/merge-triplets-to-form-target-triplet/) | Medium | Pending | — | — |
| 763 | [Partition Labels](https://leetcode.com/problems/partition-labels/) | Medium | Pending | — | — |
| 678 | [Valid Parenthesis String](https://leetcode.com/problems/valid-parenthesis-string/) | Medium | Pending | — | — |

### 16. Intervals

| # | Problem | Difficulty | Status | Solution | Approach |
| :-: | :--- | :-: | :-: | :-: | :--- |
| 57 | [Insert Interval](https://leetcode.com/problems/insert-interval/) | Medium | Pending | — | — |
| 56 | [Merge Intervals](https://leetcode.com/problems/merge-intervals/) | Medium | Pending | — | — |
| 435 | [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) | Medium | Pending | — | — |
| 252 | [Meeting Rooms](https://leetcode.com/problems/meeting-rooms/) | Easy | Pending | — | — |
| 253 | [Meeting Rooms II](https://leetcode.com/problems/meeting-rooms-ii/) | Medium | Pending | — | — |
| 1851 | [Minimum Interval to Include Each Query](https://leetcode.com/problems/minimum-interval-to-include-each-query/) | Hard | Pending | — | — |

### 17. Math & Geometry

| # | Problem | Difficulty | Status | Solution | Approach |
| :-: | :--- | :-: | :-: | :-: | :--- |
| 48 | [Rotate Image](https://leetcode.com/problems/rotate-image/) | Medium | Pending | — | — |
| 54 | [Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) | Medium | Pending | — | — |
| 73 | [Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/) | Medium | Pending | — | — |
| 202 | [Happy Number](https://leetcode.com/problems/happy-number/) | Easy | Pending | — | — |
| 66 | [Plus One](https://leetcode.com/problems/plus-one/) | Easy | Pending | — | — |
| 50 | [Pow(x, n)](https://leetcode.com/problems/powx-n/) | Medium | Pending | — | — |
| 43 | [Multiply Strings](https://leetcode.com/problems/multiply-strings/) | Medium | Pending | — | — |
| 2013 | [Detect Squares](https://leetcode.com/problems/detect-squares/) | Medium | Pending | — | — |

### 18. Bit Manipulation

| # | Problem | Difficulty | Status | Solution | Approach |
| :-: | :--- | :-: | :-: | :-: | :--- |
| 136 | [Single Number](https://leetcode.com/problems/single-number/) | Easy | Pending | — | — |
| 191 | [Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/) | Easy | Pending | — | — |
| 338 | [Counting Bits](https://leetcode.com/problems/counting-bits/) | Easy | Pending | — | — |
| 190 | [Reverse Bits](https://leetcode.com/problems/reverse-bits/) | Easy | Pending | — | — |
| 268 | [Missing Number](https://leetcode.com/problems/missing-number/) | Easy | Pending | — | — |
| 371 | [Sum of Two Integers](https://leetcode.com/problems/sum-of-two-integers/) | Medium | Pending | — | — |
| 7 | [Reverse Integer](https://leetcode.com/problems/reverse-integer/) | Medium | Solved | [Python](./18-bit-manipulation/7-reverse-integer/solution.py) | [Digit-by-digit reversal with 32-bit overflow check](./18-bit-manipulation/7-reverse-integer/README.md) |

## Extra Problems

Additional problems solved beyond the NeetCode 150 roadmap (placed in their matching topic folder or in [`extra/`](./extra/)).

| # | Problem | Topic | Difficulty | Solution | Approach |
| :-: | :--- | :--- | :-: | :-: | :--- |
| 14 | [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/) | Arrays & Hashing | Easy | [Python](./01-arrays-and-hashing/14-longest-common-prefix/solution.py) | [Vertical character scanning](./01-arrays-and-hashing/14-longest-common-prefix/README.md) |
| 58 | [Length of Last Word](https://leetcode.com/problems/length-of-last-word/) | Arrays & Hashing | Easy | [Python](./01-arrays-and-hashing/58-length-of-last-word/solution.py) | [Strip and right-split last token](./01-arrays-and-hashing/58-length-of-last-word/README.md) |
| 485 | [Max Consecutive Ones](https://leetcode.com/problems/max-consecutive-ones/) | Arrays & Hashing | Easy | [Python](./01-arrays-and-hashing/485-max-consecutive-ones/solution.py) | [Single-pass streak counter](./01-arrays-and-hashing/485-max-consecutive-ones/README.md) |
| 1295 | [Find Numbers with Even Number of Digits](https://leetcode.com/problems/find-numbers-with-even-number-of-digits/) | Arrays & Hashing | Easy | [Python](./01-arrays-and-hashing/1295-find-numbers-with-even-number-of-digits/solution.py) | [String digit-count check](./01-arrays-and-hashing/1295-find-numbers-with-even-number-of-digits/README.md) |
| 1480 | [Running Sum of 1d Array](https://leetcode.com/problems/running-sum-of-1d-array/) | Arrays & Hashing | Easy | [Python](./01-arrays-and-hashing/1480-running-sum-of-1d-array/solution.py) | [Prefix sum accumulation](./01-arrays-and-hashing/1480-running-sum-of-1d-array/README.md) |
| 1672 | [Richest Customer Wealth](https://leetcode.com/problems/richest-customer-wealth/) | Arrays & Hashing | Easy | [Python](./01-arrays-and-hashing/1672-richest-customer-wealth/solution.py) | [Row-wise sum maximum](./01-arrays-and-hashing/1672-richest-customer-wealth/README.md) |
| 1929 | [Concatenation of Array](https://leetcode.com/problems/concatenation-of-array/) | Arrays & Hashing | Easy | [Py 1](./01-arrays-and-hashing/1929-concatenation-of-array/solution_1.py) / [Py 2](./01-arrays-and-hashing/1929-concatenation-of-array/solution_2.py) | [List concat / manual copy](./01-arrays-and-hashing/1929-concatenation-of-array/README.md) |
| 1768 | [Merge Strings Alternately](https://leetcode.com/problems/merge-strings-alternately/) | Two Pointers | Easy | [Python](./02-two-pointers/1768-merge-strings-alternately/solution.py) | [Index-wise alternating merge](./02-two-pointers/1768-merge-strings-alternately/README.md) |
