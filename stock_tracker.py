from datetime import datetime

# Sample prices are illustrative values for this programming exercise only.
STOCK_PRICES = {
    "AAPL": 180.00,
    "TSLA": 250.00,
    "MSFT": 420.00,
    "GOOGL": 175.00,
    "AMZN": 190.00,
}

def get_positive_quantity():
    while True:
        try:
            quantity = int(input("Enter quantity: "))
            if quantity <= 0:
                print("Quantity must be greater than zero.")
                continue
            return quantity
        except ValueError:
            print("Please enter a whole number.")

def track_portfolio():
    portfolio = []
    print("=== STOCK PORTFOLIO TRACKER ===")
    print("Available symbols and sample prices:")
    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol}: ${price:.2f}")

    while True:
        symbol = input("\nEnter stock symbol (or DONE to finish): ").strip().upper()
        if symbol == "DONE":
            break
        if symbol not in STOCK_PRICES:
            print("Symbol not found. Choose one from the displayed list.")
            continue

        quantity = get_positive_quantity()
        price = STOCK_PRICES[symbol]
        portfolio.append({
            "symbol": symbol,
            "quantity": quantity,
            "price": price,
            "value": quantity * price
        })
        print(f"Added {quantity} share(s) of {symbol}.")

    if not portfolio:
        print("No stocks were added.")
        return

    total = sum(item["value"] for item in portfolio)
    print("\n=== PORTFOLIO SUMMARY ===")
    for item in portfolio:
        print(f'{item["symbol"]}: {item["quantity"]} x ${item["price"]:.2f} = ${item["value"]:.2f}')
    print(f"Total portfolio value: ${total:.2f}")

    save = input("\nSave summary to portfolio_report.txt? (y/n): ").strip().lower()
    if save == "y":
        with open("portfolio_report.txt", "w", encoding="utf-8") as report:
            report.write(f"Portfolio report - {datetime.now():%Y-%m-%d %H:%M}\\n")
            for item in portfolio:
                report.write(
                    f'{item["symbol"]}: {item["quantity"]} x '
                    f'${item["price"]:.2f} = ${item["value"]:.2f}\\n'
                )
            report.write(f"Total portfolio value: ${total:.2f}\\n")
        print("Report saved as portfolio_report.txt")

if __name__ == "__main__":
    track_portfolio()
