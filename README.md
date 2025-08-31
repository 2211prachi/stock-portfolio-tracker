# Stock Portfolio Tracker

A simple Python-based Stock Portfolio Tracker that helps you manage your investments.  
You can add, remove, update, and visualize your stock holdings using real-time market data from Yahoo Finance.

---

## Features
- Add new stocks with quantity and purchase price
- Automatically update stock prices using `yfinance`
- Remove stocks from portfolio
- View detailed stock list with quantity, price, and total value
- Display total portfolio value
- Generate a pie chart for portfolio allocation
- Persistent storage using CSV file

---

## Project Structure
.
├── portfolio.csv          # Saved stock data
├── portfolio_chart.png    # Pie chart of portfolio allocation (generated)
├── stock_portfolio.py     # Main program
└── README.md              # Documentation

---

## Installation

1. Clone this repository:
   git clone https://github.com/yourusername/portfolio-tracker.git
   cd portfolio-tracker

2. Install required dependencies:
   pip install yfinance matplotlib

3. Run the program:
   python stock_portfolio.py

---

## Usage

When you run the program, you’ll see a menu:

-------------------WELCOME TO  PORTFOLIO TRACKER-----------------------

Options:
1. Add Stock
2. Display All Stocks
3. Update to Current Price
4. Remove a Stock
5. Total Value of Portfolio
6. Portfolio Chart
7. Exit

### Example Flow:
1. Add a stock:
   Symbol: AAPL
   Quantity: 10
   Price: 150

2. Display your portfolio:
   AAPL | Qty: 10 | Price: $150.00 | Value: $1500.00

3. Update prices with live market data.
4. Generate a pie chart for portfolio allocation.

---

## Example Output

Portfolio Display:
AAPL | Qty: 10 | Price: $150.00 | Value: $1500.00
TSLA | Qty: 5  | Price: $700.00 | Value: $3500.00

Pie Chart:
The program saves and displays a portfolio allocation chart as portfolio_chart.png.

---

## Dependencies
- yfinance - Fetch live stock data
- matplotlib - Plot portfolio pie chart

Install them with:
pip install yfinance matplotlib

---

## Data Persistence
- All stock data is saved in portfolio.csv
- Data is automatically loaded every time the program runs
- Example CSV format:
  Symbol,Quantity,Price
  AAPL,10,150
  TSLA,5,700

---

## Future Improvements
- Add support for multiple portfolios
- Track profit/loss percentage
- Support historical performance charts
- Web dashboard using Flask/Django

---

## License
This project is open-source and available under the MIT License.
