class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        # divide the number by 26 
        # quotient becomes the first char and remainder is the offset 

        result = []

        while columnNumber >0:
            columnNumber -= 1 
            remainder = columnNumber%26 
            result.append(chr(ord('A') + remainder))
            columnNumber //= 26

        return "".join(reversed(result ))