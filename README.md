# 🤖 Logs Bot Cleaner

A Discord bot developed in Python using `discord.py`.

## 📦 Installation

**1. Clone the repository**
```bash
git clone (project link)
cd LogsBot
```

**2. Install dependencies**
```bash
pip install discord.py python-dotenv
```

**3. Configure your `.env` file**

Create a `.env` file in the project root:

```env
DISCORD_TOKEN=YOUR_BOT_TOKEN
```

## 🚀 Usage

Start the bot:

```bash
python main.py
```

## ⚙️ Available Commands

| Command | Description |
|---|---|
| `>>clean` | Deletes messages in the current channel. Requires Manage Messages permission. |
| `>>webhook` | Creates a webhook in the current channel. Requires Manage Webhooks permission. |

## 📁 Project Structure

```text
MonBot/
├── main.py
├── .env
├── .gitignore
└── commands/
    ├── __init__.py
    ├── moderation.py
    └── webhook.py
```

## 🔒 Security

- Never share your Discord bot token.
- Never upload your `.env` file.
- Make sure `.env` is included in `.gitignore`.

## 🛠️ Technologies

- Python
- discord.py
- python-dotenv

---

**Made in 2024, completly refactored in 2026**