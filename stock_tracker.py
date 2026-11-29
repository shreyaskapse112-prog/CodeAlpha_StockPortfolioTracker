
print("====================================")
print("       STOCK PORTFOLIO TRACKER")
print("====================================")

# Predefined stock prices
stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 170,
    "MSFT": 400
}

portfolio = {}
total_investment = 0

print("\nAvailable Stocks:")
for stock, price in stocks.items():
    print(stock, ":", price)

print("\nEnter your stock details.")
print("Type 'done' when finished.")

while True:
    name = input("\nEnter stock name: ").upper().strip()

    if name == "DONE":
        break

    if name not in stocks:
        print("Stock not available!")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

    except ValueError:
        print("Please enter a valid number.")
        continue

    portfolio[name] = portfolio.get(name, 0) + quantity

print("\n========== PORTFOLIO SUMMARY ==========")

for name, quantity in portfolio.items():
    investment = stocks[name] * quantity
    total_investment += investment

    print(name, "| Quantity:", quantity,
          "| Investment:", investment)

print("---------------------------------------")
print("Total Investment:", total_investment)
print("=======================================")
print("Thank you for using Stock Tracker!")
