<div align="center">
  
# INTER ZERO

<img width="600" height="350" alt="image" src="https://github.com/user-attachments/assets/c3a1c3c4-d990-4747-b802-91c6154f59ee" />

---

**Project name:** INTER ZERO

**Creator:** AUHYDRA

**Helper:** uruma-yxz

> Educational use only.

## Project Overview

INTER ZERO is a Python project that includes a stealer module and a small local server. When started, the project launches a menu-driven interface. The stealer module is designed to collect Discord tokens from Windows machines and save them locally, then optionally send a notification to a configured Discord webhook.

This project also includes a JavaScript logger snippet you can use with token injection in a browser environment.

## Architecture

- `main.py`
  - Entry point that starts the menu interface.

- `src/menu/menuUsers.py`
  - Provides the interactive CLI menu.
  - Supports three modules: `Stealer`, `Logger`, and `Tokens`.

- `src/tools/Stealer.py`
  - Windows-only stealer logic.
  - Finds Discord-related applications and extracts tokens from local storage.
  - Uses `win32crypt` and `pycryptodome` to decrypt tokens.
  - Sends webhook notifications using `src/tools/webDC.py`.

- `src/tools/StealerDC.py`
  - Additional token extraction helper logic.

- `src/tools/webDC.py`
  - Sends a Discord webhook message when a token is found or when the token viewer is opened.

- `src/tools/loggerDC.js`
  - JavaScript logger snippet.
  - Injects a token into `localStorage.token` and reloads the page.

- `src/serve/serve.py`
  - Simple FastAPI server.
  - Exposes endpoints to read saved tokens and store them via JSON payload.

- `src/useCase/readJson.py` and `src/useCase/postJson.py`
  - Read and write JSON data to `src/db/user.json`.

- `src/db/user.json`
  - Local storage file for extracted token data.

## What it does

1. Start the app with `python main.py`.
2. The CLI menu offers:
   - `Stealer` — run the stealer module and collect token data.
   - `Logger` — update `src/tools/loggerDC.js` with the saved token.
   - `Tokens` — show saved token data and optionally notify the webhook.
3. The FastAPI server can run in `src/serve/serve.py` on port `8000`.
4. You can expose the local server with tools like `ngrok` and then configure the webhook or access endpoints remotely.

## Installation

1. Clone or copy the repository into a folder.
2. Create a `.env` file based on `.env.example`.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment file

Copy `.env.example` to `.env` and set your variables.

```bash
cp .env.example .env
```

### `.env.example`

```env
DISCORD_WEBHOOK=your_discord_webhook_url_here
```

## Usage

### Run the project

```bash
python main.py
```

### Run the FastAPI server

```bash
python src/serve/serve.py
```

The server runs on:

- `http://127.0.0.1:8000`

### Expose the server with ngrok

If you want to expose the server publicly for testing, run:

```bash
ngrok http 8000
```

Then use the provided public `ngrok` URL to access the API or configure webhooks.

## Logger usage

The logger file is located at `src/tools/loggerDC.js`.

When you choose the `Logger` menu option, the project reads the saved token from `src/db/user.json` and replaces:

```js
let token = "your token";
```

with the real token value.

This JavaScript code will inject the token into browser local storage and reload the page:

```js
let token = "your token";

function login(token) {
  setInterval(() => {
    document.body.appendChild(document.createElement('iframe')).contentWindow.localStorage.token = `"${token}"`;
  }, 50);
  setTimeout(() => {
    location.reload();
  }, 2500);
}

login(token);
```

## Notes

- This project is intended for educational purposes only.
- Use it responsibly and legally.
- The stealer module is Windows-only and depends on a Windows environment for token extraction.
- 

</div>
