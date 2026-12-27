# MarketsEasy Clone

An independent React + TypeScript market analytics dashboard inspired by the structure and navigation visible in the user-provided MarketsEasy website snapshot. It is not affiliated with MarketsEasy.

## Included in this starter

- Responsive dashboard with ticker strip, sidebar navigation, market index cards, market chart, breadth, tool shortcuts, watchlist, and news cards.
- Market Dashboard, Live Charts, Stock Heatmap, Top Gainers/Losers, Option Chain, OI Tracker, AI Analysis placeholder, Market News, Global Markets, SIP Calculator, and strategy payoff calculator.
- Local UI interactions: sidebar navigation, search, symbol/timeframe selection, option expiry/underlying selection, watchlist changes, SIP inputs, AI prompt preview, and single-call expiry payoff calculator.
- FastAPI backend starter with health, demo indices/stocks, and educational assistant placeholder endpoints.

## Important data status

**All market values and news in this starter are illustrative DEMO content, not live or historical exchange data.** No NSE/BSE feed, broker connection, AI provider, authentication, payments, or PostgreSQL persistence is connected yet. Do not use this project to make investment decisions. Add a properly licensed market-data provider and validate its terms before showing live data.

## Run frontend

```powershell
cd frontend
npm install
npm run dev
```
Open `http://localhost:5173`.

## Run backend (new terminal)

```powershell
cd backend
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```
API docs: `http://localhost:8000/docs`.

## Suggested next implementation phases

1. Connect licensed market-data source and exchange calendar; remove demo values only after feed verification.
2. Add PostgreSQL models and user authentication for watchlists, saved layouts, and preferences.
3. Implement full chart drawings/indicators, option-chain analytics, OI history, and historical backtesting using validated data.
4. Add AI provider integration server-side with source-grounded answers and safe educational boundaries.
5. Add automated tests, deployment workflow, monitoring, and secrets management.

## Project structure

```text
MarketsEasy-Clone/
├── frontend/
│   ├── src/App.tsx
│   ├── src/style.css
│   ├── src/main.tsx
│   ├── index.html
│   ├── package.json
│   └── vite.config.ts
├── backend/
│   ├── app/main.py
│   ├── requirements.txt
│   └── .env.example
└── README.md
```
