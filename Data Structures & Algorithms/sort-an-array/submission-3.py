class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        n = len(nums)

        def heapify(heap_size, root):
            largest = root 
            left = 2*root + 1 
            right = 2*root + 2 

            if left < heap_size and nums[left] > nums[largest]:
                largest = left 

            if right < heap_size and nums[right] > nums[largest]:
                largest = right 

            if largest != root:
                nums[largest] , nums[root] = nums[root] , nums[largest] 
                heapify(heap_size, largest)

        for i in range(n//2 -1 , -1 , -1):
            heapify(n,i)

        for end in range(n-1, 0,-1):
            nums[0], nums[end] = nums[end] , nums[0]
            heapify(end, 0)

        return nums 
                