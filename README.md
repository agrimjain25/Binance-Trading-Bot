# Binance Trading Bot

A simple command-line cryptocurrency trading bot built using Python and the Binance Futures Testnet API.
The bot allows users to place **Market Orders** and **Limit Orders** directly from the terminal while logging all API requests and responses.

This project demonstrates basic **API integration, command-line interface development, logging, and modular Python architecture**.

---

## Features

* Place **Market Orders**
* Place **Limit Orders**
* Command-line interface for trading parameters
* Logging of API requests and responses
* Error handling for safer execution
* Environment variable support for API keys
* Modular and maintainable code structure

---

## Installation

Clone the repository:

```
git clone https://github.com/YOUR_USERNAME/Binance-Trading-Bot.git
cd Binance-Trading-Bot
```

Install dependencies:

```
pip install -r requirements.txt
```

---

## Usage

### Market Order

```
python main.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.01
```

### Limit Order

```
python main.py --symbol BTCUSDT --side BUY --type LIMIT --qty 0.01 --price 20000
```

---

## Author

Agrim Jain
