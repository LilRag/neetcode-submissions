from collections import Counter
import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # so we just put a counter and count the frequencies
        # and return the top k elements 
        # we can use a min heap for top k 

        count = Counter(nums)
        min_heap = []

        for key, value in count.items():
            heapq.heappush(min_heap, (value, key))

        while len(min_heap) > k:
            heapq.heappop(min_heap)

        res = []

        for i in range(len(min_heap)):
            res.append(min_heap[i][1])

        return res
        
