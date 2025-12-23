# best time to buy and sell the stock 

# def the mx profit function 

def maxProfit(prices):
    min_price = float('inf')
    max_profit = 0

    for price in prices:

        min_price = min(min_price, price)
        max_profit = max(max_profit, price - min_price)

    return max_profit

# usage example
if __name__ == "__main__":
    prices = [7, 1, 5, 3, 6, 4]
    result = maxProfit(prices)
    print(f"Maximum Profit: {result}")  