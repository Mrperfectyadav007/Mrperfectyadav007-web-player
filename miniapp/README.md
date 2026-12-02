# MR. PERFECT YADAV MUSIC Mini App

This folder is the static Telegram Mini App launcher. It is deployed separately from the Go music player/backend.

## Vercel settings

- Root Directory: `miniapp`
- Framework Preset: `Other`
- Output Directory: `.` (or empty)
- Deploy over HTTPS.

After opening the launcher, enter the HTTPS URL of the separately deployed Go Web Player service. The launcher opens that player URL; it does not itself provide playback, room sync, chat or voice chat.

## Telegram setup

In [@BotFather](https://t.me/BotFather), use `/newapp` or `/editapp` for `@Mr_perfect_yadav_07robot` and set the Vercel deployment URL as the Mini App Web App URL. A bot menu button can also open the same URL.

## Backend

The actual player route (for example `https://sync.onegrab.fun/room`) must point to the running Go/Docker backend, not to this static folder. See [the deployment guide](../DEPLOYMENT_GUIDE.md) for the complete setup and required environment variables.
