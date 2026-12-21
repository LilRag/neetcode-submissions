from collections import defaultdict 

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # return the length of the longest consecutive sequence of elements that can be formed  
        # create hashmap mp that stores sequence lengths at boundary positions
        # initialize res = 0 to store the longest sequence found 
        # for each number num in the input 

            # if num is already in mp, skip it 
            # compute new sequence 
            # length = mp[num - 1] + mp[num + 1] + 1 
            # store this length at num

        # update boundaries 
        # left boundary mp[num - mp[num-1]] = length
        # right boundary mp[num + mp[num+1]] = length

        mp = defaultdict(int)
        res = 0 

        for num in nums:
            if not mp[num]:
                mp[num] = mp[num - 1] + mp[num + 1] + 1 
                mp[num - mp[num - 1]] = mp[num]
                mp[num + mp[num + 1]] = mp[num]
                res = max(res, mp[num])

        return res 