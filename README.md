# 🏷️ Goji Price Tracker – MVP with Web Scraping and Email Notifications

## 📋 Description

This project is an **MVP** of a **Price Tracker**, a tool that automatically monitors product prices on e-commerce websites and sends **email alerts** when the price drops below a user-defined target value.

It uses **Web Scraping with Playwright and BeautifulSoup**, stores data in **SQLite**, and sends notifications via **SMTP (Gmail)**.

---

## ⚙️ Features

- 🔍 **Automatically scrapes** product name and price from web pages.  
- 📦 **SQLite database** to store tracked products.  
- 💸 **Price verification** comparing current price with target price.  
- ✉️ **Automatic email alerts** when the price meets or drops below the target.  
- 🧠 **Prevents duplicate alerts** if the price hasn’t changed since the last check.

---

## 🧩 File Structure

### `create_db.py`
Responsible for creating the database and adding a test product.  
Includes:
- Creation of the `tracks` table (URL, target price, email, and last price).  
- Function to insert new products into tracking.

### `price_tracker.py`
Main file that:
- Performs **scraping** with **Playwright + BeautifulSoup**.  
- Extracts the product’s name and price.  
- Compares it with the target price.  
- Sends **email notifications**.  
- Updates the database with the latest prices.

---

## 🧠 Technologies Used

- **Python 3.10+**  
- **Playwright** – Automated navigation and dynamic page loading.  
- **BeautifulSoup4** – HTML parsing and extraction.  
- **SQLite3** – Local data storage.  
- **smtplib / email.mime** – Email sending via SMTP (Gmail).  
- **re** – Cleans and formats price data.

---

## 🗄️ Database Structure

Table: `tracks`

| Field         | Type  | Description |
|----------------|-------|-------------|
| `url`          | TEXT (PK) | Product URL being tracked |
| `target_price` | REAL | Desired target price |
| `email`        | TEXT | Alert recipient email |
| `last_price`   | REAL | Last recorded price |

---

## 🚀 How to Run

### 1️⃣ Install dependencies
```bash
pip install playwright beautifulsoup4 requests
playwright install
```

### 2️⃣ Configure initial tracking
Edit `create_db.py`:
```python
test_url = "PRODUCT_URL"
test_target = 3000.00
test_email = "your_email@gmail.com"
```
Then run:
```bash
python create_db.py
```

### 3️⃣ Run the price checker
```bash
python price_tracker.py
```

The script will scrape all registered products, compare their prices to the target, and send alert emails when applicable.

---

## 📧 Email Configuration

In `price_tracker.py`, edit the credentials:

```python
SENDER_EMAIL = "your_email@gmail.com"
SENDER_PASSWORD = "your_app_password"
```

> ⚠️ **Important:** Use a **Gmail App Password**, not your regular email password.  
> You can generate one here:  
> [Generate Gmail App Password](https://myaccount.google.com/apppasswords)

---

## 🔒 Security Best Practices

- Never commit credentials or sensitive data to public repositories.  
- Store credentials in **environment variables** or `.env` files.  
- Avoid scraping at short intervals to prevent IP bans.

---

## 📈 Possible Future Improvements

- Web dashboard for product management.  
- Support for multiple e-commerce websites.  
- Notifications via Telegram or Discord.  
- API integrations (when available).  
- Automated scheduling using `cron` or `schedule`.

---

## 👨‍💻 Author

**Patrick André**  
Back-End / Full Stack Developer  
[GitHub](https://github.com/HTorike) • [LinkedIn](https://www.linkedin.com/in/patrick-andré-51098729b)
