class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)

        for i in range(n // 2):
            if s[i] == s[n - 1 - i]:
                return i

        if (n - 1) % 2 == 0:
            return int((n - 1) / 2)
        else:
            return -1
