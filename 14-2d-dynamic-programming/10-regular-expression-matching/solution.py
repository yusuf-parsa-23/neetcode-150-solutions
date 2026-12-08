class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)
        # dp[j] represents whether s[i:] matches p[j:]
        dp = [False] * (n + 1)
        dp[n] = True  # Empty string matches empty pattern

        # Base case: matching an empty string s[m:] against pattern suffixes p[j:]
        # Only possible if p[j+1] == '*' (skipping the 'x*' pair)
        for j in range(n - 2, -1, -1):
            if p[j + 1] == '*':
                dp[j] = dp[j + 2]

        # Fill bottom-up from the end of s to the beginning
        for i in range(m - 1, -1, -1):
            prev_diag = dp[n]  # Tracks dp[i + 1][j + 1] from the previous row
            dp[n] = False      # Non-empty s[i:] cannot match empty pattern p[n:]

            for j in range(n - 1, -1, -1):
                temp = dp[j]   # Save dp[i + 1][j] before overwriting
                first_match = p[j] in {s[i], '.'}

                if j + 1 < n and p[j + 1] == '*':
                    # Option 1: Zero occurrences of preceding char -> dp[i][j + 2]
                    # Option 2: One or more occurrences -> first_match and dp[i + 1][j]
                    dp[j] = dp[j + 2] or (first_match and temp)
                else:
                    # Standard single-character match -> first_match and dp[i + 1][j + 1]
                    dp[j] = first_match and prev_diag

                prev_diag = temp

        return dp[0]
