import os, requests
from flask import Flask, render_template
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("API_KEY")

url = "http://api.marketstack.com/v2/eod"
parameters = {
    "access_key": api_key,
    "symbols": "AAPL,MSFT,GOOGL,AMZN,TSLA"
}

response = requests.get(url, parameters)
response.raise_for_status()
data = response.json()

records = []
for item in data["data"]:
    record = {
        "symbol": item["symbol"],
        "name": item["name"].replace("Alphabet", "Alphabet (Google)"),
        "date": item["date"],
        "open": item["open"],
        "close": item["close"],
        "high": item["high"],
        "low": item["low"],
        "currency": item.get("currency", "USD")
    }
    records.append(record)

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html", records=records)

if __name__ == "__main__":
    app.run(debug=True)