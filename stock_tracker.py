stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 175,
    "MSFT": 420
}

total_investment = 0
portfolio = []

print("Welcome to Stock Portfolio Tracker")
print("----------------------------------")

while True:
    stock_name = input(
        "Enter stock name (or type done to finish): "
    ).upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not found!")
        continue

    try:
        quantity = int(input("Enter stock quantity: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if quantity <= 0:
        print("Quantity must be greater than zero.")
        continue

    price = stock_prices[stock_name]
    stock_value = price * quantity
    total_investment += stock_value

    portfolio.append((stock_name, quantity, price, stock_value))

    print("Stock value: $", stock_value)

print("\n-------- Portfolio Summary --------")

for stock_name, quantity, price, stock_value in portfolio:
    print(f"{stock_name} | Quantity: {quantity} | Value: ${stock_value}")

print("Total investment: $", total_investment)

with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Summary\n")
    file.write("-----------------------\n")

    for stock_name, quantity, price, stock_value in portfolio:
        file.write(
            f"{stock_name} | Quantity: {quantity} | "
            f"Price: ${price} | Value: ${stock_value}\n"
        )

    file.write(f"Total investment: ${total_investment}\n")

print("Portfolio saved successfully to portfolio.txt")