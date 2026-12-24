class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        if n == 0:
            return

        M = [[False] * n for _ in range(n)]
        start, best = 0, 1                   

        for i in range(n - 1, -1, -1):        
            M[i][i] = True
            for j in range(i + 1, n):         
                if s[i] == s[j] and (j - i == 1 or M[i + 1][j - 1]):
                    M[i][j] = True
                    if j - i + 1 > best:
                        start, best = i, j - i + 1

        return s[start:start + best]