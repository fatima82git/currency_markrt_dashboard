# Currency Market Dashboard

A Python dashboard that tracks USD, EUR, and gold prices in real-time,
stores historical data in SQLite, and generates visual trend charts.

## Features
- Fetches live prices for Dollar, Euro, and Gold (18K) via REST API
- Stores historical price data in a local SQLite database
- Generates multi-panel trend charts using Matplotlib
- Monthly reports with min, max, and average prices
- Clean CLI menu interface

## Technologies
- Python
- SQLite
- Matplotlib
- REST API (tgju.org)

## How to Run
1. Install dependencies:
   pip install requests matplotlib
2. Run the dashboard:
   python main.py

## Screenshots


![Dashboard Chart](dashboard.png)



## Project Structure
- `main.py` — Main application
- `requirements.txt` — Dependencies
- `market_data.db` — SQLite database (auto-created)
- `dashboard.png` — Generated chart (auto-created)
