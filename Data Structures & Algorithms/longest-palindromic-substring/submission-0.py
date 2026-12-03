class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        if n < 2:
            return s

        dp = [[False] * n for _ in range(n)]
        start = 0
        max_len = 1

        # Fill the table bottom-up
        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                # Characters match AND (length <= 3 OR inner substring is a palindrome)
                if s[i] == s[j] and (j - i <= 2 or dp[i + 1][j - 1]):
                    dp[i][j] = True
                    
                    # Update the longest palindrome found so far
                    if j - i + 1 > max_len:
                        start = i
                        max_len = j - i + 1

        return s[start : start + max_len]