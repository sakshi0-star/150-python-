class Solutiom:
    def MaxProfit(self,prices):
        minprice = float("inf")
        max_profit = 0

        for price in prices:
            if price<minprice:
                minprice = price 

            else:
                profit = price - minprice
                max_profit =max(max_profit,profit)

        return max_profit
prices = [7,1,5,3,6,4]
result = Solutiom().MaxProfit(prices)
print(result) 