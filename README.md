# Telegram Daily Facts Bot

A simple and lightweight Telegram bot that sends users one random fact per day.  
Users can also request an instant fact via the `/fact` command.

The bot prevents repeated facts by tracking used items, and cycles through all available facts before restarting.

---

## ✨ Features

- Sends **one random fact per day** to all subscribed users  
- `/fact` command for instant facts  
- No repeated facts until the entire list is exhausted  
- Stores user IDs for daily delivery  
- Tracks used fact indices  
- Easy to deploy to any VPS  
- Built with **aiogram 3** (async)

---

## 📁 Project Structure

```
bot.py          # Main Telegram bot code
facts.txt       # List of all available facts (one fact per line)
used.txt        # Indices of facts that were already sent
users.txt       # Telegram user IDs subscribed to daily facts
.env            # Environment variables (BOT_TOKEN)
```

---

## 🚀 Installation

### 1. Clone the repository
```bash
git clone https://github.com/your-username/fact_telegram_bot.git
cd fact_telegram_bot
```

### 2. Create and activate virtual environment
```bash
python3 -m venv venv
source venv/bin/activate        # Linux/macOS
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Create `.env` file
Add your Telegram bot token:

```
BOT_TOKEN=your-telegram-bot-token
```

---

## ▶️ Running the Bot

To launch the bot locally:

```bash
python bot.py
```

---

## 🖥 Deploying on VPS (systemd example)

Create a systemd service:

```bash
sudo nano /etc/systemd/system/factbot.service
```

Paste:

```
[Unit]
Description=Telegram Daily Facts Bot
After=network.target

[Service]
WorkingDirectory=/opt/factbot
ExecStart=/opt/factbot/venv/bin/python bot.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:

```bash
sudo systemctl daemon-reload
sudo systemctl enable factbot
sudo systemctl start factbot
```

---

## 📜 License

MIT License — free to use, modify, and distribute.

---

## ⭐ Support the Project

If you find this bot useful, feel free to **star the repository** on GitHub!
