# Trade Opportunities Analyzer (Backend)

FastAPI backend that analyzes Indian market sectors using:

- DuckDuckGo news search (latest headlines)
- Google Gemini API (structured sector analysis)
- Bearer token auth, per-IP rate limiting, and in-memory session tracking

## Requirements

- Python 3.10+

## Setup

1. Create and activate a virtualenv
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Configure environment variables in `Backend/.env`:

```env
GROQ_API_KEY=your_key
SECRET_TOKEN=mysecretkey
```

## Run

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## API

- `GET /analyze/{sector}`

Allowed sectors:
- `technology`
- `pharmaceuticals`
- `agriculture`
- `finance`
- `energy`

Auth header:

`Authorization: Bearer mysecretkey`

Example:

```bash
curl -H "Authorization: Bearer mysecretkey" http://localhost:8000/analyze/pharmaceuticals
```

Download `.md` file:

```bash
curl -H "Authorization: Bearer mysecretkey" "http://localhost:8000/analyze/pharmaceuticals?download=1" -OJ
```

## Docs

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

---

## Frontend (React + Tailwind)

Frontend app lives in `Frontend/tradeapi/`.

### Setup

1. Install dependencies:

```bash
cd Frontend/tradeapi
npm install
```

2. (Optional) Configure frontend env:

Create `Frontend/tradeapi/.env`:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000
VITE_API_TOKEN=mysecretkey
```

If you don't create `.env`, the frontend defaults to `http://127.0.0.1:8000` and `mysecretkey`.

### Run

```bash
cd Frontend/tradeapi
npm run dev
```

Open the UI in the browser (typically `http://localhost:5173`).

### Example Usage

1. Enter a sector like `technology`.
2. Click `Analyze`.
3. The UI calls `GET /analyze/{sector}` with:
   `Authorization: Bearer mysecretkey`
4. The returned markdown is rendered and can be downloaded as a `.md` file.

