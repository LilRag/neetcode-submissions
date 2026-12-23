class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0 
        currSum = 0 

        prefix_sum = {0:1}


        for num in nums:
            currSum += num
            diff = currSum - k 

            res += prefix_sum.get(diff, 0)
            prefix_sum[currSum] =  1 + prefix_sum.get(currSum, 0)

        return res