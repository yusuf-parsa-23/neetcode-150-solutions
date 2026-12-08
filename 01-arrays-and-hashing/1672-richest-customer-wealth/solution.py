class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        maximum = 0

        for customer in accounts:
            maximum = max(maximum, sum(customer))

        return maximum
