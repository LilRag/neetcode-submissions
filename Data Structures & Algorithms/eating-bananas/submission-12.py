class Solution:

    import math 

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #piles[i] number of bananas in the ith pile 
        # integer h , represents number of hours you have to eat all bananas 
        # bananas per hour eating rate k , decide this value 
        # min k , so that we can eat the bananas within h hours 


        # so we do binary search between the min and max range 
        # min would be 1 banana 
        # max is the max bananas in a pile
        # then we optimize accordingly 

        min_eat = 1 
        max_eat = max(piles)

        res = max_eat

        while min_eat <= max_eat: 
            mid = (min_eat + max_eat)// 2
            count = 0 
            for i in range(len(piles)):
                count += math.ceil(piles[i] / mid)

            if count <= h:
                res = mid
                max_eat = mid - 1 

            else:
                min_eat = mid + 1 

        return res