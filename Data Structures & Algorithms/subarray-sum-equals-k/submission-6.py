class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # given an array of integers k , return the total number of subarrays that sum to k 

        res = 0 
        curSum = 0 
        prefixSums = {0:1}

        for num in nums:
            curSum += num
            diff = curSum - k 

            res += prefixSums.get(diff, 0)
            prefixSums[curSum] = 1 + prefixSums.get(curSum, 0)

        return res 

        
