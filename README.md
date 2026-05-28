# ⚡ Binance Futures Testnet Trading Bot

[![Python Version](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Binance API](https://img.shields.io/badge/Binance%20API-USDT--M%20Futures-F3BA2F?logo=binance&logoColor=white)](https://binance-docs.github.io/apidocs/futures/en/)
[![CLI Framework](https://img.shields.io/badge/CLI-Typer%20%26%20Rich-magenta?logo=terminal&logoColor=white)](https://typer.tiangolo.com/)

A streamlined, production-ready Command-Line Interface (CLI) application designed to execute **Market** and **Limit** orders on the **Binance Futures Testnet (USDT-M)**. Engineered with a robust, modular Python architecture, strict input validation, and a premium terminal user experience.

---

## ✨ Features

- **Interactive Typer CLI**: Streamlined prompts with validation to prevent invalid input before calling the API.
- **Beautiful Rich Interface**: Confirmations and results presented in elegant, structured panels and tables.
- **Robust Logging**: Silent, robust logging (`trading_bot.log`) utilizing rotating file handlers for all API requests and errors.
- **Binance Futures Testnet Integration**: Routes requests to the official Testnet environment (`testnet.binancefuture.com`) safely without risking real funds.
- **Strict Input Validation**: Pre-flight checks on transaction side (BUY/SELL), order type (LIMIT/MARKET), and quantity thresholds.

---

## 📁 Project Architecture

```
d:\trading_bot
├── bot/
│   ├── __init__.py
│   ├── client.py          # Secure connection client for Binance Futures Testnet
│   ├── logging_config.py  # File-based logging configurations
│   ├── orders.py          # Futures order business logic and parameters
│   └── validators.py      # Input validation logic
├── .env                   # Local credentials (API key & secret) - DO NOT COMMIT
├── cli.py                 # Interactive terminal CLI entry point
├── requirements.txt       # Project dependencies
└── README.md              # This file
```

---

## 🚀 Setup & Installation

### 1. Clone & Extract
Extract the project folder and navigate to the directory:
```powershell
cd d:\trading_bot
```

### 2. Configure Environment Variables
Create a `.env` file in the root directory:
```ini
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret
```
> [!IMPORTANT]
> To get Testnet credentials, log in with your GitHub account at the [Binance Futures Testnet](https://testnet.binancefuture.com/) portal.

### 3. Create & Activate Virtual Environment
```powershell
# Create venv
python -m venv venv

# Activate venv
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies
```powershell
pip install -r requirements.txt
```

---

## 💻 Usage

Launch the interactive trading CLI by running:
```powershell
python cli.py
```

### Command Arguments (Optional)
You can bypass interactive prompts by passing options directly:
```powershell
python cli.py --symbol BTCUSDT --side BUY --order-type LIMIT --quantity 0.05 --price 68500.00
```

### Interactive Walkthrough
1. **Interactive Prompt**: If options are omitted, the CLI will guide you step-by-step to enter the symbol, side, order type, quantity, and price.
2. **Order Summary**: A beautiful blue panel displays the order details for review.
3. **Confirmation**: You must explicitly confirm (`y/n`) to execute.
4. **Result Screen**: A detailed terminal table prints the resulting Order ID, Status, Executed Quantity, and Average Price.

---

## 🛠️ Tech Stack & Dependencies

- **Python 3.10+**
- **python-binance** — Unofficial Binance API client wrapper
- **Typer** — CLI builder utilizing Python type hints
- **Rich** — Terminal formatting, tables, and loading spinner indicators
- **python-dotenv** — Environment configuration manager