class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        # given an array of positive integers nums 
        # positive target 
        # return the minimal length of the subarray whose sum is greater than equal to target 

        # immediately i think of sliding window 
        # our result we main is the min length 
        # so we re checking the sum between the left and right pointer 
        # when our current sum has crossed or equal to 10 
        # we save the curr length 
        # move the left pointer 
        # if it hasnt then we move the right pointer 

        min_length = float('inf')
        n = len(nums)

        left = 0 
        right = 0 

        curr_sum = 0 

        for right in range(n):
            curr_sum += nums[right]
            
            #shrink the window 
            while curr_sum >= target:
                min_length = min(min_length , right - left + 1)
                curr_sum -= nums[left]
                left += 1 
        return min_length if min_length != float('inf') else 0 

