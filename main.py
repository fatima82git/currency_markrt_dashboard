import requests
import sqlite3
import matplotlib.pyplot as plt
from datetime import datetime

# ── DATABASE SETUP ──────────────────────────
conn = sqlite3.connect('market_data.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS prices (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        currency TEXT,
        price REAL,
        date TEXT,
        time TEXT
    )
''')
conn.commit()

# ── FETCH PRICES ─────────────────────────────
def fetch_price(symbol):
    urls = {
        'USD': 'https://api.tgju.org/v1/market/indicator/summary-table-data/price_dollar_rl',
        'EUR': 'https://api.tgju.org/v1/market/indicator/summary-table-data/price_eur',
        'GOLD': 'https://api.tgju.org/v1/market/indicator/summary-table-data/geram18',
    }
    try:
        response = requests.get(urls[symbol], timeout=10)
        data = response.json()
        price = float(data['data'][0][1].replace(',', ''))
        return price
    except:
        return None

# ── SAVE TO DATABASE ─────────────────────────
def save_prices():
    symbols = ['USD', 'EUR', 'GOLD']
    date = datetime.now().strftime('%Y-%m-%d')
    time = datetime.now().strftime('%H:%M')
    print(f"\n📡 دریافت قیمت‌ها — {date} {time}")
    for symbol in symbols:
        price = fetch_price(symbol)
        if price:
            cursor.execute('''
                INSERT INTO prices (currency, price, date, time)
                VALUES (?, ?, ?, ?)
            ''', (symbol, price, date, time))
            print(f"  {symbol}: {price:,.0f}")
    conn.commit()
    print("✅ ذخیره شد.")

# ── SHOW LATEST ──────────────────────────────
def show_latest():
    print("\n📊 آخرین قیمت‌ها:")
    for symbol in ['USD', 'EUR', 'GOLD']:
        cursor.execute('''
            SELECT price, date, time FROM prices
            WHERE currency = ?
            ORDER BY id DESC LIMIT 1
        ''', (symbol,))
        row = cursor.fetchone()
        if row:
            print(f"  {symbol}: {row[0]:,.0f} — {row[1]} {row[2]}")

# ── CHART ────────────────────────────────────
def show_chart():
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    fig.suptitle('Currency Market Dashboard', fontsize=14, fontweight='bold')

    symbols = ['USD', 'EUR', 'GOLD']
    colors = ['#2d6a9f', '#27ae60', '#f39c12']
    labels = ['Dollar (IRR)', 'Euro (IRR)', 'Gold 18K (IRR)']

    for i, (symbol, color, label) in enumerate(zip(symbols, colors, labels)):
        cursor.execute('''
            SELECT price, date FROM prices
            WHERE currency = ?
            ORDER BY id ASC LIMIT 20
        ''', (symbol,))
        rows = cursor.fetchall()

        if rows:
            prices = [r[0] for r in rows]
            dates = [r[1] for r in rows]
            axes[i].plot(prices, color=color, marker='o', linewidth=2, markersize=4)
            axes[i].set_title(label, fontsize=10, fontweight='bold')
            axes[i].set_ylabel('Price (IRR)')
            axes[i].tick_params(axis='x', rotation=45, labelsize=6)
            axes[i].grid(True, alpha=0.3)
            axes[i].fill_between(range(len(prices)), prices, alpha=0.1, color=color)
        else:
            axes[i].text(0.5, 0.5, 'No data yet', ha='center', va='center')
            axes[i].set_title(label)

    plt.tight_layout()
    plt.savefig('dashboard.png', dpi=150, bbox_inches='tight')
    plt.show()
    print("✅ چارت ذخیره شد: dashboard.png")

# ── REPORT ───────────────────────────────────
def monthly_report():
    month = datetime.now().strftime('%Y-%m')
    print(f"\n📈 گزارش {month}:")
    for symbol in ['USD', 'EUR', 'GOLD']:
        cursor.execute('''
            SELECT MIN(price), MAX(price), AVG(price)
            FROM prices
            WHERE currency = ? AND date LIKE ?
        ''', (symbol, f'{month}%'))
        row = cursor.fetchone()
        if row and row[0]:
            print(f"\n  {symbol}:")
            print(f"    کمترین:  {row[0]:,.0f}")
            print(f"    بیشترین: {row[1]:,.0f}")
            print(f"    میانگین: {row[2]:,.0f}")

# ── MENU ─────────────────────────────────────
def menu():
    while True:

print("\n╔══════════════════════════════╗")
        print("║   Currency Market Dashboard  ║")
        print("╠══════════════════════════════╣")
        print("║  1. Fetch & Save Prices      ║")
        print("║  2. Show Latest Prices       ║")
        print("║  3. Show Chart               ║")
        print("║  4. Monthly Report           ║")
        print("║  5. Exit                     ║")
        print("╚══════════════════════════════╝")
        choice = input("Select: ")

        if choice == '1':
            save_prices()
        elif choice == '2':
            show_latest()
        elif choice == '3':
            show_chart()
        elif choice == '4':
            monthly_report()
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == '__main__':
    menu()
