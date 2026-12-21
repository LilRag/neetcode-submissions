class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # convert to a set 
        # start counting , only when num -1 not in the set 
        num_set = set(nums)

         
        longest = 0
        for num in num_set:
            if (num-1) not in num_set:
                length = 1
                while (num + length) in num_set:
                    length += 1 
                longest = max(length, longest)

        return longest