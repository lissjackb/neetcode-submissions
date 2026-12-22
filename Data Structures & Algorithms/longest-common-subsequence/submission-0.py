class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)
        M = [[0] * (n + 1) for _ in range(m + 1)]

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    M[i][j] = 1 + M[i - 1][j - 1]
                else:
                    M[i][j] = max(M[i - 1][j], M[i][j - 1])

        return M[m][n]
  