class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = 1
        profit = 0
        while(r < len(prices)):
            if prices[l] < prices[r]:
                profit = max(profit, prices[r]-prices[l])
            else:
                l=r
            r+=1
        return profit
            





    
    
    
    # O(n2)
        # profit = 0
        # for i in range(len(prices)):
        #     for j in range(i+1, len(prices)):
        #         if prices[j] - prices[i] > profit:
        #             profit = prices[j] - prices[i]
        # return profit



            

            
            

        