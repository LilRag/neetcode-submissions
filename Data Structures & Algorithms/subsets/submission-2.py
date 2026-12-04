class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # backtrack 
        # at each stage we have to choose whether to include number or not 
        # dfs type approach 

        res = []
        subset = []
        def dfs(i):
            # made an include/exclude choise for every element 
            if i == len(nums):
                res.append(subset.copy())
                return 

            # branch 1 , include nums[i]
            subset.append(nums[i])
            dfs(i+1)
            # backtrack , undo the choice before exploring the next branch 
            subset.pop()

            # exclude nums[i]
            dfs(i+1)    

        dfs(0)
        return res 

