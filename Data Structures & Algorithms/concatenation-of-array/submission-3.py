class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # integer array nums of length n 
        # ans array of length 2n 
        # ans[i] = nums[i] and ans[i+n] = nums[i]

        ans = nums*2
        return ans 