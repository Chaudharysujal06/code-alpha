import csv


def track_portfolio():
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOGL": 140,
        "MSFT": 380,
        "AMZN": 175,
    }

    print("=== Stock Portfolio Tracker ===")
    print("Available stocks and prices (USD):")
    for symbol, price in stock_prices.items():
        print(f"  {symbol}: ${price}")
    print("\nEnter 'done' as the stock name when finished.\n")

    portfolio = []
    total_investment = 0

    while True:
        stock_name = input("Enter stock symbol (or 'done'): ").strip().upper()
        if stock_name == "DONE":
            break

        if stock_name not in stock_prices:
            print(
                f"'{stock_name}' not found in available stocks. "
                "Please try again.\n"
            )
            continue

        try:
            quantity = int(input(f"Enter quantity for {stock_name}: ").strip())
            if quantity <= 0:
                print("Quantity must be a positive integer.\n")
                continue
        except ValueError:
            print("Invalid quantity. Please enter a whole number.\n")
            continue

        price = stock_prices[stock_name]
        value = price * quantity
        total_investment += value
        portfolio.append((stock_name, quantity, price, value))
        print(f"Added {quantity} shares of {stock_name} (${value:,}).\n")

    if not portfolio:
        print("No stocks were added to the portfolio.")
        return

    print("\n=== Portfolio Summary ===")
    for stock_name, qty, price, value in portfolio:
        print(f"{stock_name}: {qty} shares @ ${price} = ${value:,}")
    print(f"Total Investment Value: ${total_investment:,}")

    save_choice = input("\nSave summary to file? (txt/csv/no): ").strip().lower()
    if save_choice == "txt":
        with open("portfolio_summary.txt", "w", encoding="utf-8") as file:
            file.write("=== Portfolio Summary ===\n")
            for stock_name, qty, price, value in portfolio:
                file.write(
                    f"{stock_name}: {qty} shares @ ${price} = ${value:,}\n"
                )
            file.write(f"Total Investment Value: ${total_investment:,}\n")
        print("Saved to portfolio_summary.txt")
    elif save_choice == "csv":
        with open(
            "portfolio_summary.csv",
            "w",
            newline="",
            encoding="utf-8",
        ) as file:
            writer = csv.writer(file)
            writer.writerow(
                ["Stock", "Quantity", "Price (USD)", "Total Value (USD)"]
            )
            writer.writerows(portfolio)
            writer.writerow(["TOTAL", "", "", total_investment])
        print("Saved to portfolio_summary.csv")
    else:
        print("Summary not saved to file.")


if __name__ == "__main__":
    track_portfolio()
