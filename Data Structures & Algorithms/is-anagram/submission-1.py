from collections import defaultdict

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # we could create a dictionary, like a counter in alphabetical order  
        # based on each character in the t word , reduce one element 
        # less space complexity 
        # cross check the lengths first 
        # no need alphabetical required 

        if len(s) != len(t):
            return False 

        counts = defaultdict(int)

        for ch in s:
            counts[ch] += 1 
        
        for ch in t:
            if counts[ch] == 0:
                return False 
            counts[ch] -= 1 

        return True 