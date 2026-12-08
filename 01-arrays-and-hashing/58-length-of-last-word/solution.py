class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        a = s.strip()

        v = a.rsplit(maxsplit = 1)[-1]

        return len(v)
