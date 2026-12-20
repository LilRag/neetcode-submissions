class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # have a hashmap 
        # store the key:value as , num : index , if the difference is in the hashmap 
        # get the value and the current index 
        
        hashmap = {}

        for i, n in enumerate(nums):
            diff = target - n 
            if diff in hashmap:
                return [hashmap[diff], i]

            hashmap[n] = i 

        