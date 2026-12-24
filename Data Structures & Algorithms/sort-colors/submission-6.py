class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # you are given an array of n elements 
        # each element is an integer 
        # 0 -> red , 1 -> white , 2-> blue 

        # sort the array in place, such that elements of the same color are grouped together 

        counts =[0,0,0]

        for num in nums:
            counts[num] += 1 

        index = 0 
        for i in range(3):

            while counts[i]:
                counts[i] -= 1 
                nums[index] = i 
                index += 1 

