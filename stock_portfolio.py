# Hardcoded stock prices
stock_prices = {
    "AAPL": 188,
    "TSLA": 250,
    "GOOG": 135,
    "AMZN": 145,
    "MSFT": 320
}

portfolio = {}
total_investment = 0

print("📊 Stock Portfolio Tracker")

# Take user input
n = int(input("Enter number of stocks you want to add: "))

for i in range(n):
    stock_name = input("Enter stock name (e.g., AAPL): ").upper()
    
    if stock_name in stock_prices:
        quantity = int(input(f"Enter quantity of {stock_name}: "))
        portfolio[stock_name] = quantity
    else:
        print("❌ Stock not found in price list!")

# Calculate total investment
for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    total_value = price * quantity
    total_investment += total_value
    print(f"{stock} -> {quantity} shares × {price} = {total_value}")

print("\n💰 Total Investment Value:", total_investment)

# Optional: Save to file
save = input("Do you want to save result to file? (yes/no): ").lower()

if save == "yes":
    file = open("portfolio.txt", "w")
    
    file.write("Stock Portfolio Summary\n")
    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        total_value = price * quantity
        file.write(f"{stock} -> {quantity} × {price} = {total_value}\n")
    
    file.write(f"\nTotal Investment: {total_investment}")
    file.close()
    
    print("✅ Data saved to portfolio.txt")

print("📁 Program Finished!")