# Step 1: Define hardcoded stock prices (dictionary)
stock_prices = {
    "AAPL": 180,    # Apple
    "TSLA": 250,    # Tesla
    "GOOG": 140,    # Google
    "AMZN": 130,    # Amazon
    "MSFT": 320     # Microsoft
}

# Step 2: Initialize a portfolio dictionary
portfolio = {}
print("📈 Welcome to the Stock Portfolio Tracker!")
print("Available stocks and their prices (USD):")
for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

# Step 3: Take user input for stocks and quantities
while True:
    stock_name = input("\nEnter stock symbol (or type 'done' to finish): ").upper()
    if stock_name == "DONE":
        break
    if stock_name not in stock_prices:
        print("❌ Invalid stock symbol! Please choose from the list.")
        continue
    try:
        quantity = int(input(f"Enter quantity of {stock_name}: "))
    except ValueError:
        print("❌ Please enter a valid number.")
        continue
    # Add to portfolio
    if stock_name in portfolio:
        portfolio[stock_name] += quantity
    else:
        portfolio[stock_name] = quantity

# Step 4: Calculate total investment
total_investment = 0
print("\n💹 Your Portfolio Summary:")
print("----------------------------")
for stock, qty in portfolio.items():
    value = qty * stock_prices[stock]
    total_investment += value
    print(f"{stock} - {qty} shares x ${stock_prices[stock]} = ${value}")

print("----------------------------")
print(f"💰 Total Investment Value: ${total_investment}")

# Step 5 (Optional): Save to a file
save = input("\nWould you like to save this summary to a file? (yes/no): ").lower()
if save == "yes":
    with open("portfolio_summary.txt", "w") as file:
        file.write("Stock Portfolio Summary\n")
        file.write("----------------------------\n")
        for stock, qty in portfolio.items():
            value = qty * stock_prices[stock]
            file.write(f"{stock} - {qty} shares x ${stock_prices[stock]} = ${value}\n")
        file.write("----------------------------\n")
        file.write(f"Total Investment Value: ${total_investment}\n")
    print("✅ Portfolio saved to 'portfolio_summary.txt'.")

print("\n📊 Thank you for using the Stock Portfolio Tracker!")