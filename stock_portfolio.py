"""Simple console Stock Portfolio Tracker (Task 2)."""

STOCK_PRICES = {
    "AAPL": 180.0,
    "TSLA": 250.0,
    "GOOGL": 140.0,
    "MSFT": 420.0,
    "AMZN": 185.0,
}


def calculate_portfolio(holdings, prices=STOCK_PRICES):
    """Compute per-stock values and total portfolio value."""
    rows = []
    total_value = 0.0

    for symbol, quantity in holdings.items():
        if symbol not in prices:
            raise ValueError(f"Unknown stock symbol: {symbol}")
        if quantity <= 0:
            raise ValueError(f"Quantity for {symbol} must be positive.")

        price = float(prices[symbol])
        value = price * quantity
        total_value += value
        rows.append(
            {
                "symbol": symbol,
                "quantity": quantity,
                "price": price,
                "value": value,
            }
        )

    return rows, total_value


def format_portfolio_summary(rows, total_value):
    """Format the portfolio breakdown and total investment as a readable table."""
    if not rows:
        return "Portfolio is empty. Total Investment Value: $0.00"

    lines = [
        "=== Portfolio Summary ===",
        f"{'Stock':<8} {'Qty':>6} {'Price':>10} {'Total Value':>14}",
        "-" * 41,
    ]
    for row in rows:
        price_str = f"${row['price']:.2f}"
        value_str = f"${row['value']:.2f}"
        lines.append(
            f"{row['symbol']:<8} {row['quantity']:>6} {price_str:>10} {value_str:>14}"
        )
    lines.append("-" * 41)
    total_str = f"${total_value:.2f}"
    lines.append(f"{'Total Investment:':<26} {total_str:>14}")
    return "\n".join(lines)


def save_portfolio_txt(filepath, summary_text):
    """Write the formatted portfolio summary to a plain text file."""
    with open(filepath, "w", encoding="utf-8") as txt_file:
        txt_file.write(summary_text + "\n")
    return str(filepath)


def save_portfolio_csv(filepath, rows, total_value):
    """Write portfolio holdings and total investment value to a CSV file."""
    with open(filepath, "w", encoding="utf-8") as csv_file:
        csv_file.write("Stock,Quantity,Price,Total Value\n")
        for row in rows:
            csv_file.write(
                f"{row['symbol']},{row['quantity']},{row['price']:.2f},{row['value']:.2f}\n"
            )
        csv_file.write(f"TOTAL,,,{total_value:.2f}\n")
    return str(filepath)


def _prompt_save_portfolio(rows, total_value, summary_text):
    """Prompt the user to optionally export the portfolio to a .txt or .csv file."""
    while True:
        choice = input("\nSave portfolio to file? (txt/csv/no): ").strip().lower()
        if choice in ("", "n", "no"):
            return
        if choice in ("txt", "csv"):
            default_name = f"portfolio.{choice}"
            filename = input(f"Enter filename [{default_name}]: ").strip() or default_name
            if not filename.lower().endswith(f".{choice}"):
                filename = f"{filename}.{choice}"

            if choice == "txt":
                saved_path = save_portfolio_txt(filename, summary_text)
            else:
                saved_path = save_portfolio_csv(filename, rows, total_value)

            print(f"Portfolio saved to '{saved_path}'.")
            return
        print("Invalid choice. Please enter 'txt', 'csv', or 'no'.")


def run_portfolio_tracker(prices=STOCK_PRICES):
    """Run the interactive Stock Portfolio Tracker CLI. Returns total portfolio value."""
    holdings = {}

    print("=== Stock Portfolio Tracker ===")
    print("Available stocks:")
    for symbol, price in prices.items():
        print(f"  {symbol}: ${price:.2f}")
    print("Type a stock symbol to add shares, or 'done' to finish.\n")

    while True:
        symbol = input("Enter stock symbol (or 'done'): ").strip().upper()
        if symbol == "DONE":
            break

        if symbol not in prices:
            print(f"'{symbol}' is not in the supported stock list. Try again.\n")
            continue

        qty_raw = input(f"Enter quantity for {symbol}: ").strip()
        try:
            quantity = int(qty_raw)
        except ValueError:
            print("Invalid quantity. Please enter a whole number.\n")
            continue

        if quantity <= 0:
            print("Quantity must be greater than zero.\n")
            continue

        holdings[symbol] = holdings.get(symbol, 0) + quantity
        print(f"Added {quantity} share(s) of {symbol}.\n")

    rows, total_value = calculate_portfolio(holdings, prices)
    summary_text = format_portfolio_summary(rows, total_value)
    print("\n" + summary_text)

    if rows:
        _prompt_save_portfolio(rows, total_value, summary_text)

    return total_value


if __name__ == "__main__":
    run_portfolio_tracker()