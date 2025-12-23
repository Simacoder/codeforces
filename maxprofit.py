# get the maximum profit from stock prices

def max_profit(prices):
    left = 0

    right = left + 1
    max_profit = 0

    while right < len(prices):
        if prices[left] < prices[right]:
            profit = prices[right] - prices[left]
            max_profit = max(max_profit, profit)
        else:
            left = right
        right += 1
    
    return max_profit


# Example usage

if __name__ == "__main__":
    stock_prices = [7, 1, 5, 3, 6, 4]
    stock_prices2 = [9, 8, 7, 6, 5]
    print("Maximum Profit:", max_profit(stock_prices2))  # Output: 0
    print("Maximum Profit:", max_profit(stock_prices))  # Output: 5 
    
