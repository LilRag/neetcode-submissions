from collections import Counter

class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        
        n = len(nums)
        counts = Counter(nums)

        return max(counts, key=counts.get)