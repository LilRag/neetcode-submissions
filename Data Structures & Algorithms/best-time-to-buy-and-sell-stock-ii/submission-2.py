class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # prices[i] is the price of a given stock on ith day 

        # on each day we can buy or sell 
        # we can buy and sell on same day 
        # we can do any number of transactions but at most one share of stock 


        # prices = [7,1,5,3,6,4]

        # buy on day2 , sell of day 3 m profit -> 4 
        # buy on day4 , sell on day 5 profit -> 3 

        # sliding window
        # l -> 0, r -> 0 profit = 0
        # l -> 0, r -> 1 profit = -6 

        # so if profit less than 0 , we can sell 
        # then l moves to the next pointer 
         
        total_profit = 0 
        for i in range(1,len(prices)):
            if prices[i] > prices[i-1]:
                total_profit += prices[i] - prices[i-1]

        return total_profit