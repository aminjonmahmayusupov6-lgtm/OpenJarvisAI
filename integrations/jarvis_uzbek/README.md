# JARVIS — personal Telegram account (MTProto)

This integration signs in to the owner's **personal Telegram account** using MTProto via Telethon. It is not a Telegram bot and does not use a Bot API token.

## What it does

- Runs its message-processing schedule from 04:00 to 00:00 in Uzbekistan time (`Asia/Tashkent`), and ignores incoming messages from 00:00 to 04:00. Set `JARVIS_TIMEZONE` to another IANA time-zone name only if needed.

- Watches only private chats and groups explicitly added to the local allowlist.
- By default, group messages are considered only when they mention the owner or reply to one of the owner's messages. Set \`JARVIS_GROUP_MODE=all\` to process every message in allowed groups.
- Creates Uzbek reply drafts with Gemini.
- Sends drafts only to the account's **Saved Messages**.
- Sends a reply to the original chat only after the owner types \`!jarvis approve ID\` in Saved Messages. \`!jarvis reject ID\` discards it.
- For incoming Telegram voice notes, Gemini transcribes the audio. After approval, JARVIS sends the answer as a Telegram voice note.
- Sends an hourly report to Saved Messages.
- Does not store message bodies in a database or log. Pending approvals are held in memory and are cleared on restart.

## Privacy and safety

The owner must explicitly allow chats before they are processed. Use \`!jarvis chats\` to list dialogs, then \`!jarvis allow CHAT_ID\` for selected chats. \`!jarvis allow all\` is an explicit opt-in to every personal chat and group; use it only where you have permission to process the messages. In group chats, respect other members' privacy and tell them if their messages may be analyzed by an external AI service.

When a message is analyzed, its text or voice audio is sent to the configured Gemini API. When an approved voice reply is generated, its text is also sent to the Edge TTS service to create speech audio. Do not enable chats containing sensitive information unless you understand and accept these data flows. Gemini, Edge TTS and Telegram are external services with their own data handling terms.

**No auto-send:** the only way to send an AI draft is a deliberate \`!jarvis approve ID\` command from the logged-in account's Saved Messages. Do not share your Telegram login code, password, API hash, or session file. Never commit secrets or session files to GitHub.

## Requirements

- Python 3.11+
- FFmpeg installed and available on PATH (needed to convert generated speech into Telegram voice-note format)
- A Telegram API ID and API hash from the official Telegram developer portal
- A Gemini API key

## Install

From the repository root:

\`\`\`bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# Linux/macOS:
source .venv/bin/activate
python -m pip install -r integrations/jarvis_uzbek/requirements.txt
\`\`\`

Install FFmpeg separately using your operating system's trusted package manager.

## Configure

Set these as environment variables or hosting-provider secrets:

| Variable | Required | Description |
|---|---:|---|
| \`TG_API_ID\` | Yes | Telegram API ID |
| \`TG_API_HASH\` | Yes | Telegram API hash |
| \`GEMINI_API_KEY\` | Yes | Gemini API key |
| \`GEMINI_MODEL\` | No | Defaults to \`gemini-2.5-flash\` |
| \`TG_SESSION_NAME\` | No | Session file path; defaults to \`integrations/jarvis_uzbek/jarvis_personal.session\` |
| \`JARVIS_TTS_VOICE\` | No | Defaults to \`uz-UZ-SardorNeural\` |
| \`JARVIS_GROUP_MODE\` | No | \`mentions\` (default) or \`all\` |

Create the session locally before deploying. Install the requirements, set `TG_API_ID` and `TG_API_HASH` in your local terminal, then run `python integrations/jarvis_uzbek/setup_session.py`. Enter your phone number, Telegram login code and (if enabled) 2FA password only in that trusted terminal. The helper prints a StringSession. Treat it exactly like your account password: never paste it into ChatGPT, a message, or GitHub. Copy it directly into Render's `TG_SESSION_STRING` secret field.

## Run

\`\`\`bash
python integrations/jarvis_uzbek/main.py
\`\`\`

After login, open **Saved Messages** in Telegram and send \`!jarvis help\`. Start by allowing one test chat, verify the drafts, then add other chats as needed. To stop monitoring, send \`!jarvis pause\`; to remove all permissions, send \`!jarvis clear\`.

## Important limitations

- This integration does not answer ordinary Telegram voice calls. It handles voice messages.
- The first version keeps pending approvals and counters in memory; restarting clears the pending queue and resets counters.
- Cloud hosting requires persistent, private storage for the Telethon session file. Do not store the session file in the Git repository. A cloud host may also need a continuously running worker and FFmpeg.
- The repository changes are source-code changes only. No account has been logged in, no secrets have been configured, and no deployment or live Telegram test has been performed.


## Deploy on Render

The repository root includes a Render Blueprint with a separate background worker for JARVIS. The existing OpenJarvis web service definition is preserved.

1. Push this branch to GitHub.
2. In Render, create a new Blueprint using this repository and select the \`jarvis-uzbek-integration\` branch.
3. Review the Blueprint. It defines a paid \`starter\` background worker; do not deploy unless you accept the plan's current price shown by Render.
4. In the worker's Environment settings, add the values for \`TG_API_ID\`, \`TG_API_HASH\`, \`TG_SESSION_STRING\`, and \`GEMINI_API_KEY\` as secret environment variables. Do not put these values in the YAML or GitHub.
5. Deploy the worker. Check its logs for a successful connection message. Do not share the logs if they contain private account identifiers.

The worker is not deployed automatically by this repository change. You must create the Render Blueprint in your own Render account and supply the secrets yourself. The Render dashboard is the authority for current pricing and deployment status.
