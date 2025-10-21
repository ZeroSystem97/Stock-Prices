# Stock Prices

A simple Flask web application that fetches and displays the latest stock prices for major companies (AAPL, MSFT, GOOGL, AMZN, TSLA) using the [MarketStack API](https://marketstack.com/).

The project renders the data in a clean, responsive HTML table using Bootstrap.

---

## Features

- Fetches stock data from MarketStack API.
- Displays symbol, company name, date, open, close, high, low, and currency.
- Responsive table view with hover and striped styling.
- Works in Chrome, Safari, and other modern browsers.

---

## Requirements

- Python 3.10+  
- Flask
- Requests
- python-dotenv

---

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/market-data-dashboard.git
   cd market-data-dashboard
   ```

2. **Create a virtual environment** (optional but recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # macOS/Linux
   venv\Scripts\activate     # Windows
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up your `.env` file** with your MarketStack API key:
   ```env
   API_KEY=your_marketstack_api_key
   ```

---

## Running the App

```bash
python main.py
```

- Open your browser and go to [http://localhost:5000](http://localhost:5000) (or `http://127.0.0.1:5000`).  
- Safari users: If you encounter HTTPS-only errors, you may need to disable “HTTPS-only” in Safari settings (Safari → Settings → Security → turn off HTTPS-only warnings).

---

## Project Structure

```
market-data-dashboard/
├── main.py           # Flask application
├── templates/
│   └── index.html    # Main HTML page for displaying records
├── .env              # Contains API_KEY (not committed to git)
├── requirements.txt  # Python dependencies
└── README.md         # Project documentation
```

---

## Customization

- To add more stocks, update the `symbols` parameter in `main.py`:

```python
parameters = {
    "access_key": api_key,
    "symbols": "AAPL,MSFT,GOOGL,AMZN,TSLA,NEW_STOCK"
}
```

- Table styling can be adjusted in `templates/index.html` using Bootstrap classes.

---

## License

This project is MIT licensed.

---

Made with ❤️ using Flask, MarketStack API, and Bootstrap.

