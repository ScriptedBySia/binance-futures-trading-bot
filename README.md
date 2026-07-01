# 🚀 Binance Futures Trading Bot

A modular Python CLI application for placing Binance Futures orders using the Binance REST API.

This project demonstrates secure API authentication, HMAC SHA256 request signing, REST API integration, command-line argument parsing, logging, and input validation.

---
## Note

This project currently targets the Binance Futures REST API through a configurable `BASE_URL`. If you want to use a different environment (such as a demo or test environment, where available), update the `BASE_URL` value in your `.env` file and ensure you use API credentials that are valid for that environment.

## ✨ Features

- Place **MARKET** orders
- Place **LIMIT** orders
- BUY and SELL support
- Secure API authentication using HMAC SHA256
- REST API integration (Requests)
- Command Line Interface (CLI)
- Input validation
- Logging for requests and responses
- Modular project architecture
- Environment variable support using `.env`

---

## 🛠️ Technologies Used

- Python 3
- Requests
- Python Dotenv
- Binance REST API

---

## 📂 Project Structure

```text
trading_bot/
│
├── bot/
│   ├── auth.py
│   ├── cli.py
│   ├── client.py
│   ├── config.py
│   ├── logging_config.py
│   ├── orders.py
│   └── validators.py
│
├── logs/
├── .env.example
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/binance-futures-trading-bot.git
```

Move into the project

```bash
cd binance-futures-trading-bot
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file

```env
API_KEY=YOUR_API_KEY
API_SECRET=YOUR_API_SECRET
BASE_URL=https://fapi.binance.com
```

---

## ▶️ Usage

### MARKET Order

```bash
python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order

```bash
python main.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```

---

## 📸 Sample Output

```
==================================================
           BINANCE TRADING BOT
==================================================

✓ Order placed successfully!

Order ID   : 18183405368
Symbol     : BTCUSDT
Side       : BUY
Type       : LIMIT
Quantity   : 0.0010
Price      : 50000.00
Status     : NEW

==================================================
```

---

## 📌 Future Improvements

- Cancel Orders
- Check Account Balance
- View Open Orders
- Order History
- WebSocket Market Data
- Docker Support
- Unit Tests
- GitHub Actions CI/CD

---

## 📄 License

This project is licensed under the MIT License.

---

## 👩‍💻 Author

**Sakina Khatun**

Python Developer | Backend Enthusiast
