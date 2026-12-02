# MR. PERFECT YADAV MUSIC — Deployment Guide

This repository contains two separate deployables. Keep them separate:

| Component | Purpose | Hosting |
|---|---|---|
| `miniapp/` | Lightweight Telegram Mini App launcher | Vercel (static site) |
| Repository root | Go music bot + Web Player + WebSocket/voice services | Docker host such as Render or a VPS |

**Important:** Vercel hosting the launcher does not start the Go music backend. The real player route `/room`, playback, room sync, chat and voice features need the Go service running with its dependencies.

## 1. Deploy the Mini App on Vercel

1. Import this GitHub repository into Vercel.
2. Set **Root Directory** to `miniapp`.
3. Set **Framework Preset** to **Other**.
4. Set **Output Directory** to `.` (or leave it empty).
5. Deploy and use the generated HTTPS URL as the Mini App launcher URL.

The launcher asks for the HTTPS URL of the separately deployed player and opens it. It does not proxy or host the player itself.

## 2. Deploy the Go player/backend

Use a Docker-capable host. The repository includes `Dockerfile` and `render.yaml` as a Render Blueprint starting point.

1. Create a Render Blueprint from this repository, or create a Docker Web Service using the repository root.
2. Add the required environment variables listed below in the hosting dashboard.
3. Create a MongoDB Atlas database and allow the hosting service to connect.
4. Wait for the Docker build and service health/startup logs. The app connects to MongoDB during startup; missing or invalid credentials will stop startup.
5. Attach the player domain to this backend service, not to the static Vercel launcher, when the intended URL is `https://sync.onegrab.fun/room`.

The Go service listens on the configured `PORT` (the Render blueprint currently sets `10000`). Confirm the platform's assigned port and the application's configured port agree.

## 3. Required environment variables

Set secrets in the hosting provider's Environment Variables dashboard. **Never commit real credentials to GitHub or paste them into issues.**

| Variable | Required | Where it comes from |
|---|---:|---|
| `API_ID` | Yes | Telegram API development tools |
| `API_HASH` | Yes | Telegram API development tools |
| `TOKEN` | Yes | BotFather bot token |
| `OWNER_ID` | Yes | Your numeric Telegram user ID |
| `MONGO_URI` | Yes | MongoDB Atlas connection string |
| `PORT` | Platform-specific | Must match the service's listening port |
| `LOGGER_ID` | Optional | Telegram log chat/channel ID |
| `API_KEY` | Optional | Downloader API key, if used |
| `DL_BOT_TOKEN` | Optional | Secondary downloader bot token |
| `COOKIES_URL` | Optional | Raw cookies URL, only if required |
| `DEVS` | Optional | Additional developer Telegram IDs |

Other defaults are documented in `sample.env` and `render.yaml`. Keep `sample.env` as placeholders only.

## 4. Connect Telegram

1. Open [@BotFather](https://t.me/BotFather).
2. Use `/newapp` or `/editapp` for `@Mr_perfect_yadav_07robot`.
3. Set the Mini App launcher HTTPS URL as the Web App URL.
4. Configure the bot menu button if you want a persistent entry point.
5. Set the actual player URL to the backend route, for example `https://sync.onegrab.fun/room`, wherever the launcher asks for it.

Telegram Web Apps require HTTPS. Do not set the Vercel launcher URL as the backend URL unless the Go service is actually hosted behind that same URL.

## 5. Before sharing the app

- Confirm the backend service is running and its logs show a successful database connection.
- Open the backend `/room` URL directly in a browser.
- Open the Vercel launcher and save the backend HTTPS URL.
- Test the Mini App from Telegram on a phone.
- Test playback, room sync, chat and voice features separately; a successful static page load does not prove backend features work.

## 6. Local checks

Run the lightweight Mini App check before pushing:

```bash
python scripts/check_miniapp.py
```

The GitHub Actions workflow runs the same check on pushes and pull requests.
