def maxprofit(prices):
  minprice=prices[0]
  max_profit=0
  for price in prices:
    if price<minprice:
        minprice=price
    else:
        profit=price-minprice
        if profit>max_profit:
            max_profit=profit
  return max_profit
print(maxprofit([7,1,5,3,6,4]))              
      

