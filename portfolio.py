import yfinance as yf
import matplotlib.pyplot as plt
import csv

class Stock:
    def __init__(self, symbol, quantity, price):
        self.symbol = symbol
        self.quantity = quantity
        self.price = price

    def get_value(self):
        return self.quantity * self.price

    def update_price(self, new_price):
        self.price = new_price

    def __str__(self):
        return f"{self.symbol} | Qty: {self.quantity} | Price: ${self.price:.2f} | Value: ${self.get_value():.2f}"

class Portfolio:
    def __init__(self):
        self.stocks = {}
        self.load_portfolio()

    def add_stock(self, symbol, quantity, price):
        if symbol in self.stocks:
            stock = self.stocks[symbol]
            total_qty = stock.quantity + quantity
            new_avg_price = ((stock.quantity * stock.price) + (quantity * price)) / total_qty
            stock.quantity = total_qty
            stock.price = new_avg_price
        else:
            self.stocks[symbol] = Stock(symbol, quantity, price)
        self.save_portfolio()

    def display(self):
        if not self.stocks:
            print("Portfolio is empty.")
        else:
            for stock in sorted(self.stocks.values(), key=lambda s: s.get_value(), reverse=True):
                print(stock)

    def update_stock_price(self, symbol):
        try:
            data = yf.download(symbol, period="1d", progress=False, auto_adjust=False)
            if data.empty:
                print("No price data found.")
                return
            new_price = float(data["Close"].iloc[-1])
            self.stocks[symbol].update_price(new_price)
            print(f"{symbol} updated to ${new_price:.2f}")
            self.save_portfolio()
        except Exception as e:
            print("Error:", e)

    def remove_stock(self, symbol):
        if symbol in self.stocks:
            del self.stocks[symbol]
            self.save_portfolio()
            print(f"{symbol} removed from portfolio.")
        else:
            print(f"{symbol} not found in portfolio.")

    def total_value(self):
        total = sum(stock.get_value() for stock in self.stocks.values())
        print(f"Total Portfolio Value: ${total:.2f}")

    def plot(self):
        labels = []
        sizes = []
        for symbol, stock in self.stocks.items():
            value = stock.get_value()
            if value > 0:
                labels.append(symbol)
                sizes.append(value)
        if sizes:
            plt.figure(figsize=(6, 6))
            plt.pie(sizes, labels=labels, autopct="%1.1f%%")
            plt.title("Portfolio Allocation")
            plt.savefig("portfolio_chart.png")
            plt.show()
            print("Pie chart saved as portfolio_chart.png")
        else:
            print("Nothing to plot.")

    def save_portfolio(self):
        with open("portfolio.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Symbol", "Quantity", "Price"])
            for stock in self.stocks.values():
                writer.writerow([stock.symbol, stock.quantity, stock.price])

    def load_portfolio(self):
        try:
            with open("portfolio.csv", "r") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    symbol = row["Symbol"]
                    quantity = int(row["Quantity"])
                    price = float(row["Price"])
                    self.stocks[symbol] = Stock(symbol, quantity, price)
        except FileNotFoundError:
            pass

# Main Menu 
p = Portfolio()
print("\n-------------------WELCOME TO  PORTFOLIO TRACKER-----------------------")
while True:
    print("\nOptions:\n1. Add Stock\n2. Display All Stocks\n3. Update to Current Price\n4. Remove a Stock\n5. Total Value of Portfolio\n6. Portfolio Chart\n7. Exit")
    choice = input("Choose option: ").strip()

    if choice == "1":
        s = input("Symbol: ").upper()
        try:
            q = int(input("Quantity: "))
            pr = float(input("Price: "))
            p.add_stock(s, q, pr)
        except ValueError:
            print("Invalid input. Quantity must be an integer and price must be a number.")

    elif choice == "2":
        p.display()

    elif choice == "3":
        s = input("Symbol to update: ").upper()
        if s in p.stocks:
            p.update_stock_price(s)
        else:
            print("Symbol not in portfolio.")

    elif choice == "4":
        s = input("Symbol to remove: ").upper()
        p.remove_stock(s)

    elif choice == "5":
        p.total_value()

    elif choice == "6":
        p.plot()

    elif choice == "7" or choice.lower() == "q":
        print("Thank You!\nExiting...")
        break

    else:
        print("Invalid choice.")
