# JARVIS Uzbek Telegram integration

This is an optional, standalone integration for OpenJarvis. It connects **Gemini** to a Telegram **bot** and provides an owner-controlled reply approval queue.

## Important limitations

- This uses Telegram's Bot API. It does **not** log in to or read a personal Telegram account.
- A generated reply is never sent automatically. The owner must press **Tasdiqlash va yuborish**.
- The bot only sees messages that users send to the bot. It cannot read private conversations in your Telegram account.
- Telegram bot voice calls are not supported by this integration.
- Pending drafts live in memory and disappear when the process restarts. Message text is not written to a local database or log.

## Install

Python 3.11–3.13 is recommended.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate
python -m pip install "google-genai>=1.0" "python-telegram-bot[job-queue]>=21.0"
```

## Configure environment variables

Create a Telegram bot using Telegram's official BotFather, then set these variables in your local environment or hosting provider's **Secrets / Environment** panel:

| Variable | Purpose |
|---|---|
| `TELEGRAM_BOT_TOKEN` | Bot token from BotFather |
| `GEMINI_API_KEY` | Gemini API key |
| `JARVIS_OWNER_CHAT_ID` | Your numeric Telegram chat ID; only this chat can approve drafts |
| `JARVIS_ALLOWED_USER_IDS` | Comma-separated Telegram user IDs allowed to message the bot (if empty, only the owner can use it) |
| `GEMINI_MODEL` | Optional; defaults to `gemini-2.5-flash` |

Never put tokens, API keys, Telegram login codes, or session files in GitHub. Do not send them in ChatGPT messages. Use hosting secrets.

## Run

From the repository root:

```bash
python integrations/jarvis_uzbek/main.py
```

Open the bot and send `/start`. Send a message to the bot from an allowed Telegram account. JARVIS sends the original message and its suggested reply to the owner chat. Only the owner can approve or reject it.

The owner can use `/status` to see counters. A short status report is sent every hour while the process remains running.

## Hosting

GitHub stores the source code; it does not run this process. Deploy it as a continuously running Python worker on a host that supports background processes and environment secrets. Configure the variables above in that host. Free hosting tiers may sleep or stop workers, which interrupts polling and hourly reports.
