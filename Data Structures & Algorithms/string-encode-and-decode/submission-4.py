from collections import Counter
class Solution:

    def encode(self, strs: List[str]) -> str:
        
        # encode a list of strings 
        # possible encoding is, Count of chars, # and then word 
        encoded = "".join(f"{len(str)}#{str}"for str in strs)
        return encoded

    def decode(self, s: str) -> List[str]:
        # so we get a string with its length , and hash 
        # so basically when we read we have to move the pointer len + 1 
        # read and then put that in a list 

        res = []
        i = 0 

        while i < len(s):
            j = i 
            while s[j] != "#":
                j += 1 

            length = int(s[i:j])

            start = j + 1 
            end = start + length

            res.append(s[start:end])

            i = end 

        return res 


