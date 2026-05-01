# 🚀 Binance Futures Trading Bot (Testnet)

## 📌 Overview

This project is a simplified trading bot built using **Python** and **FastAPI** that simulates placing orders on Binance Futures Testnet.

It supports both **Market** and **Limit** orders, provides a **CLI interface**, and includes **validation, logging, and error handling**.

---

## ⚙️ Features

- ✅ Place **MARKET** and **LIMIT** orders
- ✅ Support for **BUY** and **SELL**
- ✅ CLI-based interaction using Typer
- ✅ FastAPI REST API
- ✅ Input validation using Pydantic
- ✅ Structured logging
- ✅ Error handling for invalid inputs

---

## 🏗️ Project Structure

```
trading_bot/
│
├── app/
│   ├── main.py          # FastAPI entry point
│   ├── client.py        # Binance client (mocked)
│   ├── orders.py        # Order execution logic
│   ├── schemas.py       # Request validation
│   ├── logger.py        # Logging configuration
│   ├── config.py        # Configurations
│   ├── cli.py           # CLI interface
│
├── logs/
│   └── app.log
│
├── .env
├── .gitignore
├── requirements.txt
├── README.md
```

---

## 🛠️ Setup Instructions

### 1. Clone the repository

```bash
git clone <your-repo-link>
cd trading_bot
```

### 2. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run FastAPI Server

```bash
uvicorn app.main:app --reload
```

Open in browser:

```
http://127.0.0.1:8000/docs
```

---

## 💻 CLI Usage

### Market Order

```bash
python -m app.cli --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001
```

### Limit Order

```bash
python -m app.cli --symbol BTCUSDT --side BUY --order-type LIMIT --quantity 0.001 --price 30000
```

---

## 📊 Sample Output

```json
{
  "message": "Order placed successfully",
  "data": {
    "orderId": 649689,
    "status": "FILLED",
    "executedQty": "0.001",
    "avgPrice": "78000"
  }
}
```

---

## 📝 Logging

Logs are stored in:

```
logs/app.log
```

Includes:

- Order requests
- Responses
- Errors

---

## ⚠️ Note

Due to regional restrictions on Binance Futures Testnet access, a **mock execution layer** is implemented to simulate order placement while maintaining a production-ready architecture.

---

## 🧠 Design Approach

- Separated API layer and business logic
- Used Pydantic for strict validation
- Implemented CLI for flexible interaction
- Added logging for observability

---

## 📦 Tech Stack

- Python 3.12
- FastAPI
- Typer (CLI)
- Pydantic

---

## 👨‍💻 Author

Nitin kumar Pandey
