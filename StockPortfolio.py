# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 330,
    "AMZN": 130
}

portfolio = {}
total_investment = 0

print("Enter your stock holdings. Type 'done' when finished.")

while True:
    stock = input("Enter stock symbol (e.g., AAPL): ").upper()
    if stock == "DONE":
        break
    if stock not in stock_prices:
        print("Stock not found in price list.")
        continue
    try:
        quantity = int(input(f"Enter quantity of {stock}: "))
        portfolio[stock] = portfolio.get(stock, 0) + quantity
    except ValueError:
        print("Please enter a valid integer.")

print("\n--- Portfolio Summary ---")
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    value = price * qty
    total_investment += value
    print(f"{stock}: {qty} shares × ${price} = ${value}")

print(f"\nTotal Investment Value: ${total_investment}")

# Optional: Save to file
save = input("Save summary to file? (yes/no): ").lower()
if save == "yes":
    file_format = input("Choose format - txt or csv: ").lower()
    filename = f"portfolio_summary.{file_format}"
    with open(filename, "w") as f:
        if file_format == "csv":
            f.write("Stock,Quantity,Price,Value\n")
            for stock, qty in portfolio.items():
                price = stock_prices[stock]
                value = price * qty
                f.write(f"{stock},{qty},{price},{value}\n")
            f.write(f",,,Total: ${total_investment}\n")
        else:
            f.write("Portfolio Summary\n")
            for stock, qty in portfolio.items():
                price = stock_prices[stock]
                value = price * qty
                f.write(f"{stock}: {qty} shares × ${price} = ${value}\n")
            f.write(f"\nTotal Investment Value: ${total_investment}\n")
    print(f"Summary saved to '{filename}'")
