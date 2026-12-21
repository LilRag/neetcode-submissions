class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        small = min(strs, key =len)

        for i,ch in enumerate(small):
            for s in strs:
                if s[i] != ch:
                    return small[:i]

        return small