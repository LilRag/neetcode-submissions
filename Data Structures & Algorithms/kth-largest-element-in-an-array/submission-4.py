class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # kth element 
        # min heap of only k elements 
         
        import heapq 
        
        min_heap = []

        for i in range(len(nums)):
            heapq.heappush(min_heap, nums[i])

            if len(min_heap) > k:
                heapq.heappop(min_heap)

        return min_heap[0]
