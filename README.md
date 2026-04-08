# Modular Scalable Telegram Bot - aiogram 3.x Webhook Architecture

## Architecture
```
telegram_bot_webhook/
├── loader.py          # Auto-import routers
├── bot.py            # Main app + dynamic loading
├── handlers/         # Auto-loaded handlers
│   ├── commands/     # /start.py, /profile.py...
│   ├── messages/     # echo.py, FSM handlers...
│   └── callbacks/    # callback_data handlers
├── keyboards/        # Inline keyboards
├── states/           # FSM states
├── config.py         # .env
└── docker-compose.yml # Redis + scaled bots
```
**Auto-loading:** Drop new `handlers/commands/mycommand.py` with `router = Router()` + handler - auto-registers on restart!

## Quick Setup
1. `cd telegram_bot_webhook`
2. `python -m venv venv`
3. `venv\\Scripts\\activate`
4. `pip install -r requirements.txt`
5. `cp .env.example .env` & edit `BOT_TOKEN`, `WEBHOOK_URL` (ngrok http 8080)

**Redis:** `docker run -d -p 6379:6379 redis:7-alpine`

**Run Local Multi-worker:**
```
gunicorn -w 4 -k uvicorn.workers.UvicornWorker bot:app --bind 0.0.0.0:8080
```

**Docker Scaled:**
```
docker compose up --build --scale bot=3 -d
```

## Test Flow
- `/start` → FSM: name → age → profile saved (Redis-shared!)
- `/profile` → Static command
- Text → FSM continuation
- Inline buttons → callbacks

## Scaling
RedisStorage + workers/replicas handle 10k+ users. Add handlers without restart code changes.

Pylance/linting OK post-install.
