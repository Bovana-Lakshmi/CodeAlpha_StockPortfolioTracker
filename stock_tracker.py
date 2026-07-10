# CodeAlpha - Task 2
# Stock Portfolio Tracker

# Dictionary containing stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGLE": 150,
    "MSFT": 300,
    "AMZN": 170
}

total_investment = 0

print("=================================")
print("     STOCK PORTFOLIO TRACKER")
print("=================================")

num_stocks = int(input("Enter the number of stocks you own: "))

portfolio = []

for i in range(num_stocks):
    print(f"\nStock {i + 1}")

    stock_name = input("Enter Stock Name (AAPL/TSLA/GOOGLE/MSFT/AMZN): ").upper()
    quantity = int(input("Enter Quantity: "))

    if stock_name in stock_prices:
        investment = stock_prices[stock_name] * quantity
        total_investment += investment
        portfolio.append((stock_name, quantity, investment))
    else:
        print("Stock not available in portfolio dictionary.")

print("\n========== PORTFOLIO SUMMARY ==========")

for stock in portfolio:
    print(f"{stock[0]} | Quantity: {stock[1]} | Value: ₹{stock[2]}")

print("---------------------------------------")
print(f"Total Investment Value = ₹{total_investment}")

# Save result into a text file
with open("portfolio.txt", "w", encoding="utf-8") as file:
    file.write("STOCK PORTFOLIO SUMMARY\n")
    file.write("=========================\n\n")

    for stock in portfolio:
        file.write(
            f"{stock[0]} | Quantity: {stock[1]} | Value: ₹{stock[2]}\n"
        )

    file.write("\n")
    file.write(f"Total Investment Value = ₹{total_investment}")

print("\nPortfolio saved successfully in 'portfolio.txt'")