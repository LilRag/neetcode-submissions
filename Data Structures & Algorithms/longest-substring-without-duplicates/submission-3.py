class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # given a string, find the length of the longest substring without duplicate chars 
        # a set to track the characters that have been seen 
        # left and right sliding window to check the string 


        seen = set()
        left = 0 
        res = 0

        for right in range(len(s)):

            while s[right] in seen:
                seen.remove(s[left])
                left += 1 
            
            seen.add(s[right])  
            res = max(res, right - left + 1)

        return res 


                