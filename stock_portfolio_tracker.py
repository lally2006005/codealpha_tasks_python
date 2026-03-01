
prices = {
    "LALL": 200,
    "JYOO": 250,
    "PRAN": 150,
    "JIMM": 220,
    "LSSR": 250
}

my_shares = {}
grand_total = 0.0

print("~~~ Portfolio Calculator ~~~")
print(f"Available tickers are: {', '.join(prices.keys())}")
print("(Type 'ok' or 'exit' when you're finished)\n")

while True:
    ticker = input("Stock Ticker: ").strip().upper()

    if ticker in ['DONE', 'EXIT', 'QUIT']:
        break

    if ticker not in prices:
        print(f"Error: {ticker} isn't in our database. Try again.")
        continue

    raw_qty = input(f"How many shares of {ticker}? ")
    
    if not raw_qty.isdigit():
        print("Please enter a whole number for the quantity.")
        continue
    
    qty = int(raw_qty)
    
    if ticker in my_shares:
        my_shares[ticker] += qty
    else:
        my_shares[ticker] = qty

    print(f"Added {qty} of {ticker} to the list.\n")

print("\n~~~ FINAL SUMMARY ~~~")

for symbol, count in my_shares.items():
    subtotal = count * prices[symbol]
    grand_total += subtotal
    print(f"> {symbol}: {count} shares | Value: ${subtotal:,.2f}")

print("-" * 25)
print(f"TOTAL PORTFOLIO VALUE: ${grand_total:,.2f}")

save_it = input("\nExport these results to a text file? (y/n): ").lower()

if save_it.startswith('y'):
    filename = "my_portfolio.txt"
    with open(filename, "w") as f:
        f.write("Portfolio Export\n" + "="*20 + "\n")
        for s, c in my_shares.items():
            f.write(f"{s}: {c} shares (${c * prices[s]})\n")
        f.write(f"\nTotal: ${grand_total}")
    
    print(f"Successfully saved to {filename}")
else:
    print("Export skipped.")
   