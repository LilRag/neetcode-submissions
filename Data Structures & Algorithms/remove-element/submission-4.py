from collections import Counter
class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # we have to remove all occurrences of val in nums inplace 
        # first k elements of nums contain the elements which are not equal to val 
        # remaining elements of nums are not important as well as size of nums 

        left = 0 

        for i in range(len(nums)):
            if nums[i] != val:
                nums[left] = nums[i]
                left += 1 

        return left

    