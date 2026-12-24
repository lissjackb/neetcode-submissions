class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        if n == 0:
            return ""

        # M[i][j] = True if s[i..j] is a palindrome
        M = [[False] * n for _ in range(n)]
        start, best = 0, 1                   

        count = 0 
        for i in range(n - 1, -1, -1):      
            M[i][i] = True
            count += 1
            for j in range(i + 1, n):       
                if s[i] == s[j] and (j - i == 1 or M[i + 1][j - 1]):
                    M[i][j] = True
                    count += 1

        return count